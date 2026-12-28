from fleet.domain.position import Position
from fleet.domain.robot import Robot
from fleet.services.strategies import OpportunisticStrategy, ThresholdStrategy


def make_robot(battery: int) -> Robot:
    return Robot(id=1, position=Position(0, 0), battery=battery)


def test_threshold_charges_when_battery_is_low():
    assert ThresholdStrategy().should_charge(make_robot(19), 10) is True


def test_threshold_does_not_charge_at_the_limit():
    assert ThresholdStrategy().should_charge(make_robot(20), 10) is False


def test_threshold_ignores_a_near_charger():
    assert ThresholdStrategy().should_charge(make_robot(80), 1) is False


def test_opportunistic_charges_when_battery_is_low():
    assert OpportunisticStrategy().should_charge(make_robot(19), 10) is True


def test_opportunistic_charges_when_a_charger_is_near():
    assert OpportunisticStrategy().should_charge(make_robot(80), 3) is True


def test_opportunistic_does_not_charge_a_full_robot():
    assert OpportunisticStrategy().should_charge(make_robot(100), 1) is False


def test_opportunistic_does_not_charge_when_the_charger_is_far():
    assert OpportunisticStrategy().should_charge(make_robot(80), 4) is False
