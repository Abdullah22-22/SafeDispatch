from typing import Protocol

from fleet.services.dispatch_service import RobotOption


# =========================
# CHOOSER PROTOCOL
# Any class that can choose one robot
# =========================
class Chooser(Protocol):
    # Choose one robot from the safe options
    def choose(self, options: list[RobotOption]) -> RobotOption: ...


# =========================
# GREEDY CHOOSER CLASS
# Always takes the best option now
# =========================
class GreedyChooser:
    # Choose one robot from the safe options
    def choose(self, options: list[RobotOption]) -> RobotOption:
        return options[0]
