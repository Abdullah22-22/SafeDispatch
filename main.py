# =========================
# MAIN
# Builds the simulation and starts it
# =========================
from pathlib import Path

from fleet.config import FRAME_DELAY
from fleet.domain.order import Order
from fleet.domain.position import Position
from fleet.domain.robot import Robot
from fleet.interfaces.console.console_app import run_console
from fleet.repositories.map_repository import FileMapRepository
from fleet.services.simulation import Simulation

MAP_FILE = Path("data/helsinki_center.txt")


# Create the orders for the demo
def make_orders() -> list[Order]:
    return [
        Order(id=1, pickup=Position(3, 0), dropoff=Position(10, 3), created_tick=0),
        Order(id=2, pickup=Position(14, 6), dropoff=Position(4, 7), created_tick=5),
        Order(id=3, pickup=Position(7, 0), dropoff=Position(0, 6), created_tick=20),
    ]


# Build everything and run it
def main() -> None:
    grid = FileMapRepository(MAP_FILE).load()
    robot = Robot(id=1, position=Position(0, 0), battery=50)
    simulation = Simulation(grid, robots=[robot], orders=make_orders())
    run_console(simulation, FRAME_DELAY)


if __name__ == "__main__":
    main()
