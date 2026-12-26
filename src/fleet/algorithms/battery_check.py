# =========================
# BATTERY CHECK
# Checks if a robot can finish a trip safely
# =========================


# Count the battery needed for the whole trip
def battery_needed(
    to_pickup: int,
    to_dropoff: int,
    to_charger: int,
    safety_margin: int,
    battery_per_step: int,
) -> int:
    total_steps = to_pickup + to_dropoff + to_charger + safety_margin
    return total_steps * battery_per_step


# Check if the robot has enough battery for the trip
def can_complete(battery: int, needed: int) -> bool:
    if battery >= needed:
        return True
    else:
        return False


# Check if the robot can reach a place with its battery
def can_reach(battery: int, steps: int, battery_per_step: int) -> bool:
    if battery >= steps * battery_per_step:
        return True
    else:
        return False
