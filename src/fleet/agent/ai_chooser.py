import time

from fleet.agent.prompt import build_prompt
from fleet.agent.validator import validate_choice
from fleet.services.dispatch_service import RobotOption
from fleet.agent.decision_log import Decision, DecisionStatus


# =========================
# AI CHOOSER CLASS
# Asks the AI to choose a robot,
# and takes the best option if the AI fails
# =========================
class AIChooser:
    def __init__(self, client, delay: float = 0) -> None:
        self._client = client
        self._delay = delay
        self.decisions: list[Decision] = []

    # Choose one robot from the safe options
    def choose(self, options: list[RobotOption]) -> RobotOption:
        if len(options) == 1:
            return options[0]

        prompt = build_prompt(options)
        time.sleep(self._delay)
        start = time.perf_counter()

        try:
            reply = self._client.ask(prompt)
        except Exception:
            seconds = time.perf_counter() - start
            self._save_decision(options, options[0], "", DecisionStatus.FAILED, seconds)
            return options[0]

        seconds = time.perf_counter() - start
        choice = validate_choice(reply, options)
        if choice is None:
            self._save_decision(
                options, options[0], reply, DecisionStatus.INVALID, seconds
            )
            return options[0]

        self._save_decision(options, choice, reply, DecisionStatus.VALID, seconds)
        return choice

        # Save one decision in the list

    def _save_decision(
        self,
        options: list[RobotOption],
        choice: RobotOption,
        reply: str,
        status: DecisionStatus,
        seconds: float,
    ) -> None:
        decision = Decision(
            options=options,
            choice=choice,
            reply=reply,
            status=status,
            seconds=seconds,
        )
        self.decisions.append(decision)
