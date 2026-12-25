from dataclasses import dataclass

from fleet.domain.position import Position


# =========================
# CHARGER CLASS
# A charging station with a limited
# number of slots
# =========================
@dataclass
class Charger:
    id: int
    position: Position
    slots: int
    occupied: int = 0

    # Count the empty slots
    @property
    def free_slots(self) -> int:
        return self.slots - self.occupied

    # A robot starts charging
    def occupy(self) -> None:
        self.occupied += 1

    # A robot finished charging
    def release(self) -> None:
        self.occupied -= 1
