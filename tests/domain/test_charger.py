from fleet.domain.charger import Charger
from fleet.domain.position import Position


def test_new_charger_has_all_slots_free():
    charger = Charger(id=1, position=Position(8, 2), slots=2)
    assert charger.free_slots == 2


def test_occupy_uses_one_slot():
    charger = Charger(id=1, position=Position(8, 2), slots=2)
    charger.occupy()
    assert charger.free_slots == 1


def test_release_frees_one_slot():
    charger = Charger(id=1, position=Position(8, 2), slots=2)
    charger.occupy()
    charger.release()
    assert charger.free_slots == 2
