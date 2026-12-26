from fleet.domain.grid import Grid
from fleet.domain.order import Order
from fleet.domain.position import Position
from fleet.domain.robot import Robot, RobotStatus
from fleet.services.dispatch_service import DispatchService, RobotOption

STREET = ["C........"]


def make_robot(robot_id: int, x: int, battery: int) -> Robot:
    return Robot(id=robot_id, position=Position(x, 0), battery=battery)


def make_order(pickup_x: int = 3, dropoff_x: int = 5) -> Order:
    return Order(
        id=1,
        pickup=Position(pickup_x, 0),
        dropoff=Position(dropoff_x, 0),
        created_tick=0,
    )


def test_safe_robot_is_offered():
    service = DispatchService(Grid(STREET), [make_robot(1, x=1, battery=100)])
    assert service.safe_robot_options(make_order()) == [
        RobotOption(id="R1", robot_id=1, distance_to_pickup=2, battery_after_trip=96)
    ]


def test_robot_with_exactly_enough_battery_is_offered():
    service = DispatchService(Grid(STREET), [make_robot(1, x=1, battery=14)])
    assert len(service.safe_robot_options(make_order())) == 1


def test_robot_without_enough_battery_is_not_offered():
    service = DispatchService(Grid(STREET), [make_robot(1, x=1, battery=13)])
    assert service.safe_robot_options(make_order()) == []


def test_busy_robot_is_not_offered():
    robot = make_robot(1, x=1, battery=100)
    robot.status = RobotStatus.TO_PICKUP
    service = DispatchService(Grid(STREET), [robot])
    assert service.safe_robot_options(make_order()) == []


def test_unreachable_order_has_no_options():
    grid = Grid(["C..#....."])
    service = DispatchService(grid, [make_robot(1, x=1, battery=100)])
    assert service.safe_robot_options(make_order(5, 6)) == []


def test_no_options_when_there_is_no_charger():
    grid = Grid(["........."])
    service = DispatchService(grid, [make_robot(1, x=1, battery=100)])
    assert service.safe_robot_options(make_order()) == []


def test_nearest_robot_comes_first():
    robots = [make_robot(1, x=8, battery=100), make_robot(2, x=2, battery=100)]
    options = DispatchService(Grid(STREET), robots).safe_robot_options(make_order())
    assert options[0].robot_id == 2
    assert options[1].robot_id == 1


def test_same_distance_puts_higher_battery_first():
    robots = [make_robot(1, x=2, battery=50), make_robot(2, x=4, battery=80)]
    options = DispatchService(Grid(STREET), robots).safe_robot_options(make_order())
    assert options[0].robot_id == 2


def test_same_distance_and_battery_puts_lower_id_first():
    robots = [make_robot(2, x=2, battery=80), make_robot(1, x=4, battery=80)]
    options = DispatchService(Grid(STREET), robots).safe_robot_options(make_order())
    assert options[0].robot_id == 1


def test_returns_at_most_three_options():
    robots = [
        make_robot(1, x=1, battery=100),
        make_robot(2, x=2, battery=100),
        make_robot(3, x=4, battery=100),
        make_robot(4, x=6, battery=100),
    ]
    options = DispatchService(Grid(STREET), robots).safe_robot_options(make_order())
    assert len(options) == 3
