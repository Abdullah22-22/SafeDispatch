from dataclasses import dataclass
from enum import Enum

from fleet.domain.position import Position
from fleet.domain.order import Order
from fleet.domain.position import Position


# =========================
# ROBOT STATUS CLASS
# What the robot is doing now
# =========================
class RobotStatus(Enum):
    IDLE = "idle"
    TO_PICKUP = "to_pickup"
    TO_DROPOFF = "to_dropoff"
    TO_CHARGER = "to_charger"
    CHARGING = "charging"


# =========================
# ROBOT CLASS
# A delivery robot: knows its position,
# battery and status
# =========================
@dataclass
class Robot:
    id: int
    position: Position
    battery: int
    status: RobotStatus = RobotStatus.IDLE
    current_order: Order | None = None

    # Move to a new cell and use battery
    def move_to(self, position: Position, battery_cost: int) -> None:
        self.position = position
        self.battery -= battery_cost

    # Add battery, but never more than the maximum
    def charge(self, amount: int, max_battery: int) -> None:
        self.battery += amount
        if self.battery > max_battery:
            self.battery = max_battery
