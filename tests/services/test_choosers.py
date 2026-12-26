from fleet.services.choosers import GreedyChooser
from fleet.services.dispatch_service import RobotOption


def test_greedy_chooser_takes_the_first_option():
    nearest = RobotOption(
        id="R2", robot_id=2, distance_to_pickup=1, battery_after_trip=60
    )
    farther = RobotOption(
        id="R1", robot_id=1, distance_to_pickup=5, battery_after_trip=90
    )
    assert GreedyChooser().choose([nearest, farther]) == nearest
