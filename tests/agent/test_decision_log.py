from fleet.agent.decision_log import (
    Decision,
    DecisionStatus,
    average_decision_time,
    count_decisions,
)
from fleet.services.dispatch_service import RobotOption


def make_decision(status: DecisionStatus, seconds: float = 1.0) -> Decision:
    option = RobotOption(
        id="R1", robot_id=1, distance_to_pickup=2, battery_after_trip=80
    )
    return Decision(
        options=[option], choice=option, reply="", status=status, seconds=seconds
    )


def test_count_decisions_counts_one_status():
    decisions = [
        make_decision(DecisionStatus.VALID),
        make_decision(DecisionStatus.INVALID),
        make_decision(DecisionStatus.VALID),
    ]
    assert count_decisions(decisions, DecisionStatus.VALID) == 2
    assert count_decisions(decisions, DecisionStatus.INVALID) == 1


def test_count_decisions_is_zero_when_nothing_matches():
    decisions = [make_decision(DecisionStatus.VALID)]
    assert count_decisions(decisions, DecisionStatus.FAILED) == 0


def test_count_decisions_is_zero_for_empty_list():
    assert count_decisions([], DecisionStatus.VALID) == 0


def test_average_decision_time():
    decisions = [
        make_decision(DecisionStatus.VALID, seconds=1.0),
        make_decision(DecisionStatus.VALID, seconds=3.0),
    ]
    assert average_decision_time(decisions) == 2.0


def test_average_decision_time_is_zero_for_empty_list():
    assert average_decision_time([]) == 0
