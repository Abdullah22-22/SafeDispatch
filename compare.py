# =========================
# COMPARE
# Runs both charging strategies on the same data
# =========================
from pathlib import Path

from fleet.config import TICK_LIMIT
from fleet.domain.order import OrderStatus
from fleet.repositories.map_repository import FileMapRepository
from fleet.repositories.order_repository import FileOrderRepository
from fleet.repositories.robot_repository import FileRobotRepository
from fleet.services.metrics import average_delivery_time, count_orders
from fleet.services.simulation import Simulation
from fleet.services.strategies import OpportunisticStrategy, ThresholdStrategy
from fleet.agent.ai_chooser import AIChooser

MAP_FILE = Path("data/helsinki_center.txt")
ROBOT_FILE = Path("data/robots.csv")
QUIET_FILE = Path("data/orders_quiet.csv")
BUSY_FILE = Path("data/orders_busy.csv")


# Load fresh data, run one strategy to the end and return the simulation
def run_strategy(
    order_file: Path,
    strategy: ThresholdStrategy | OpportunisticStrategy,
    chooser: AIChooser | None = None,
) -> Simulation:
    grid = FileMapRepository(MAP_FILE).load()
    robots = FileRobotRepository(ROBOT_FILE).load()
    orders = FileOrderRepository(order_file).load()

    simulation = Simulation(grid, robots, orders, strategy, chooser)
    simulation.run(TICK_LIMIT)
    return simulation


# Print one line with the results
def print_line(name: str, simulation: Simulation) -> None:
    delivered = count_orders(simulation.orders, OrderStatus.DELIVERED)
    average = average_delivery_time(simulation.orders)
    print(
        f"{name}: delivered {delivered}, average time {average:.1f}, "
        f"ticks {simulation.tick}, lowest battery {simulation.lowest_battery}"
    )


# Compare both strategies on a quiet day and a busy day
def main() -> None:
    print("Quiet day")
    print_line("Threshold", run_strategy(QUIET_FILE, ThresholdStrategy()))
    print_line("Opportunistic", run_strategy(QUIET_FILE, OpportunisticStrategy()))
    print("Busy day")
    print_line("Threshold", run_strategy(BUSY_FILE, ThresholdStrategy()))
    print_line("Opportunistic", run_strategy(BUSY_FILE, OpportunisticStrategy()))


if __name__ == "__main__":
    main()
