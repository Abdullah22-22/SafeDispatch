from fleet.domain.order import Order, OrderStatus
from fleet.domain.position import Position
from fleet.services.metrics import count_orders


def make_order(order_id: int, status: OrderStatus) -> Order:
    return Order(
        id=order_id,
        pickup=Position(0, 0),
        dropoff=Position(1, 0),
        created_tick=0,
        status=status,
    )


def test_count_orders_counts_only_this_status():
    orders = [
        make_order(1, OrderStatus.DELIVERED),
        make_order(2, OrderStatus.WAITING),
        make_order(3, OrderStatus.DELIVERED),
    ]
    assert count_orders(orders, OrderStatus.DELIVERED) == 2
    assert count_orders(orders, OrderStatus.WAITING) == 1


def test_count_orders_without_orders_is_zero():
    assert count_orders([], OrderStatus.DELIVERED) == 0
