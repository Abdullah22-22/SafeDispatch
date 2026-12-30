# SafeDispatch

![Tests](https://github.com/Abdullah22-22/SafeDispatch/actions/workflows/tests.yml/badge.svg)

> **Status:** the first version is ready. Sprint 1 to Sprint 4 are done.

SafeDispatch is a Python simulation of delivery robots on a city map. The robots pick up orders, deliver them and charge their own batteries.

The main idea is safety. Before a robot gets an order, the code checks the whole trip: to the pickup, to the customer and then to the nearest charger. If the battery is not enough, the robot does not get the order.

An AI can also choose the robot, but only from the safe ones. The code checks every answer from the AI. If the answer is wrong, the nearest safe robot takes the order.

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
The numbers are the average delivery time in steps, so lower is better. All orders were delivered and no robot ran out of battery. I tested one day of each type, so the results are not a general rule.

### When to charge
I compared two charging strategies on the same data:

* **Threshold:** the robot charges when its battery is under 20%.
* **Opportunistic:** the robot also charges when it is free and a charger is near.

| Day | Threshold | Opportunistic |
|---|---|---|
| Quiet day (30 orders) | 20.2 | **18.7** |
| Busy day (40 orders) | **34.3** | 37.8 |

Charging early helped on the quiet day, but it was slower on the busy day.

### Who chooses the robot
I compared two ways to choose the robot, both with the Threshold strategy:

* **Greedy:** always takes the nearest safe robot.
* **AI:** Gemini chooses one of the safe robots.

| Day | Greedy | AI, first prompt | AI, prompt with the goal |
|---|---|---|---|
| Quiet day (30 orders) | 20.2 | 21.8 | 20.2 |
| Busy day (40 orders) | 34.3 | 34.3 | 34.3 |

At first I did not tell the AI what the goal was, and it was slower on the quiet day. After I added one line about the goal, it was as good as Greedy, but not better. Greedy is also instant and free, and the AI needs a few seconds for each decision. For this simple choice I would use Greedy.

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

Compare the two charging strategies:

```bash
python compare.py
```

Run the tests:

```bash
pytest
```

Run the tests with coverage:

```bash
pytest --cov=fleet
```

Compare Greedy with the AI. This needs a Gemini API key in a file with the name `.env`:

```
GEMINI_API_KEY=your-key
```

```bash
python compare_ai.py
```

This also saves every AI decision in the `data` folder, so you can read why the AI chose a robot.

You can change the map, the robots and the orders in the `data` folder.

## How It Works
In every step the simulation does this:

1. Charge the robots that are at a charger.
2. Ask the strategy which free robots should go to charge.
3. Find the safe robots for each order and choose one of them, with Greedy or with the AI.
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
| `agent` | Asks the AI, checks the reply and saves every decision |
| `repositories` | Reads the map, robots and orders from files |
| `interfaces` | Shows the simulation in the console |

## Progress

### Sprint 1: Done
One robot takes orders, delivers them and charges its battery on a map.

Read the full report: [Sprint 1 Report](docs/sprint-1-report.md)

### Sprint 2: Done
A fleet of robots that only takes safe orders, with two charging strategies and measured results.

Read the full report: [Sprint 2 Report](docs/sprint-2-report.md)

### Sprint 3: Done
An AI chooses the robot from the safe options, with a check for every reply and a comparison with Greedy.

Read the full report: [Sprint 3 Report](docs/sprint-3-report.md)

### Sprint 4: Done
Clean up, test coverage of 99%, and a file with every AI decision. The tests run on GitHub after every push.

Read the full report: [Sprint 4 Report](docs/sprint-4-report.md)

### Next Steps
A SQL database for the orders and the results, and a small web page that shows the map.

## Known Limits
* The map is simple and does not show real streets.
* Two robots can be in the same cell.
* Every step uses the same amount of battery.
* The AI sees only the distance and the battery of each robot.
