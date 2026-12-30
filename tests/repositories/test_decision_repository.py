from fleet.agent.decision_log import Decision, DecisionStatus
from fleet.repositories.decision_repository import decision_to_dict
from fleet.services.dispatch_service import RobotOption


def make_decision() -> Decision:
    first = RobotOption(
        id="R1", robot_id=1, distance_to_pickup=2, battery_after_trip=80
    )
    second = RobotOption(
        id="R2", robot_id=2, distance_to_pickup=5, battery_after_trip=60
    )
    return Decision(
        options=[first, second],
        choice=second,
        reply="I choose R2",
        status=DecisionStatus.INVALID,
        seconds=1.5,
    )


def test_decision_to_dict_keeps_the_robot_ids():
    data = decision_to_dict(make_decision())
    assert data["options"] == ["R1", "R2"]
    assert data["choice"] == "R2"


def test_decision_to_dict_keeps_the_reply_status_and_time():
    data = decision_to_dict(make_decision())
    assert data["reply"] == "I choose R2"
    assert data["status"] == "invalid"
    assert data["seconds"] == 1.5
