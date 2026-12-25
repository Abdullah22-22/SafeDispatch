from fleet.algorithms.pathfinding import bfs
from fleet.domain.grid import Grid
from fleet.domain.position import Position


def test_same_cell_returns_only_start():
    grid = Grid(["..."])
    assert bfs(grid, Position(0, 0), Position(0, 0)) == [Position(0, 0)]


def test_straight_line():
    grid = Grid(["..."])
    path = bfs(grid, Position(0, 0), Position(2, 0))
    assert path == [Position(0, 0), Position(1, 0), Position(2, 0)]


def test_goes_around_a_building():
    grid = Grid(["...", ".#.", "..."])
    path = bfs(grid, Position(0, 1), Position(2, 1))
    assert len(path) == 5
    assert Position(1, 1) not in path


def test_returns_none_when_unreachable():
    grid = Grid([".#."])
    assert bfs(grid, Position(0, 0), Position(2, 0)) is None


def test_returns_none_when_goal_is_outside_the_map():
    grid = Grid(["..."])
    assert bfs(grid, Position(0, 0), Position(9, 9)) is None
