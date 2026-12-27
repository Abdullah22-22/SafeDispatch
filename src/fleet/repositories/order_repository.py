import csv
from pathlib import Path

from fleet.domain.order import Order
from fleet.domain.position import Position


# Make one order from one row of the file
def make_order(row: dict[str, str], order_id: int) -> Order:
    pickup = Position(int(row["pickup_x"]), int(row["pickup_y"]))
    dropoff = Position(int(row["drop_x"]), int(row["drop_y"]))
    created_tick = int(row["tick"])

    return Order(id=order_id, pickup=pickup, dropoff=dropoff, created_tick=created_tick)


# =========================
# FILE ORDER REPOSITORY CLASS
# Reads the orders from a csv file
# =========================
class FileOrderRepository:
    def __init__(self, file_path: Path) -> None:
        self._file_path = file_path

    # Read the file and make the orders
    def load(self) -> list[Order]:
        orders = []
        order_id = 1

        with open(self._file_path, newline="") as file:
            rows = csv.DictReader(file)
            for row in rows:
                orders.append(make_order(row, order_id))
                order_id += 1
        return orders
