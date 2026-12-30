# Sprint 4 Report – SafeDispatch

## Sprint Goal
The goal of Sprint 4 was to clean up the project and make it public. I also wanted to fix the small problems that I found after Sprint 3.

## Completed User Stories / Tasks
* Checked the full Git history for the API key, and then made the repository public.
* Measured the test coverage with `pytest-cov`. It is 99% for the whole project.
* Added `FileDecisionRepository`, which saves every AI decision in a JSON file with the reply and the reason.
* Added `extract_json`. It takes only the JSON part when the AI writes other text or code marks around it.
* Added a `Chooser` protocol. The simulation now accepts any class that has a `choose` function, and `services` does not import `agent` any more.
* Moved a comment that was in the wrong place, and fixed the `.gitignore` file.
* The project now has 155 tests, and all of them pass.

## Results
| Folder | Coverage |
|---|---|
| `algorithms` | 100% |
| `domain` | 100% |
| `repositories` | 100% |
| `interfaces` | 100% |
| `services` | 97% to 100% for each file |
| `agent` | 77% to 100% for each file |

My goal was 80% for `algorithms` and `services`. The file with 77% is `llm_client.py`. It opens the real connection to Gemini, and I do not test that part because the tests must not use the key.

I also ran the AI comparison two more times. The delivery times were the same as in Sprint 3: 20.2 on the quiet day and 34.3 on the busy day, for both Greedy and the AI. There were no invalid replies.

## Demo Summary
`python compare_ai.py` now also writes two files in the `data` folder, one for the quiet day and one for the busy day. In these files I can read why the AI chose a robot. The replies I read said that the AI took the robot with the shortest distance. This helps to explain why the AI and Greedy have the same result.

## What Went Well
The first plan for `extract_json` was to use `find` and `rfind`. I wanted to try two pointers instead, one from the left and one from the right, and it worked. The layers helped again: I could add the new repository and the protocol without changing the behaviour of the simulation, and all the old tests still passed.

## What Could Be Improved
In Sprint 3 the AI gave one invalid reply, but I had not saved it. I ran the comparison again and it did not come back, so I do not know if code marks were the reason. `extract_json` is only a precaution. If it happens again, the reply is now in the file.

A coverage of 99% does not mean that there are no bugs. It only means that the tests run the lines. In Sprint 3 I had two `__init__` functions in one class and all tests passed.

## Next Steps
* Save the orders and the results in a SQL database.
* Add a small web page that shows the map, the robots and the AI decisions.
* Give the AI more information, for example how many orders are waiting, and measure again.
