from fleet.domain.position import Position
from fleet.domain.robot import Robot
from fleet.repositories.robot_repository import FileRobotRepository, make_robot


def test_make_robot_from_a_row():
    row = {"id": "2", "x": "5", "y": "4", "battery": "60"}
    assert make_robot(row) == Robot(id=2, position=Position(5, 4), battery=60)


def test_load_reads_all_robots(tmp_path):
    robot_file = tmp_path / "robots.csv"
    robot_file.write_text("id,x,y,battery\n1,0,0,100\n2,5,4,60\n")
    assert FileRobotRepository(robot_file).load() == [
        Robot(id=1, position=Position(0, 0), battery=100),
        Robot(id=2, position=Position(5, 4), battery=60),
    ]


def test_load_file_without_robots_returns_an_empty_list(tmp_path):
    robot_file = tmp_path / "robots.csv"
    robot_file.write_text("id,x,y,battery\n")
    assert FileRobotRepository(robot_file).load() == []
