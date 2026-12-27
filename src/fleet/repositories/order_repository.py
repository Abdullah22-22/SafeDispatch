from fleet.domain.order import Order
from fleet.domain.position import Position


# Make one order from one row of the file
def make_order(row: dict[str, str], order_id: int) -> Order:
    pickup = Position(int(row["pickup_x"]), int(row["pickup_y"]))
    dropoff = Position(int(row["drop_x"]), int(row["drop_y"]))
    created_tick = int(row["tick"])

    return Order(id=order_id, pickup=pickup, dropoff=dropoff, created_tick=created_tick)
