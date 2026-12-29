from fleet.agent.prompt import build_prompt
from fleet.agent.validator import validate_choice
from fleet.services.dispatch_service import RobotOption


# =========================
# AI CHOOSER CLASS
# Asks the AI to choose a robot,
# and takes the best option if the AI fails
# =========================
class AIChooser:
    def __init__(self, client) -> None:
        self._client = client

    # Choose one robot from the safe options
    def choose(self, options: list[RobotOption]) -> RobotOption:
        if len(options) == 1:
            return options[0]

        prompt = build_prompt(options)

        try:
            reply = self._client.ask(prompt)
        except Exception:
            return options[0]

        choice = validate_choice(reply, options)
        if choice is None:
            return options[0]
        return choice
