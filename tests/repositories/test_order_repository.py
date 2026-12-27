from fleet.domain.order import Order
from fleet.domain.position import Position
from fleet.repositories.order_repository import FileOrderRepository, make_order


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


def test_load_reads_all_orders(tmp_path):
    order_file = tmp_path / "orders.csv"
    order_file.write_text(
        "tick,pickup_x,pickup_y,drop_x,drop_y\n0,2,0,9,4\n3,0,4,7,0\n"
    )
    assert FileOrderRepository(order_file).load() == [
        Order(id=1, pickup=Position(2, 0), dropoff=Position(9, 4), created_tick=0),
        Order(id=2, pickup=Position(0, 4), dropoff=Position(7, 0), created_tick=3),
    ]


def test_load_file_without_orders_returns_an_empty_list(tmp_path):
    order_file = tmp_path / "orders.csv"
    order_file.write_text("tick,pickup_x,pickup_y,drop_x,drop_y\n")
    assert FileOrderRepository(order_file).load() == []
