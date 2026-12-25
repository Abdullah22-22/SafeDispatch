from fleet.domain.grid import Grid
from fleet.domain.position import Position
from fleet.domain.robot import Robot

ROBOT = "R"

# =========================
# CONSOLE APP
# Shows the simulation as text on the screen
# =========================


# Check if a robot stands on this cell
def has_robot(robots: list[Robot], position: Position) -> bool:
    for robot in robots:
        if robot.position == position:
            return True
    return False


# Draw the map as text, with R for each robot
def draw_map(grid: Grid, robots: list[Robot]) -> str:
    lines = []
    for y, row in enumerate(grid.rows):
        line = ""
        for x, cell in enumerate(row):
            if has_robot(robots, Position(x, y)):
                line += ROBOT
            else:
                line += cell
        lines.append(line)
    return "\n".join(lines)
