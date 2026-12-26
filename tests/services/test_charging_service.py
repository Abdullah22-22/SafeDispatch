from fleet.domain.charger import Charger
from fleet.domain.position import Position
from fleet.services.charging_service import make_chargers


def test_make_chargers_gives_each_position_a_charger():
    chargers = make_chargers([Position(0, 0), Position(4, 0)], 2)
    assert chargers == [
        Charger(id=1, position=Position(0, 0), slots=2),
        Charger(id=2, position=Position(4, 0), slots=2),
    ]


def test_make_chargers_without_positions_returns_an_empty_list():
    assert make_chargers([], 2) == []
