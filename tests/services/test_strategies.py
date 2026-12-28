from fleet.domain.position import Position
from fleet.domain.robot import Robot
from fleet.services.strategies import ThresholdStrategy


def make_robot(battery: int) -> Robot:
    return Robot(id=1, position=Position(0, 0), battery=battery)


def test_threshold_charges_when_battery_is_low():
    assert ThresholdStrategy().should_charge(make_robot(19), 10) is True


def test_threshold_does_not_charge_at_the_limit():
    assert ThresholdStrategy().should_charge(make_robot(20), 10) is False


def test_threshold_ignores_a_near_charger():
    assert ThresholdStrategy().should_charge(make_robot(80), 1) is False
