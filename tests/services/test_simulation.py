from fleet.domain.grid import Grid
from fleet.domain.order import Order, OrderStatus
from fleet.domain.position import Position
from fleet.domain.robot import Robot, RobotStatus
from fleet.services.simulation import Simulation
from fleet.services.strategies import OpportunisticStrategy
from fleet.agent.ai_chooser import AIChooser


# One street, one robot and one order
def make_simulation() -> Simulation:
    grid = Grid(["....C"])
    robot = Robot(id=1, position=Position(0, 0), battery=100)
    order = Order(
        id=1,
        pickup=Position(2, 0),
        dropoff=Position(4, 0),
        created_tick=0,
    )
    return Simulation(grid, robots=[robot], orders=[order])


def test_step_increases_tick():
    simulation = make_simulation()
    simulation.step()
    assert simulation.tick == 1


def test_idle_robot_takes_waiting_order():
    simulation = make_simulation()
    simulation.step()
    assert simulation.robots[0].status == RobotStatus.TO_PICKUP
    assert simulation.orders[0].status == OrderStatus.ASSIGNED


def test_robot_moves_one_cell_each_step():
    simulation = make_simulation()
    simulation.step()
    assert simulation.robots[0].position == Position(1, 0)
    assert simulation.robots[0].battery == 99


def test_robot_picks_up_order():
    simulation = make_simulation()
    for _ in range(2):
        simulation.step()
    assert simulation.orders[0].status == OrderStatus.PICKED_UP
    assert simulation.robots[0].status == RobotStatus.TO_DROPOFF


def test_robot_delivers_order():
    simulation = make_simulation()
    for _ in range(4):
        simulation.step()
    assert simulation.robots[0].position == Position(4, 0)
    assert simulation.orders[0].status == OrderStatus.DELIVERED
    assert simulation.robots[0].status == RobotStatus.IDLE


def test_robot_charges_when_it_reaches_the_charger():
    grid = Grid(["...C."])
    robot = Robot(id=1, position=Position(0, 0), battery=15)
    simulation = Simulation(grid, robots=[robot], orders=[])
    for _ in range(3):
        simulation.step()
    assert robot.position == Position(3, 0)
    assert robot.status == RobotStatus.CHARGING


def test_full_robot_becomes_idle():
    grid = Grid(["...C."])
    robot = Robot(
        id=1, position=Position(3, 0), battery=95, status=RobotStatus.CHARGING
    )
    simulation = Simulation(grid, robots=[robot], orders=[])
    simulation.step()
    assert robot.battery == 100
    assert robot.status == RobotStatus.IDLE


def test_low_battery_robot_goes_to_charger():
    grid = Grid(["...C."])
    robot = Robot(id=1, position=Position(0, 0), battery=15)
    simulation = Simulation(grid, robots=[robot], orders=[])
    simulation.step()
    assert robot.status == RobotStatus.TO_CHARGER
    assert robot.position == Position(1, 0)


def test_event_when_robot_takes_order():
    simulation = make_simulation()
    simulation.step()
    assert simulation.events == ["Robot 1 takes order 1"]


def test_event_when_order_is_picked_up():
    simulation = make_simulation()
    for _ in range(2):
        simulation.step()
    assert simulation.events == ["Robot 1 picked up order 1"]


def test_event_when_order_is_delivered():
    simulation = make_simulation()
    for _ in range(4):
        simulation.step()
    assert simulation.events == ["Robot 1 delivered order 1"]


def test_event_when_robot_starts_charging():
    grid = Grid(["...C."])
    robot = Robot(id=1, position=Position(0, 0), battery=15)
    simulation = Simulation(grid, robots=[robot], orders=[])
    for _ in range(3):
        simulation.step()
    assert simulation.events == ["Robot 1 is charging"]


def test_simulation_is_not_finished_while_orders_are_open():
    simulation = make_simulation()
    simulation.step()
    assert not simulation.is_finished()


def test_simulation_is_finished_when_all_orders_are_delivered():
    simulation = make_simulation()
    for _ in range(4):
        simulation.step()
    assert simulation.is_finished()


def test_unsafe_order_keeps_waiting():
    grid = Grid(["C........"])
    robot = Robot(id=1, position=Position(0, 0), battery=20)
    order = Order(id=1, pickup=Position(8, 0), dropoff=Position(0, 0), created_tick=0)
    simulation = Simulation(grid, robots=[robot], orders=[order])
    simulation.step()
    assert order.status == OrderStatus.WAITING


def test_nearest_robot_takes_the_order():
    grid = Grid(["C........"])
    far_robot = Robot(id=1, position=Position(8, 0), battery=100)
    near_robot = Robot(id=2, position=Position(2, 0), battery=100)
    order = Order(id=1, pickup=Position(3, 0), dropoff=Position(5, 0), created_tick=0)
    simulation = Simulation(grid, robots=[far_robot, near_robot], orders=[order])
    simulation.step()
    assert near_robot.current_order == order
    assert far_robot.current_order is None


def test_idle_robot_charges_when_battery_is_too_low_for_the_order():
    grid = Grid(["C.............."])
    robot = Robot(id=1, position=Position(2, 0), battery=25)
    order = Order(id=1, pickup=Position(14, 0), dropoff=Position(0, 0), created_tick=0)
    simulation = Simulation(grid, robots=[robot], orders=[order])
    simulation.step()
    assert robot.status == RobotStatus.TO_CHARGER


