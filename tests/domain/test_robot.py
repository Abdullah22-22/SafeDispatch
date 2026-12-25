from fleet.domain.position import Position
from fleet.domain.robot import Robot, RobotStatus


def test_new_robot_is_idle():
    robot = Robot(id=1, position=Position(0, 0), battery=100)
    assert robot.status == RobotStatus.IDLE


def test_move_changes_position_and_uses_battery():
    robot = Robot(id=1, position=Position(0, 0), battery=100)
    robot.move_to(Position(1, 0), battery_cost=1)
    assert robot.position == Position(1, 0)
    assert robot.battery == 99


def test_charge_adds_battery():
    robot = Robot(id=1, position=Position(0, 0), battery=50)
    robot.charge(amount=10, max_battery=100)
    assert robot.battery == 60


def test_charge_stops_at_max_battery():
    robot = Robot(id=1, position=Position(0, 0), battery=95)
    robot.charge(amount=10, max_battery=100)
    assert robot.battery == 100
