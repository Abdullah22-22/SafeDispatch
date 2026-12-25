from fleet.algorithms.distance_map import multi_source_bfs
from fleet.domain.grid import Grid
from fleet.domain.position import Position


def test_distances_from_one_source():
    grid = Grid(["C..."])
    distances = multi_source_bfs(grid, [Position(0, 0)])
    assert distances == {
        Position(0, 0): 0,
        Position(1, 0): 1,
        Position(2, 0): 2,
        Position(3, 0): 3,
    }


def test_uses_the_nearest_source():
    grid = Grid(["C...C"])
    distances = multi_source_bfs(grid, [Position(0, 0), Position(4, 0)])
    assert distances[Position(2, 0)] == 2
    assert distances[Position(3, 0)] == 1
    assert distances[Position(4, 0)] == 0


def test_distance_goes_around_buildings():
    grid = Grid(["C#.", "..."])
    distances = multi_source_bfs(grid, [Position(0, 0)])
    assert distances[Position(2, 0)] == 4


def test_unreachable_cell_is_not_in_the_result():
    grid = Grid(["C#."])
    distances = multi_source_bfs(grid, [Position(0, 0)])
    assert Position(2, 0) not in distances


def test_no_sources_returns_an_empty_result():
    grid = Grid(["..."])
    assert multi_source_bfs(grid, []) == {}
