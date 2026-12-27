from fleet.domain.position import Position
from fleet.domain.robot import Robot
from fleet.repositories.robot_repository import make_robot


def test_make_robot_from_a_row():
    row = {"id": "2", "x": "5", "y": "4", "battery": "60"}
    assert make_robot(row) == Robot(id=2, position=Position(5, 4), battery=60)
