from fleet.config import CHARGE_THRESHOLD, MAX_BATTERY, OPPORTUNISTIC_RADIUS
from fleet.domain.robot import Robot


# =========================
# THRESHOLD STRATEGY CLASS
# Charges only when the battery is low
# =========================
class ThresholdStrategy:
    # Decide if an idle robot should go to charge
    def should_charge(self, robot: Robot, charger_distance: int) -> bool:
        if robot.battery < MAX_BATTERY * CHARGE_THRESHOLD:
            return True
        else:
            return False


# =========================
# OPPORTUNISTIC STRATEGY CLASS
# Also charges when a charger is near
# =========================
class OpportunisticStrategy:
    # Decide if an idle robot should go to charge
    def should_charge(self, robot: Robot, charger_distance: int) -> bool:
        limit = MAX_BATTERY * CHARGE_THRESHOLD

        if robot.battery < limit:
            return True
        elif robot.battery < MAX_BATTERY and charger_distance <= OPPORTUNISTIC_RADIUS:
            return True
        else:
            return False
