from fleet.domain.position import Position
from fleet.repositories.map_repository import FileMapRepository


def test_load_reads_streets_and_buildings(tmp_path):
    map_file = tmp_path / "map.txt"
    map_file.write_text("..#\n.C.\n")

    grid = FileMapRepository(map_file).load()

    assert grid.is_walkable(Position(0, 0))
    assert not grid.is_walkable(Position(2, 0))


def test_load_reads_chargers(tmp_path):
    map_file = tmp_path / "map.txt"
    map_file.write_text("..#\n.C.\n")

    grid = FileMapRepository(map_file).load()

    assert grid.chargers == [Position(1, 1)]
