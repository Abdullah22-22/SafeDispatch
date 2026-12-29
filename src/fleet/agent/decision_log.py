from dataclasses import dataclass
from enum import Enum

from fleet.services.dispatch_service import RobotOption


# =========================
# DECISION STATUS CLASS
# What happened when we asked the AI
# =========================
class DecisionStatus(Enum):
    VALID = "valid"
    INVALID = "invalid"
    FAILED = "failed"


# =========================
# DECISION CLASS
# One choice of the AI and how it went
# =========================
@dataclass
class Decision:
    options: list[RobotOption]
    choice: RobotOption
    reply: str
    status: DecisionStatus
    seconds: float


# Count the decisions with this status
def count_decisions(decisions: list[Decision], status: DecisionStatus) -> int:
    count = 0
    for decision in decisions:
        if decision.status == status:
            count += 1
    return count


# Find the average number of seconds for one decision
def average_decision_time(decisions: list[Decision]) -> float:
    if decisions == []:
        return 0

    total_seconds = 0
    for decision in decisions:
        total_seconds += decision.seconds
    return total_seconds / len(decisions)
