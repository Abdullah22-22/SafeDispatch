import json
from pathlib import Path

from fleet.agent.decision_log import Decision, DecisionStatus
from fleet.repositories.decision_repository import (
    FileDecisionRepository,
    decision_to_dict,
)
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


def test_save_writes_every_decision(tmp_path: Path):
    path = tmp_path / "decisions.json"
    decision = make_decision()
    FileDecisionRepository(path).save([decision, decision])
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data == [decision_to_dict(decision), decision_to_dict(decision)]


def test_save_writes_an_empty_list(tmp_path: Path):
    path = tmp_path / "decisions.json"
    FileDecisionRepository(path).save([])
    assert json.loads(path.read_text(encoding="utf-8")) == []
