from dataclasses import dataclass

from fleet.domain.grid import Grid
from fleet.domain.robot import Robot
from fleet.algorithms.distance_map import multi_source_bfs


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
