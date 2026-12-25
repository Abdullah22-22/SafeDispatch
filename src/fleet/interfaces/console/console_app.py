import time

from fleet.config import TICK_LIMIT
from fleet.domain.grid import Grid
from fleet.domain.position import Position
from fleet.domain.robot import Robot
from fleet.services.simulation import Simulation

ROBOT = "R"

# =========================
# CONSOLE APP
# Shows the simulation as text on the screen
# =========================


# Check if a robot stands on this cell
def has_robot(robots: list[Robot], position: Position) -> bool:
    for robot in robots:
        if robot.position == position:
            return True
    return False


# Draw the map as text, with R for each robot
def draw_map(grid: Grid, robots: list[Robot]) -> str:
    lines = []
    for y, row in enumerate(grid.rows):
        line = ""
        for x, cell in enumerate(row):
            if has_robot(robots, Position(x, y)):
                line += ROBOT
            else:
                line += cell
        lines.append(line)
    return "\n".join(lines)


# Print the map, robots and events of this moment
def print_tick(simulation: Simulation) -> None:
    print(f"Tick {simulation.tick}")
    print(draw_map(simulation.grid, simulation.robots))
    for robot in simulation.robots:
        print(f"Robot {robot.id}: {robot.status.value}, battery {robot.battery}")
    for event in simulation.events:
        print(f"> {event}")
    print()


# Run the simulation until all orders are delivered
def run_console(simulation: Simulation, delay: float) -> None:
    while not simulation.is_finished() and simulation.tick < TICK_LIMIT:
        simulation.step()
        print_tick(simulation)
        time.sleep(delay)
