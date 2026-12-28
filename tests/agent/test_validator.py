from fleet.agent.validator import parse_reply


def test_parse_reply_returns_a_dictionary():
    reply = '{"choice_id": "R2", "reason": "Closest robot."}'
    assert parse_reply(reply) == {"choice_id": "R2", "reason": "Closest robot."}


def test_parse_reply_returns_none_for_bad_json():
    assert parse_reply("I choose R2") is None


def test_parse_reply_returns_none_for_empty_text():
    assert parse_reply("") is None


def test_parse_reply_returns_none_when_json_is_not_an_object():
    assert parse_reply('["R2"]') is None
