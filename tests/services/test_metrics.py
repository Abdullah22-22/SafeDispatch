from fleet.domain.order import Order, OrderStatus
from fleet.domain.position import Position
from fleet.services.metrics import average_delivery_time, count_orders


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


def test_average_delivery_time_uses_only_delivered_orders():
    first = make_order(1, OrderStatus.DELIVERED)
    first.delivered_tick = 10
    second = make_order(2, OrderStatus.DELIVERED)
    second.created_tick = 2
    second.delivered_tick = 8
    waiting = make_order(3, OrderStatus.WAITING)
    assert average_delivery_time([first, second, waiting]) == 8


def test_average_delivery_time_without_deliveries_is_zero():
    assert average_delivery_time([make_order(1, OrderStatus.WAITING)]) == 0
