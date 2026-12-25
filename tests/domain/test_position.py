from dataclasses import FrozenInstanceError

import pytest

from fleet.domain.position import Position


def test_positions_with_same_coordinates_are_equal():
    assert Position(2, 3) == Position(2, 3)


def test_position_can_be_used_in_a_set():
    assert len({Position(1, 1), Position(1, 1)}) == 1


def test_position_cannot_be_changed():
    position = Position(0, 0)
    with pytest.raises(FrozenInstanceError):
        position.x = 5
