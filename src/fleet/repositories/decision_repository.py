# =========================
# DECISION REPOSITORY
# Saves the AI decisions in a file
# =========================
import json
from pathlib import Path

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


# =========================
# FILE DECISION REPOSITORY CLASS
# Writes the AI decisions to a JSON file
# =========================
class FileDecisionRepository:
    def __init__(self, path: Path) -> None:
        self._path = path

    # Save all decisions in the file
    def save(self, decisions: list[Decision]) -> None:
        rows = []
        for decision in decisions:
            row = decision_to_dict(decision)
            rows.append(row)

        text = json.dumps(rows, indent=2)
        self._path.write_text(text, encoding="utf-8")