def test_robot_delivers_the_order_after_charging():
    grid = Grid(["C.............."])
    robot = Robot(id=1, position=Position(2, 0), battery=25)
    order = Order(id=1, pickup=Position(14, 0), dropoff=Position(0, 0), created_tick=0)
    simulation = Simulation(grid, robots=[robot], orders=[order])
    for _ in range(50):
        simulation.step()
    assert order.status == OrderStatus.DELIVERED


def test_full_robot_does_not_charge_for_an_impossible_order():
    grid = Grid(["C..#."])
    robot = Robot(id=1, position=Position(1, 0), battery=100)
    order = Order(id=1, pickup=Position(4, 0), dropoff=Position(4, 0), created_tick=0)
    simulation = Simulation(grid, robots=[robot], orders=[order])
    simulation.step()
    assert robot.status == RobotStatus.IDLE


def test_charging_robot_uses_one_slot():
    grid = Grid(["C..."])
    robot = Robot(id=1, position=Position(1, 0), battery=10)
    simulation = Simulation(grid, robots=[robot], orders=[])
    simulation.step()
    assert simulation.chargers[0].free_slots == 0


def test_second_robot_waits_when_the_charger_is_full():
    grid = Grid(["C..."])
    first = Robot(id=1, position=Position(1, 0), battery=10)
    second = Robot(id=2, position=Position(2, 0), battery=10)
    simulation = Simulation(grid, robots=[first, second], orders=[])
    for _ in range(2):
        simulation.step()
    assert first.status == RobotStatus.CHARGING
    assert second.status == RobotStatus.TO_CHARGER


def test_full_robot_leaves_the_slot():
    grid = Grid(["C..."])
    robot = Robot(id=1, position=Position(1, 0), battery=10)
    simulation = Simulation(grid, robots=[robot], orders=[])
    for _ in range(11):
        simulation.step()
    assert robot.status == RobotStatus.IDLE
    assert simulation.chargers[0].free_slots == 1


def test_waiting_robot_charges_after_the_first_leaves():
    grid = Grid(["C..."])
    first = Robot(id=1, position=Position(1, 0), battery=10)
    second = Robot(id=2, position=Position(2, 0), battery=10)
    simulation = Simulation(grid, robots=[first, second], orders=[])
    for _ in range(12):
        simulation.step()
    assert first.status == RobotStatus.IDLE
    assert second.status == RobotStatus.CHARGING


def test_delivered_order_remembers_its_tick():
    simulation = make_simulation()
    for _ in range(4):
        simulation.step()
    assert simulation.orders[0].delivered_tick == 4


def test_opportunistic_robot_charges_when_a_charger_is_near():
    robot = Robot(id=1, position=Position(2, 0), battery=80)
    simulation = Simulation(
        Grid(["C...."]), robots=[robot], orders=[], strategy=OpportunisticStrategy()
    )
    simulation.step()
    assert robot.status == RobotStatus.TO_CHARGER


def test_threshold_is_the_default_strategy():
    robot = Robot(id=1, position=Position(2, 0), battery=80)
    simulation = Simulation(Grid(["C...."]), robots=[robot], orders=[])
    simulation.step()
    assert robot.status == RobotStatus.IDLE


def test_run_stops_when_all_orders_are_delivered():
    simulation = make_simulation()
    simulation.run(tick_limit=100)
    assert simulation.is_finished()
    assert simulation.tick == 4


def test_run_stops_at_the_tick_limit():
    robot = Robot(id=1, position=Position(1, 0), battery=100)
    order = Order(id=1, pickup=Position(4, 0), dropoff=Position(4, 0), created_tick=0)
    simulation = Simulation(Grid(["C..#."]), robots=[robot], orders=[order])
    simulation.run(tick_limit=10)
    assert simulation.tick == 10


def test_simulation_remembers_the_lowest_battery():
    simulation = make_simulation()
    simulation.run(tick_limit=100)
    assert simulation.lowest_battery == 96


class FakeClient:
    def __init__(self, reply: str) -> None:
        self.reply = reply

    def ask(self, prompt: str) -> str:
        return self.reply


def test_simulation_uses_the_robot_the_ai_chose():
    grid = Grid(["C........"])
    far_robot = Robot(id=1, position=Position(8, 0), battery=100)
    near_robot = Robot(id=2, position=Position(2, 0), battery=100)
    order = Order(id=1, pickup=Position(3, 0), dropoff=Position(5, 0), created_tick=0)
    client = FakeClient('{"choice_id": "R1", "reason": "It keeps R2 free."}')
    simulation = Simulation(
        grid,
        robots=[far_robot, near_robot],
        orders=[order],
        chooser=AIChooser(client),
    )
    simulation.step()
    assert far_robot.current_order == order
    assert near_robot.current_order is None


def test_simulation_finishes_when_the_ai_reply_is_wrong():
    grid = Grid(["....C"])
    robot = Robot(id=1, position=Position(0, 0), battery=100)
    order = Order(id=1, pickup=Position(2, 0), dropoff=Position(4, 0), created_tick=0)
    simulation = Simulation(
        grid,
        robots=[robot],
        orders=[order],
        chooser=AIChooser(FakeClient("I do not know")),
    )
    simulation.run(tick_limit=100)
    assert order.status == OrderStatus.DELIVERED
