import json
from fleet.services.dispatch_service import RobotOption

# =========================
# VALIDATOR
# Checks the reply of the AI before we use it
# =========================


# Turn the reply text into a dictionary, or None if it is wrong
def parse_reply(reply: str) -> dict | None:
    try:
        data = json.loads(reply)
    except json.JSONDecodeError:
        return None

    if isinstance(data, dict):
        return data

    else:
        return None


# Find the option with this id, or None if it does not exist
def find_option(options: list[RobotOption], choice_id: str) -> RobotOption | None:
    for option in options:
        if option.id == choice_id:
            return option
    return None


# Check the full reply and return the chosen option, or None if it is wrong
def validate_choice(reply: str, options: list[RobotOption]) -> RobotOption | None:
    data = parse_reply(reply)
    if data is None:
        return None

    reason = data.get("reason")
    if not reason:
        return None

    choice_id = data.get("choice_id")
    return find_option(options, choice_id)
