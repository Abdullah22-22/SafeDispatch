# Sprint 1 Report – SafeDispatch

## Sprint Goal
The goal of Sprint 1 was to build the base of the project: one robot on a city map that takes orders, delivers them and charges its own battery. Everything should run from one command and be covered by tests.

## Completed User Stories / Tasks
* Set up the project with `pyproject.toml`, a virtual environment, pytest and Ruff, and pushed it to GitHub.
* Added the `Position` and `Grid` classes. The grid knows which cells are streets, buildings or chargers.
* Added the `Robot`, `Order` and `Charger` classes. Robots and orders have a clear status, for example `idle`, `to_pickup` and `delivered`.
* Added a BFS algorithm that finds the shortest path around the buildings. It returns `None` if there is no path.
* Moved all numbers, like battery size and charging speed, into `config.py`.
* Added a simple map inspired by the centre of Helsinki, and a repository class that reads it from a text file.
* Added the `Simulation` class. In every step it charges robots, gives out orders, moves the robots and checks who has arrived.
* Added charging. An idle robot with less than 20% battery goes to the nearest charger and leaves when it is full.
* Added events, for example "Robot 1 picked up order 1", so it is easy to follow what happens.
* Added a console view that draws the map and shows the robot moving.
* Added `main.py`, which starts the full demo.
* Wrote 42 tests, and all of them pass.

## Demo Summary
The demo starts with `python main.py`. It shows one robot with 50% battery and three orders. The robot delivers the first two orders, and then its battery is down to 19%. It goes to the charger by itself, charges to 100% and delivers the last order. The whole run takes 62 steps. On the map you can see that the robot goes around the buildings and never through them.

## What Went Well
Writing the tests before the code helped a lot. One time I wrote `self.Position` instead of `self.position`. Python gave no error, but the robot did not move, and the test found it right away. Working in small parts also made it easier to understand each piece before going to the next one. Keeping the layers separate was a good choice too, because I could test the simulation without printing anything on the screen.

## What Could Be Improved
The robot does not check its battery before it takes an order, so on a long trip it could run out on the way. This is the most important thing to fix in the next sprint. The `Charger` class has slots, but the simulation does not use them yet. The robot and the orders are still written in `main.py` and should come from CSV files. I also lost some time because I put files in the wrong folder or misspelled a name, so I should check the path and the names before I run the tests.

## Next Sprint
* Add a battery check, so a robot only gets an order it can finish safely.
* Add more robots and chargers.
* Choose the best robot for each order.
* Read robots and orders from CSV files.
* Compare two charging strategies.

---

### Time Spent

| Name | Assigned Tasks | Time Spent (hrs) |
|---|---|---|
| Abdullah22-22 | Project setup, domain classes, BFS, simulation, charging, console view, tests | [Time] |
