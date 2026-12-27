from fleet.domain.order import Order
from fleet.domain.position import Position
from fleet.repositories.order_repository import make_order


def test_make_order_from_a_row():
    row = {
        "tick": "3",
        "pickup_x": "2",
        "pickup_y": "0",
        "drop_x": "9",
        "drop_y": "4",
    }
    assert make_order(row, 1) == Order(
        id=1, pickup=Position(2, 0), dropoff=Position(9, 4), created_tick=3
    )
