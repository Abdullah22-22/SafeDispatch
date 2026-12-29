from fleet.agent.llm_client import LLMClient
from fleet.config import AI_MODEL


class FakeAnswer:
    def __init__(self, output_text: str) -> None:
        self.output_text = output_text


class FakeInteractions:
    def __init__(self) -> None:
        self.last_model = ""
        self.last_input = ""

    def create(self, model: str, input: str) -> FakeAnswer:
        self.last_model = model
        self.last_input = input
        return FakeAnswer("I choose R1")


class FakeGemini:
    def __init__(self) -> None:
        self.interactions = FakeInteractions()


def test_ask_returns_the_text_of_the_ai():
    assert LLMClient(FakeGemini()).ask("Which robot?") == "I choose R1"


def test_ask_sends_the_model_and_the_prompt():
    gemini = FakeGemini()
    LLMClient(gemini).ask("Which robot?")
    assert gemini.interactions.last_model == AI_MODEL
    assert gemini.interactions.last_input == "Which robot?"
