from fleet.agent.ai_chooser import AIChooser
from fleet.agent.prompt import build_prompt
from fleet.services.dispatch_service import RobotOption
import time
from fleet.agent.decision_log import DecisionStatus


class FakeClient:
    def __init__(self, reply: str) -> None:
        self.reply = reply
        self.last_prompt = ""

    def ask(self, prompt: str) -> str:
        self.last_prompt = prompt
        return self.reply


class BrokenClient:
    def ask(self, prompt: str) -> str:
        raise TimeoutError("The AI is too slow")


def make_options() -> list[RobotOption]:
    first = RobotOption(
        id="R1", robot_id=1, distance_to_pickup=2, battery_after_trip=80
    )
    second = RobotOption(
        id="R2", robot_id=2, distance_to_pickup=5, battery_after_trip=60
    )
    return [first, second]


def test_ai_chooser_returns_the_robot_the_ai_chose():
    options = make_options()
    client = FakeClient('{"choice_id": "R2", "reason": "It keeps R1 free."}')
    assert AIChooser(client).choose(options) == options[1]


def test_ai_chooser_sends_the_options_to_the_ai():
    options = make_options()
    client = FakeClient('{"choice_id": "R2", "reason": "It keeps R1 free."}')
    AIChooser(client).choose(options)
    assert client.last_prompt == build_prompt(options)


def test_ai_chooser_takes_first_option_for_bad_json():
    options = make_options()
    client = FakeClient("I choose R2")
    assert AIChooser(client).choose(options) == options[0]


def test_ai_chooser_takes_first_option_for_unknown_robot():
    options = make_options()
    client = FakeClient('{"choice_id": "R9", "reason": "Closest robot."}')
    assert AIChooser(client).choose(options) == options[0]


def test_ai_chooser_takes_first_option_when_the_client_fails():
    options = make_options()
    assert AIChooser(BrokenClient()).choose(options) == options[0]


def test_ai_chooser_does_not_ask_when_there_is_one_robot():
    only_option = make_options()[0]
    client = FakeClient('{"choice_id": "R1", "reason": "Only robot."}')
    assert AIChooser(client).choose([only_option]) == only_option
    assert client.last_prompt == ""


def test_ai_chooser_waits_before_it_asks():
    client = FakeClient('{"choice_id": "R2", "reason": "It keeps R1 free."}')
    chooser = AIChooser(client, delay=0.1)
    start = time.perf_counter()
    chooser.choose(make_options())
    assert time.perf_counter() - start >= 0.05


def test_ai_chooser_saves_a_valid_decision():
    options = make_options()
    reply = '{"choice_id": "R2", "reason": "It keeps R1 free."}'
    chooser = AIChooser(FakeClient(reply))
    chooser.choose(options)
    decision = chooser.decisions[0]
    assert decision.options == options
    assert decision.choice == options[1]
    assert decision.reply == reply
    assert decision.status == DecisionStatus.VALID
    assert decision.seconds >= 0


def test_ai_chooser_saves_an_invalid_decision():
    options = make_options()
    chooser = AIChooser(FakeClient("I choose R2"))
    chooser.choose(options)
    assert chooser.decisions[0].status == DecisionStatus.INVALID
    assert chooser.decisions[0].choice == options[0]


def test_ai_chooser_saves_a_failed_decision():
    chooser = AIChooser(BrokenClient())
    chooser.choose(make_options())
    assert chooser.decisions[0].status == DecisionStatus.FAILED


def test_ai_chooser_saves_nothing_when_it_does_not_ask():
    chooser = AIChooser(FakeClient(""))
    chooser.choose([make_options()[0]])
    assert chooser.decisions == []
