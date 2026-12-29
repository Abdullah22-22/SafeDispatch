# =========================
# COMPARE AI
# Runs Greedy and the AI on the same data
# =========================
from pathlib import Path

from compare import BUSY_FILE, QUIET_FILE, print_line, run_strategy
from fleet.agent.ai_chooser import AIChooser
from fleet.agent.decision_log import (
    Decision,
    DecisionStatus,
    average_decision_time,
    count_decisions,
)
from fleet.agent.llm_client import LLMClient, make_gemini
from fleet.config import AI_DELAY
from fleet.services.strategies import ThresholdStrategy


# Run Greedy and the AI on one day
def compare_day(name: str, order_file: Path) -> None:
    print(name)
    print_line("Greedy", run_strategy(order_file, ThresholdStrategy()))

    chooser = AIChooser(LLMClient(make_gemini()), delay=AI_DELAY)
    print_line("AI", run_strategy(order_file, ThresholdStrategy(), chooser))
    print_decisions(chooser.decisions)


# Compare both choosers on a quiet day and a busy day
def main() -> None:
    compare_day("Quiet day", QUIET_FILE)
    compare_day("Busy day", BUSY_FILE)


# Print how the AI decisions went
def print_decisions(decisions: list[Decision]) -> None:
    total = len(decisions)
    invalid = count_decisions(decisions, DecisionStatus.INVALID)
    failed = count_decisions(decisions, DecisionStatus.FAILED)
    average = average_decision_time(decisions)
    print(
        f"AI decisions: {total}, invalid {invalid}, "
        f"failed {failed}, average {average:.1f} seconds"
    )


if __name__ == "__main__":
    main()
