from fleet.services.dispatch_service import RobotOption
from fleet.agent.validator import (
    extract_json,
    find_option,
    parse_reply,
    validate_choice,
)


def test_parse_reply_returns_a_dictionary():
    reply = '{"choice_id": "R2", "reason": "Closest robot."}'
    assert parse_reply(reply) == {"choice_id": "R2", "reason": "Closest robot."}


def test_parse_reply_returns_none_for_bad_json():
    assert parse_reply("I choose R2") is None


def test_parse_reply_returns_none_for_empty_text():
    assert parse_reply("") is None


def test_parse_reply_returns_none_when_json_is_not_an_object():
    assert parse_reply('["R2"]') is None


def make_options() -> list[RobotOption]:
    first = RobotOption(
        id="R1", robot_id=1, distance_to_pickup=2, battery_after_trip=80
    )
    second = RobotOption(
        id="R2", robot_id=2, distance_to_pickup=5, battery_after_trip=60
    )
    return [first, second]


def test_find_option_returns_the_first_option():
    options = make_options()
    assert find_option(options, "R1") == options[0]


def test_find_option_returns_the_second_option():
    options = make_options()
    assert find_option(options, "R2") == options[1]


def test_find_option_returns_none_for_unknown_id():
    assert find_option(make_options(), "R9") is None


def test_find_option_returns_none_for_empty_list():
    assert find_option([], "R1") is None


def test_validate_choice_returns_the_chosen_option():
    options = make_options()
    reply = '{"choice_id": "R2", "reason": "It keeps R1 free."}'
    assert validate_choice(reply, options) == options[1]


def test_validate_choice_returns_none_for_bad_json():
    assert validate_choice("I choose R2", make_options()) is None


def test_validate_choice_returns_none_for_unknown_id():
    reply = '{"choice_id": "R9", "reason": "Closest robot."}'
    assert validate_choice(reply, make_options()) is None


def test_validate_choice_returns_none_when_choice_id_is_missing():
    reply = '{"reason": "Closest robot."}'
    assert validate_choice(reply, make_options()) is None


def test_validate_choice_returns_none_when_reason_is_missing():
    reply = '{"choice_id": "R2"}'
    assert validate_choice(reply, make_options()) is None


def test_validate_choice_returns_none_for_empty_reason():
    reply = '{"choice_id": "R2", "reason": ""}'
    assert validate_choice(reply, make_options()) is None


def test_extract_json_removes_code_marks():
    reply = '```json\n{"choice_id": "R2"}\n```'
    assert extract_json(reply) == '{"choice_id": "R2"}'


def test_extract_json_keeps_a_clean_reply():
    assert extract_json('{"choice_id": "R2"}') == '{"choice_id": "R2"}'


def test_extract_json_keeps_text_without_json():
    assert extract_json("I choose R2") == "I choose R2"


def test_parse_reply_reads_json_inside_code_marks():
    reply = '```json\n{"choice_id": "R2"}\n```'
    assert parse_reply(reply) == {"choice_id": "R2"}
