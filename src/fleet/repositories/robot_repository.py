from fleet.domain.position import Position
from fleet.domain.robot import Robot


# Make one robot from one row of the file
def make_robot(row: dict[str, str]) -> Robot:
    robot_id = int(row["id"])
    battery = int(row["battery"])
    position = Position(int(row["x"]), int(row["y"]))
    return Robot(id=robot_id, position=position, battery=battery)
