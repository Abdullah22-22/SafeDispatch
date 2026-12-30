# =========================
# DECISION REPOSITORY
# Saves the AI decisions in a file
# =========================
from fleet.agent.decision_log import Decision


# Turn one decision into a dictionary
def decision_to_dict(decision: Decision) -> dict:
    option_ids = []
    for option in decision.options:
        option_ids.append(option.id)

    return {
        "options": option_ids,
        "choice": decision.choice.id,
        "reply": decision.reply,
        "status": decision.status.value,
        "seconds": decision.seconds,
    }
