from dataclasses import dataclass

from fleet.algorithms.battery_check import can_reach
from fleet.algorithms.pathfinding import bfs
from fleet.config import BATTERY_PER_STEP
from fleet.domain.charger import Charger
from fleet.domain.grid import Grid
from fleet.domain.position import Position
from fleet.domain.robot import Robot


# =========================
# CHARGER OPTION CLASS
# One charger that a robot can reach
# =========================
@dataclass
class ChargerOption:
    charger_id: int
    distance: int
    free_slots: int


# Make one charger for each position on the map
def make_chargers(positions: list[Position], slots: int) -> list[Charger]:
    chargers = []
    charger_id = 1

    for position in positions:
        charger = Charger(id=charger_id, position=position, slots=slots)
        chargers.append(charger)
        charger_id += 1

    return chargers


# Make the option for one charger, or None if the robot cannot reach it
def make_charger_option(
    grid: Grid, robot: Robot, charger: Charger
) -> ChargerOption | None:
    path = bfs(grid, robot.position, charger.position)
    if path is None:
        return None

    distance = len(path) - 1
    if not can_reach(robot.battery, distance, BATTERY_PER_STEP):
        return None

    return ChargerOption(
        charger_id=charger.id,
        distance=distance,
        free_slots=charger.free_slots,
    )


# Rank an option: nearest first, then lower id
def charger_rank(option: ChargerOption) -> tuple[int, int]:
    return option.distance, option.charger_id


# List the chargers that the robot can reach
def reachable_chargers(
    grid: Grid, robot: Robot, chargers: list[Charger]
) -> list[ChargerOption]:
    options = []

    for charger in chargers:
        option = make_charger_option(grid, robot, charger)

        if option is not None:
            options.append(option)

    options.sort(key=charger_rank)
    return options
