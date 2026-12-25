from fleet.domain.order import Order, OrderStatus
from fleet.domain.position import Position


def test_new_order_is_waiting():
    order = Order(
        id=1,
        pickup=Position(2, 0),
        dropoff=Position(9, 4),
        created_tick=0,
    )
    assert order.status == OrderStatus.WAITING
