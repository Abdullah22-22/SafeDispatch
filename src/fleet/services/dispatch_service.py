from dataclasses import dataclass

from fleet.algorithms.battery_check import battery_needed, can_complete
from fleet.config import BATTERY_PER_STEP, MAX_OPTIONS, SAFETY_MARGIN
from fleet.algorithms.distance_map import multi_source_bfs
from fleet.algorithms.pathfinding import bfs
from fleet.domain.grid import Grid
from fleet.domain.order import Order
from fleet.domain.robot import Robot, RobotStatus


# =========================
# ROBOT OPTION CLASS
# One safe robot that can take an order
# =========================
@dataclass
class RobotOption:
    id: str
    robot_id: int
    distance_to_pickup: int
    battery_after_trip: int


# Rank an option: nearest first, then more battery, then lower id
def option_rank(option: RobotOption) -> tuple[int, int, int]:
    return option.distance_to_pickup, -option.battery_after_trip, option.robot_id


# =========================
# DISPATCH SERVICE CLASS
# Finds the robots that can safely
# take an order
# =========================
class DispatchService:
    def __init__(self, grid: Grid, robots: list[Robot]) -> None:
        self._grid = grid
        self._robots = robots
        self._charger_distances = multi_source_bfs(grid, grid.chargers)

    # List the robots that can safely take this order
    def safe_robot_options(self, order: Order) -> list[RobotOption]:
        options = []

        for robot in self._robots:
            if robot.status == RobotStatus.IDLE:
                option = self._make_option(robot, order)
                if option is not None:
                    options.append(option)

        options.sort(key=option_rank)
        return options[:MAX_OPTIONS]

    # Make the option for one robot, or None if it is not safe
    def _make_option(self, robot: Robot, order: Order) -> RobotOption | None:
        pickup_path = bfs(self._grid, robot.position, order.pickup)
        dropoff_path = bfs(self._grid, order.pickup, order.dropoff)

        if pickup_path is None or dropoff_path is None:
            return None
        if order.dropoff not in self._charger_distances:
            return None

        to_pickup = len(pickup_path) - 1
        to_dropoff = len(dropoff_path) - 1
        to_charger = self._charger_distances[order.dropoff]

        needed = battery_needed(
            to_pickup, to_dropoff, to_charger, SAFETY_MARGIN, BATTERY_PER_STEP
        )
        if not can_complete(robot.battery, needed):
            return None

        battery_used = (to_pickup + to_dropoff) * BATTERY_PER_STEP
        return RobotOption(
            id=f"R{robot.id}",
            robot_id=robot.id,
            distance_to_pickup=to_pickup,
            battery_after_trip=robot.battery - battery_used,
        )
