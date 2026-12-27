# =========================
# MAIN
# Builds the simulation and starts it
# =========================
from pathlib import Path

from fleet.config import FRAME_DELAY
from fleet.interfaces.console.console_app import run_console
from fleet.repositories.map_repository import FileMapRepository
from fleet.repositories.order_repository import FileOrderRepository
from fleet.repositories.robot_repository import FileRobotRepository
from fleet.services.simulation import Simulation

MAP_FILE = Path("data/helsinki_center.txt")
ROBOT_FILE = Path("data/robots.csv")
ORDER_FILE = Path("data/orders.csv")


# Build everything and run it
def main() -> None:
    grid = FileMapRepository(MAP_FILE).load()
    robots = FileRobotRepository(ROBOT_FILE).load()
    orders = FileOrderRepository(ORDER_FILE).load()
    simulation = Simulation(grid, robots=robots, orders=orders)
    run_console(simulation, FRAME_DELAY)


if __name__ == "__main__":
    main()
