from fleet.domain.charger import Charger
from fleet.domain.grid import Grid
from fleet.domain.position import Position
from fleet.domain.robot import Robot
from fleet.services.charging_service import (
    ChargerOption,
    make_charger_option,
    make_chargers,
    reachable_chargers,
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


def test_all_reachable_chargers_are_listed():
    chargers = make_chargers([Position(0, 0), Position(5, 0)], 1)
    robot = Robot(id=1, position=Position(1, 0), battery=4)
    assert reachable_chargers(Grid(["C....C"]), robot, chargers) == [
        ChargerOption(charger_id=1, distance=1, free_slots=1),
        ChargerOption(charger_id=2, distance=4, free_slots=1),
    ]


def test_charger_that_is_too_far_is_not_listed():
    chargers = make_chargers([Position(0, 0), Position(5, 0)], 1)
    robot = Robot(id=1, position=Position(1, 0), battery=3)
    assert reachable_chargers(Grid(["C....C"]), robot, chargers) == [
        ChargerOption(charger_id=1, distance=1, free_slots=1),
    ]


def test_no_reachable_chargers_returns_an_empty_list():
    chargers = make_chargers([Position(0, 0)], 1)
    robot = Robot(id=1, position=Position(1, 0), battery=0)
    assert reachable_chargers(Grid(["C..."]), robot, chargers) == []


def test_nearest_charger_comes_first():
    chargers = make_chargers([Position(5, 0), Position(0, 0)], 1)
    robot = Robot(id=1, position=Position(1, 0), battery=100)
    options = reachable_chargers(Grid(["C....C"]), robot, chargers)
    assert options[0].charger_id == 2


def test_same_distance_puts_lower_charger_id_first():
    chargers = make_chargers([Position(0, 0), Position(4, 0)], 1)
    chargers.reverse()
    robot = Robot(id=1, position=Position(2, 0), battery=100)
    options = reachable_chargers(Grid(["C...C"]), robot, chargers)
    assert options[0].charger_id == 1
