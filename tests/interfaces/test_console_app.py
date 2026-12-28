from fleet.domain.grid import Grid
from fleet.domain.order import Order
from fleet.domain.position import Position
from fleet.domain.robot import Robot
from fleet.interfaces.console.console_app import draw_map, run_console
from fleet.services.simulation import Simulation


def test_draw_map_shows_the_robot():
    grid = Grid(["..C", ".#."])
    robot = Robot(id=1, position=Position(0, 0), battery=100)
    assert draw_map(grid, [robot]) == "R.C\n.#."


def test_draw_map_without_robots_shows_only_the_map():
    grid = Grid(["..C", ".#."])
    assert draw_map(grid, []) == "..C\n.#."


def test_run_console_prints_the_delivery(capsys):
    grid = Grid(["....C"])
    robot = Robot(id=1, position=Position(0, 0), battery=100)
    order = Order(id=1, pickup=Position(2, 0), dropoff=Position(4, 0), created_tick=0)
    simulation = Simulation(grid, robots=[robot], orders=[order])
    run_console(simulation, delay=0)
    assert "Robot 1 delivered order 1" in capsys.readouterr().out


def test_run_console_prints_the_results(capsys):
    grid = Grid(["....C"])
    robot = Robot(id=1, position=Position(0, 0), battery=100)
    order = Order(id=1, pickup=Position(2, 0), dropoff=Position(4, 0), created_tick=0)
    run_console(Simulation(grid, robots=[robot], orders=[order]), delay=0)
    output = capsys.readouterr().out
    assert "Delivered: 1" in output
    assert "Waiting: 0" in output
    assert "Average delivery time: 4.0" in output
