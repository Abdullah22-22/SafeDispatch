from fleet.algorithms.pathfinding import bfs
from fleet.domain.grid import Grid
from fleet.domain.order import Order, OrderStatus
from fleet.domain.position import Position
from fleet.domain.robot import Robot, RobotStatus
from fleet.config import (
    BATTERY_PER_STEP,
    CHARGE_PER_TICK,
    CHARGE_THRESHOLD,
    MAX_BATTERY,
)

# =========================
# SIMULATION CLASS
# Runs the fleet step by step:
# gives orders to robots and moves them
# =========================


class Simulation:
    def __init__(self, grid: Grid, robots: list[Robot], orders: list[Order]) -> None:
        self.grid = grid
        self.robots = robots
        self.orders = orders
        self.tick = 0
        self.events: list[str] = []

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
        self._move_robots()
        self._handle_arrivals()
        self.tick += 1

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
                robot = self._find_idle_robot()
                if robot is not None:
                    self._send_to_pickup(robot, order)

    # Find the first robot without work
    def _find_idle_robot(self) -> Robot | None:
        for robot in self.robots:
            if robot.status == RobotStatus.IDLE:
                return robot
        return None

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

    # Check which robots finished their path
    def _handle_arrivals(self) -> None:
        for robot in self.robots:
            has_arrived = self._paths[robot.id] == []
            if has_arrived and robot.status == RobotStatus.TO_PICKUP:
                self._pick_up_order(robot)
            elif has_arrived and robot.status == RobotStatus.TO_DROPOFF:
                self._deliver_order(robot)
            elif has_arrived and robot.status == RobotStatus.TO_CHARGER:
                robot.status = RobotStatus.CHARGING
                self.events.append(f"Robot {robot.id} is charging")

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
        robot.current_order = None
        robot.status = RobotStatus.IDLE
        self.events.append(f"Robot {robot.id} delivered order {order.id}")

    # Send idle robots with low battery to a charger
    def _send_robots_to_charger(self) -> None:
        for robot in self.robots:
            is_low = robot.battery < MAX_BATTERY * CHARGE_THRESHOLD
            if robot.status == RobotStatus.IDLE and is_low:
                path = self._find_charger_path(robot)
                if path is not None:
                    self._paths[robot.id] = path[1:]
                    robot.status = RobotStatus.TO_CHARGER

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
                    robot.status = RobotStatus.IDLE
