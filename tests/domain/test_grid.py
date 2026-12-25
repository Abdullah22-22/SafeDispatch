from fleet.domain.grid import Grid
from fleet.domain.position import Position

ROWS = [
    "..#",
    ".C.",
]


def test_street_is_walkable():
    assert Grid(ROWS).is_walkable(Position(0, 0))


def test_charger_is_walkable():
    assert Grid(ROWS).is_walkable(Position(1, 1))


def test_building_is_not_walkable():
    assert not Grid(ROWS).is_walkable(Position(2, 0))


def test_outside_the_map_is_not_walkable():
    grid = Grid(ROWS)
    assert not grid.is_walkable(Position(-1, 0))
    assert not grid.is_walkable(Position(3, 0))
    assert not grid.is_walkable(Position(0, 2))


def test_neighbours_returns_only_walkable_cells():
    neighbours = Grid(ROWS).neighbours(Position(1, 0))
    assert set(neighbours) == {Position(0, 0), Position(1, 1)}


def test_chargers_returns_their_positions():
    assert Grid(ROWS).chargers == [Position(1, 1)]


def test_rows_returns_the_map_lines():
    assert Grid(ROWS).rows == ["..#", ".C."]
