from fleet.algorithms.pathfinding import bfs
from fleet.config import BATTERY_PER_STEP
from fleet.domain.grid import Grid
from fleet.domain.order import Order, OrderStatus
from fleet.domain.position import Position
from fleet.domain.robot import Robot, RobotStatus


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

        # The cells each robot still has to visit
        self._paths: dict[int, list[Position]] = {}
        for robot in robots:
            self._paths[robot.id] = []

    # Run one moment of time
    def step(self) -> None:
        self._assign_orders()
        self._move_robots()
        self._handle_arrivals()
        self.tick += 1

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

    # Move every robot one cell along its path Move every robot one cell along its path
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

    # Take the order and plan the path to the dropoff
    def _pick_up_order(self, robot: Robot) -> None:
        order = robot.current_order
        path = bfs(self.grid, robot.position, order.dropoff)
        self._paths[robot.id] = path[1:]
        robot.status = RobotStatus.TO_DROPOFF
        order.status = OrderStatus.PICKED_UP

    # Finish the order and free the robot
    def _deliver_order(self, robot: Robot) -> None:
        robot.current_order.status = OrderStatus.DELIVERED
        robot.current_order = None
        robot.status = RobotStatus.IDLE
