# =========================
# CONSOLE APP
# Shows the simulation as text on the screen
# =========================
import time

from fleet.config import TICK_LIMIT
from fleet.domain.grid import Grid
from fleet.domain.order import OrderStatus
from fleet.domain.position import Position
from fleet.domain.robot import Robot
from fleet.services.metrics import average_delivery_time, count_orders
from fleet.services.simulation import Simulation

ROBOT = "R"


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


# Print the results of the whole run
def print_results(simulation: Simulation) -> None:
    delivered = count_orders(simulation.orders, OrderStatus.DELIVERED)
    waiting = count_orders(simulation.orders, OrderStatus.WAITING)
    average = average_delivery_time(simulation.orders)

    print(f"Delivered: {delivered}")
    print(f"Waiting: {waiting}")
    print(f"Average delivery time: {average:.1f}")


# Run the simulation until all orders are delivered
def run_console(simulation: Simulation, delay: float) -> None:
    while not simulation.is_finished() and simulation.tick < TICK_LIMIT:
        simulation.step()
        print_tick(simulation)
        time.sleep(delay)

    print_results(simulation)
