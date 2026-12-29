from fleet.algorithms.pathfinding import bfs
from fleet.config import (
    BATTERY_PER_STEP,
    CHARGE_PER_TICK,
    CHARGER_SLOTS,
    MAX_BATTERY,
)
from fleet.domain.charger import Charger
from fleet.domain.grid import Grid
from fleet.domain.order import Order, OrderStatus
from fleet.domain.position import Position
from fleet.domain.robot import Robot, RobotStatus
from fleet.services.charging_service import make_chargers
from fleet.services.choosers import GreedyChooser
from fleet.services.dispatch_service import DispatchService
from fleet.services.strategies import OpportunisticStrategy, ThresholdStrategy
from fleet.agent.ai_chooser import AIChooser


# =========================
# SIMULATION CLASS
# Runs the fleet step by step:
# gives orders to robots, moves them
# and charges them
# =========================
class Simulation:
    def __init__(
        self,
        grid: Grid,
        robots: list[Robot],
        orders: list[Order],
        strategy: ThresholdStrategy | OpportunisticStrategy = ThresholdStrategy(),
    ) -> None:
        self.grid = grid
        self.robots = robots
        self.orders = orders
        self.chargers = make_chargers(grid.chargers, CHARGER_SLOTS)
        self.tick = 0
        self.lowest_battery = MAX_BATTERY
        self.events: list[str] = []
        self._dispatch = DispatchService(grid, robots)
        self._chooser = GreedyChooser()
        self._strategy = strategy

        # The cells each robot still has to visit
        self._paths: dict[int, list[Position]] = {}
        for robot in robots:
            self._paths[robot.id] = []

    # Run one moment of time
    def step(self) -> None:
        self.events = []
        self._charge_robots()
        self._send_robots_to_charger()
        self._assign_orders()
        self._prepare_idle_robots()
        self._move_robots()
        self._handle_arrivals()
        self.tick += 1

    # Run until all orders are delivered or the time is over
    def run(self, tick_limit: int) -> None:
        while not self.is_finished() and self.tick < tick_limit:
            self.step()

    # Check if all orders are delivered
    def is_finished(self) -> bool:
        for order in self.orders:
            if order.status != OrderStatus.DELIVERED:
                return False
        return True

    # Give each waiting order to an idle robot
    def _assign_orders(self) -> None:
        for order in self.orders:
            has_arrived = order.created_tick <= self.tick
            if order.status == OrderStatus.WAITING and has_arrived:
                robot = self._choose_robot(order)
                if robot is not None:
                    self._send_to_pickup(robot, order)

    # Check if an order has arrived but has no robot yet
    def _has_waiting_order(self) -> bool:
        for order in self.orders:
            has_arrived = order.created_tick <= self.tick
            if order.status == OrderStatus.WAITING and has_arrived:
                return True
        return False

    # Find the robot with this id
    def _find_robot(self, robot_id: int) -> Robot | None:
        for robot in self.robots:
            if robot.id == robot_id:
                return robot
        return None

    # Find the charger at this position
    def _find_charger(self, position: Position) -> Charger | None:
        for charger in self.chargers:
            if position == charger.position:
                return charger
        return None

    # Choose the best safe robot for this order
    def _choose_robot(self, order: Order) -> Robot | None:
        options = self._dispatch.safe_robot_options(order)
        if options == []:
            return None
        option = self._chooser.choose(options)

        return self._find_robot(option.robot_id)

    # Send the robot to the pickup, only if the whole trip is possible
    def _send_to_pickup(self, robot: Robot, order: Order) -> None:
        pickup_path = bfs(self.grid, robot.position, order.pickup)
        dropoff_path = bfs(self.grid, order.pickup, order.dropoff)
        if pickup_path is None or dropoff_path is None:
            return

        self._paths[robot.id] = pickup_path[1:]
        robot.status = RobotStatus.TO_PICKUP
        robot.current_order = order
        order.status = OrderStatus.ASSIGNED
        self.events.append(f"Robot {robot.id} takes order {order.id}")

    # Move every robot one cell along its path
    def _move_robots(self) -> None:
        for robot in self.robots:
            path = self._paths[robot.id]
            if path:
                next_cell = path.pop(0)
                robot.move_to(next_cell, BATTERY_PER_STEP)
                if robot.battery < self.lowest_battery:
                    self.lowest_battery = robot.battery

    # Check which robots finished their path
    def _handle_arrivals(self) -> None:
        for robot in self.robots:
            has_arrived = self._paths[robot.id] == []
            if has_arrived and robot.status == RobotStatus.TO_PICKUP:
                self._pick_up_order(robot)
            elif has_arrived and robot.status == RobotStatus.TO_DROPOFF:
                self._deliver_order(robot)
            elif has_arrived and robot.status == RobotStatus.TO_CHARGER:
                self._start_charging(robot)

    # Start charging if the charger has a free slot
    def _start_charging(self, robot: Robot) -> None:
        charger = self._find_charger(robot.position)
        if charger.free_slots > 0:
            charger.occupy()
            robot.status = RobotStatus.CHARGING
            self.events.append(f"Robot {robot.id} is charging")

    # Stop charging and leave the slot
    def _stop_charging(self, robot: Robot) -> None:
        charger = self._find_charger(robot.position)
        charger.release()
        robot.status = RobotStatus.IDLE

    # Take the order and plan the path to the dropoff
    def _pick_up_order(self, robot: Robot) -> None:
        order = robot.current_order
        path = bfs(self.grid, robot.position, order.dropoff)
        self._paths[robot.id] = path[1:]
        robot.status = RobotStatus.TO_DROPOFF
        order.status = OrderStatus.PICKED_UP
        self.events.append(f"Robot {robot.id} picked up order {order.id}")

    # Finish the order and free the robot
    def _deliver_order(self, robot: Robot) -> None:
        order = robot.current_order
        order.status = OrderStatus.DELIVERED
        order.delivered_tick = self.tick + 1
        robot.current_order = None
        robot.status = RobotStatus.IDLE
        self.events.append(f"Robot {robot.id} delivered order {order.id}")

    # Send idle robots to a charger when the strategy says so
    def _send_robots_to_charger(self) -> None:
        for robot in self.robots:
            path = self._find_charger_path(robot)
            if robot.status == RobotStatus.IDLE and path is not None:
                distance = len(path) - 1
                if self._strategy.should_charge(robot, distance):
                    self._send_to_charger(robot)

    # Send one robot to the nearest charger
    def _send_to_charger(self, robot: Robot) -> None:
        path = self._find_charger_path(robot)
        if path is not None:
            self._paths[robot.id] = path[1:]
            robot.status = RobotStatus.TO_CHARGER

    # Charge idle robots that are not ready for a waiting order
    def _prepare_idle_robots(self) -> None:
        if not self._has_waiting_order():
            return

        for robot in self.robots:
            if robot.status == RobotStatus.IDLE and robot.battery < MAX_BATTERY:
                self._send_to_charger(robot)

    # Find the shortest path to a charger
    def _find_charger_path(self, robot: Robot) -> list[Position] | None:
        best_path = None
        for charger in self.grid.chargers:
            path = bfs(self.grid, robot.position, charger)
            if path is None:
                continue
            if best_path is None or len(path) < len(best_path):
                best_path = path

        return best_path

    # Charge robots, and free the full ones
    def _charge_robots(self) -> None:
        for robot in self.robots:
            if robot.status == RobotStatus.CHARGING:
                robot.charge(CHARGE_PER_TICK, MAX_BATTERY)
                if robot.battery == MAX_BATTERY:
                    self._stop_charging(robot)

    # Prepare the simulation with a strategy and a chooser
    def __init__(
        self,
        grid: Grid,
        robots: list[Robot],
        orders: list[Order],
        strategy: ThresholdStrategy | OpportunisticStrategy = ThresholdStrategy(),
        chooser: GreedyChooser | AIChooser | None = None,
    ) -> None:
        if chooser is None:
            chooser = GreedyChooser()

        self.grid = grid
        self.robots = robots
        self.orders = orders
        self.chargers = make_chargers(grid.chargers, CHARGER_SLOTS)
        self.tick = 0
        self.lowest_battery = MAX_BATTERY
        self.events: list[str] = []
        self._dispatch = DispatchService(grid, robots)
        self._chooser = chooser
        self._strategy = strategy

        # The cells each robot still has to visit
        self._paths: dict[int, list[Position]] = {}
        for robot in robots:
            self._paths[robot.id] = []
