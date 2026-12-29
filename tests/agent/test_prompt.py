from fleet.agent.prompt import build_prompt
from fleet.services.dispatch_service import RobotOption


def make_options() -> list[RobotOption]:
    first = RobotOption(
        id="R1", robot_id=1, distance_to_pickup=2, battery_after_trip=80
    )
    second = RobotOption(
        id="R2", robot_id=2, distance_to_pickup=5, battery_after_trip=60
    )
    return [first, second]


def test_build_prompt_shows_every_robot():
    prompt = build_prompt(make_options())
    assert '"id": "R1"' in prompt
    assert '"id": "R2"' in prompt


def test_build_prompt_shows_distance_and_battery():
    prompt = build_prompt(make_options())
    assert '"distance_to_pickup": 5' in prompt
    assert '"battery_after_trip": 60' in prompt


def test_build_prompt_asks_for_choice_and_reason():
    prompt = build_prompt(make_options())
    assert "choice_id" in prompt
    assert "reason" in prompt


def test_build_prompt_tells_the_ai_the_goal():
    prompt = build_prompt(make_options())
    assert "lowest average delivery time" in prompt
