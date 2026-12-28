# Sprint 2 Report – SafeDispatch

## Sprint Goal
The goal of Sprint 2 was to go from one robot to a small fleet, and to make sure that a robot never takes an order it cannot finish. I also wanted to measure the results and compare two ways of charging on the same data.

## Completed User Stories / Tasks
* Added a battery check. It counts the whole trip: to the pickup, to the customer, to the nearest charger and a small safety margin.
* Added a distance map that finds how far every cell is from the nearest charger. It uses BFS from all chargers at the same time.
* Added the `DispatchService` class. It gives only the safe robots for an order, with the nearest one first.
* Added the `GreedyChooser` class, which takes the first safe robot. Later an AI agent can replace it.
* Connected the battery check to the simulation, so an unsafe order now waits.
* Fixed a robot that could wait forever. Its battery was above 20% but too low for the order, so now it goes to charge first.
* Added charger slots. If the charger is full, the robot waits until the slot is free.
* Added repository classes that read the robots and the orders from CSV files.
* Changed the demo to three robots, two chargers and eight orders.
* Added results after each run: delivered orders, waiting orders and average delivery time.
* Added two charging strategies. `ThresholdStrategy` charges when the battery is under 20%. `OpportunisticStrategy` also charges when a charger is near.
* Added `compare.py`, which runs both strategies on a quiet day and a busy day.
* Added a README for the project.
* The project now has 109 tests, and all of them pass.

## Results
| Day | Strategy | Delivered | Average time | Lowest battery |
|---|---|---|---|---|
| Quiet (30 orders) | Threshold | 30 | 20.2 | 10 |
| Quiet (30 orders) | Opportunistic | 30 | 18.7 | 6 |
| Busy (40 orders) | Threshold | 40 | 34.3 | 6 |
| Busy (40 orders) | Opportunistic | 40 | 37.8 | 6 |

There is no single winner. On the quiet day it was better to charge early, because the robots had free time. On the busy day it was slower, because robots went to charge while orders were waiting. No robot ran out of battery in any run.

## Demo Summary
The demo starts with `python main.py`. It shows three robots that work at the same time and take their orders from a file. All eight orders are delivered in 60 steps with an average time of 20.5. The comparison starts with `python compare.py` and prints the results of both strategies.

## What Went Well
The battery check was easy to test, because it is only a small function with numbers. The layers from Sprint 1 also helped. I could read the orders from a file without changing the simulation. The tests saved me again: when I added a new function I deleted `is_finished` by mistake, and six tests failed right away. Another time I divided the wrong way in the average, and the test showed 0.125 instead of 8.

## What Could Be Improved
I compared only one quiet day and one busy day, so the result is not a general rule. I should run more days before I say which strategy is better. The robots can still stand in the same cell, and every step uses the same amount of battery. I also mixed up a class and an object many times, for example `Charger` and `charger`, so I want to practise that more.

## Next Sprint
* Add an AI agent that chooses a robot, but only from the safe options.
* Check every answer from the AI, and use the greedy choice if the answer is not valid.
* Save every AI decision with its reason.
* Compare the AI with the greedy choice on the same data.
