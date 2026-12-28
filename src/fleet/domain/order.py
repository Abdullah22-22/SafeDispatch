from dataclasses import dataclass
from enum import Enum

from fleet.domain.position import Position


# =========================
# ORDER STATUS CLASS
# Where the order is in its journey
# =========================
class OrderStatus(Enum):
    WAITING = "waiting"
    ASSIGNED = "assigned"
    PICKED_UP = "picked_up"
    DELIVERED = "delivered"


# =========================
# ORDER CLASS
# A delivery order: where to pick up
# and where to drop off
# =========================
@dataclass
class Order:
    id: int
    pickup: Position
    dropoff: Position
    created_tick: int
    status: OrderStatus = OrderStatus.WAITING
    delivered_tick: int | None = None
