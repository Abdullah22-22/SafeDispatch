from fleet.services.dispatch_service import RobotOption


# =========================
# GREEDY CHOOSER CLASS
# Always takes the best option now
# =========================
class GreedyChooser:
    # Choose one robot from the safe options
    def choose(self, options: list[RobotOption]) -> RobotOption:
        return options[0]
