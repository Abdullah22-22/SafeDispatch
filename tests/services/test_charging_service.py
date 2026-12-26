from fleet.domain.charger import Charger
from fleet.domain.grid import Grid
from fleet.domain.position import Position
from fleet.domain.robot import Robot
from fleet.services.charging_service import (
    ChargerOption,
    make_charger_option,
    make_chargers,
)


def test_make_chargers_gives_each_position_a_charger():
    chargers = make_chargers([Position(0, 0), Position(4, 0)], 2)
    assert chargers == [
        Charger(id=1, position=Position(0, 0), slots=2),
        Charger(id=2, position=Position(4, 0), slots=2),
    ]


def test_make_chargers_without_positions_returns_an_empty_list():
    assert make_chargers([], 2) == []


def test_reachable_charger_has_an_option():
    charger = Charger(id=1, position=Position(4, 0), slots=2)
    robot = Robot(id=1, position=Position(0, 0), battery=4)
    option = make_charger_option(Grid(["....C"]), robot, charger)
    assert option == ChargerOption(charger_id=1, distance=4, free_slots=2)


def test_charger_is_not_an_option_when_battery_is_too_low():
    charger = Charger(id=1, position=Position(4, 0), slots=2)
    robot = Robot(id=1, position=Position(0, 0), battery=3)
    assert make_charger_option(Grid(["....C"]), robot, charger) is None


def test_charger_is_not_an_option_without_a_path():
    charger = Charger(id=1, position=Position(4, 0), slots=2)
    robot = Robot(id=1, position=Position(0, 0), battery=100)
    assert make_charger_option(Grid(["..#.C"]), robot, charger) is None
