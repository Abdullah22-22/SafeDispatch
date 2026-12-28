import json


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
