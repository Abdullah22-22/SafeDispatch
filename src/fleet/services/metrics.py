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
