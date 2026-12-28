# =========================
# METRICS
# Measures the results of a run
# =========================
from fleet.domain.order import Order, OrderStatus


# Count the orders with this status
def count_orders(orders: list[Order], status: OrderStatus) -> int:
    count = 0
    for order in orders:
        if order.status == status:
            count += 1

    return count


# Find the average delivery time of the delivered orders
def average_delivery_time(orders: list[Order]) -> float:
    total = 0
    count = 0

    for order in orders:
        if order.status == OrderStatus.DELIVERED:
            total += order.delivered_tick - order.created_tick
            count += 1

    if count == 0:
        return 0

    return total / count
