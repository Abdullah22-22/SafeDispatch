import csv
from pathlib import Path

from fleet.domain.position import Position
from fleet.domain.robot import Robot


# Make one robot from one row of the file
def make_robot(row: dict[str, str]) -> Robot:
    robot_id = int(row["id"])
    battery = int(row["battery"])
    position = Position(int(row["x"]), int(row["y"]))
    return Robot(id=robot_id, position=position, battery=battery)


# =========================
# FILE ROBOT REPOSITORY CLASS
# Reads the robots from a csv file
# =========================
class FileRobotRepository:
    def __init__(self, file_path: Path) -> None:
        self._file_path = file_path

    # Read the file and make the robots
    def load(self) -> list[Robot]:
        robots = []
        with open(self._file_path, newline="") as file:
            rows = csv.DictReader(file)
            for row in rows:
                robots.append(make_robot(row))
        return robots
