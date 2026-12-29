# Sprint 3 Report – SafeDispatch

## Sprint Goal
The goal of Sprint 3 was to let an AI choose the robot, but only from the safe options. A wrong answer from the AI must never stop the run. I also wanted to compare the AI with the simple greedy choice on the same data.

## Completed User Stories / Tasks
* Added a validator. It checks that the reply is JSON, that the chosen robot is in the safe list and that there is a reason.
* Added `build_prompt`, which writes the question for the AI with all the safe robots.
* Added the `AIChooser` class. It asks the AI and checks the reply. If the reply is wrong or the AI fails, it takes the nearest safe robot.
* Added a `chooser` input to the simulation, so I can change between Greedy and the AI with one line. Greedy is the default.
* Added the `LLMClient` class, which sends the question to Gemini. The API key is in a `.env` file that is not on GitHub.
* Added a timeout for each question, and a short wait before it because the free plan has a limit.
* The AI is not asked when there is only one safe robot.
* Added a decision log. It saves the options, the choice, the reply, the status and the time of every AI decision.
* Added `compare_ai.py`, which runs Greedy and the AI on a quiet day and a busy day.
* Added GitHub Actions, so the tests run after every push.
* The project now has 147 tests, and all of them pass.

## Results
I ran the comparison four times: two times with the first prompt, and two times after I added the goal to the prompt. Both runs of each prompt gave the same delivery times. All runs used the Threshold strategy.

| Day | Chooser | Delivered | Average time | Lowest battery |
|---|---|---|---|---|
| Quiet (30 orders) | Greedy | 30 | 20.2 | 10 |
| Quiet (30 orders) | AI, first prompt | 30 | 21.8 | 10 |
| Quiet (30 orders) | AI, prompt with the goal | 30 | 20.2 | 10 |
| Busy (40 orders) | Greedy | 40 | 34.3 | 6 |
| Busy (40 orders) | AI, first prompt | 40 | 34.3 | 6 |
| Busy (40 orders) | AI, prompt with the goal | 40 | 34.3 | 6 |

The AI made 11 decisions on the quiet day and 3 on the busy day. For the other orders there was only one safe robot. The average decision time was between 2.5 and 7.1 seconds. In all four runs there was one invalid reply and no failed question. I used the free plan, so the cost was 0.

The first prompt did not tell the AI what the goal was, and the AI was slower than Greedy on the quiet day. I added one line about the lowest average delivery time, and then the AI got the same result as Greedy. It was not better. For this simple choice I would use Greedy, because it is instant and free.

## Demo Summary
The comparison starts with `python compare_ai.py`. It prints the results of Greedy and the AI for both days, and then the number of AI decisions, invalid replies, failed questions and the average decision time. In the last run the AI gave one invalid reply. The simulation took the nearest safe robot, and all 30 orders were delivered.

## What Went Well
The AI only gives a suggestion, and my code decides if it is allowed. Because of this I could test almost everything with a fake AI, without internet and without a key. Measuring also helped. I changed only one line in the prompt, so I could see what made the difference.

The tests found my mistakes quickly. I used `json.load` for a text, but it is for files, and four tests failed until I changed it to `json.loads`. One mistake was not found by the tests: I had two `__init__` functions in the `Simulation` class. Python used the last one, so all tests passed. I saw it because the commit had no deleted lines.

## What Could Be Improved
The AI sees only the distance and the battery, so it has little reason to choose anything other than the nearest robot. It does not know how many orders are waiting or which chargers are busy. I also tested only one quiet day and one busy day, so the result is not a general rule. The decision log is only in memory, so I cannot read the invalid reply after the run. I also want to practise writing functions without help, and the difference between a value and a function call.

## Next Sprint
* Clean up the project and check the README.
* Check the test coverage of `algorithms` and `services`.
* Check that there are no keys or private things, and then make the repository public.
