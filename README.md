# SafeDispatch

> **Status: in progress.** Sprint 1 and Sprint 2 are done. Sprint 3 is next.

SafeDispatch is a Python simulation of delivery robots on a city map. The robots pick up orders, deliver them and charge their own batteries.

The main idea is safety. Before a robot gets an order, the code checks the whole trip: to the pickup, to the customer and then to the nearest charger. If the battery is not enough, the robot does not get the order.

## Demo
Three robots, eight orders and two chargers. `R` is a robot, `#` is a building or water, `C` is a charger and `.` is a street.

```
Tick 60
...............
.##.###.##.###.
.##.###.##.###.
......R.......R
.###.##.###.##.
.###.##.###.##.
...........C...
####.....######
Robot 1: charging, battery 77
Robot 2: idle, battery 100
Robot 3: idle, battery 64
> Robot 3 delivered order 7

Delivered: 8
Waiting: 0
Average delivery time: 20.5
```

All eight orders are delivered in 60 steps, and no robot runs out of battery. Robot 1 and Robot 2 are both standing on the first charger here, so the map shows one `R` instead of the `C`.

## Results
I compared two charging strategies on the same data:

* **Threshold:** the robot charges when its battery is under 20%.
* **Opportunistic:** the robot also charges when it is free and a charger is near.

| Day | Threshold | Opportunistic |
|---|---|---|
| Quiet day (30 orders) | 20.2 | **18.7** |
| Busy day (40 orders) | **34.3** | 37.8 |

The numbers are the average delivery time in steps, so lower is better. Charging early helped on the quiet day, but it was slower on the busy day. All orders were delivered and no robot ran out of battery. This is one day of each type, so it is not a general rule.

## How to Run
You need Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/Scripts/activate    # Windows with Git Bash
# source .venv/bin/activate      # Mac or Linux
pip install -e ".[dev]"
```

Run the demo:

```bash
python main.py
```

Compare the two strategies:

```bash
python compare.py
```

Run the tests:

```bash
pytest
```

You can change the map, the robots and the orders in the `data` folder.

## How It Works
In every step the simulation does this:

1. Charge the robots that are at a charger.
2. Ask the strategy which free robots should go to charge.
3. Find the safe robots for each order and give it to the nearest one.
4. Send free robots to charge if an order is waiting and their battery is too low for it.
5. Move every robot one cell.
6. Check who has arrived.

I use BFS to find the paths. Every step on the map costs the same, so BFS always finds the shortest path.

## Project Structure
| Folder | What it does |
|---|---|
| `domain` | The basic things: position, grid, robot, order, charger |
| `algorithms` | Paths, distances and the battery check |
| `services` | The decisions: which robot, when to charge, the simulation and the results |
| `repositories` | Reads the map, robots and orders from files |
| `interfaces` | Shows the simulation in the console |

## Progress

### Sprint 1: Done
One robot takes orders, delivers them and charges its battery on a map.

Read the full report: [Sprint 1 Report](docs/sprint-1-report.md)

### Sprint 2: Done
A fleet of robots that only takes safe orders, with two charging strategies and measured results.

Read the full report: [Sprint 2 Report](docs/sprint-2-report.md)

### Sprint 3: Next
An AI agent chooses the robot, but only from the safe options. I will compare it with the simple nearest robot choice.

### Sprint 4: Later
Final results, automatic tests on GitHub and clean up.

## Known Limits
* The map is simple and does not show real streets.
* Two robots can be in the same cell.
* Every step uses the same amount of battery.
