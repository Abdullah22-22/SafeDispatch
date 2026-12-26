from fleet.algorithms.battery_check import battery_needed, can_complete, can_reach


def test_battery_needed_counts_the_whole_trip():
    needed = battery_needed(
        to_pickup=4,
        to_dropoff=6,
        to_charger=5,
        safety_margin=5,
        battery_per_step=1,
    )
    assert needed == 20


def test_battery_needed_uses_battery_per_step():
    needed = battery_needed(
        to_pickup=4,
        to_dropoff=6,
        to_charger=5,
        safety_margin=5,
        battery_per_step=2,
    )
    assert needed == 40


def test_can_complete_with_enough_battery():
    assert can_complete(battery=30, needed=20) is True


def test_can_complete_with_exactly_enough_battery():
    assert can_complete(battery=20, needed=20) is True


def test_cannot_complete_without_enough_battery():
    assert can_complete(battery=19, needed=20) is False


def test_can_reach_with_enough_battery():
    assert can_reach(battery=10, steps=5, battery_per_step=1) is True


def test_can_reach_with_exactly_enough_battery():
    assert can_reach(battery=10, steps=5, battery_per_step=2) is True


def test_cannot_reach_without_enough_battery():
    assert can_reach(battery=9, steps=5, battery_per_step=2) is False
