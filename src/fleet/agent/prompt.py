import json

from fleet.services.dispatch_service import RobotOption

# =========================
# PROMPT
# Writes the question that we send to the AI
# =========================

INSTRUCTIONS = """You choose one robot for a delivery order.
The goal is the lowest average delivery time for all orders.
All the robots in the list are safe.
Choose exactly one robot and give a short reason.
Reply with JSON only, in this format:
{"choice_id": "<robot id>", "reason": "<short reason>"}

Robots:
"""


# Write the question for the AI with all the safe options
def build_prompt(options: list[RobotOption]) -> str:
    robots = []
    for option in options:
        robot = {
            "id": option.id,
            "distance_to_pickup": option.distance_to_pickup,
            "battery_after_trip": option.battery_after_trip,
        }
        robots.append(robot)

    robots_text = json.dumps(robots)
    return INSTRUCTIONS + robots_text
