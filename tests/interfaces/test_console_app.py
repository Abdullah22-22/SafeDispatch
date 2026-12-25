from fleet.domain.grid import Grid
from fleet.domain.position import Position
from fleet.domain.robot import Robot
from fleet.interfaces.console.console_app import draw_map


def test_draw_map_shows_the_robot():
    grid = Grid(["..C", ".#."])
    robot = Robot(id=1, position=Position(0, 0), battery=100)
    assert draw_map(grid, [robot]) == "R.C\n.#."


def test_draw_map_without_robots_shows_only_the_map():
    grid = Grid(["..C", ".#."])
    assert draw_map(grid, []) == "..C\n.#."
