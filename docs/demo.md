# Try the room picker

From the checkout root, use Python 3.10+ with no packages or network.

```sh
python tools/freeze.py build/candidate
python build/candidate/rooms.pyz
```

The freezer refuses to overwrite an existing candidate. Use a new directory for the next revision. Review [the user guide](../example/START-HERE.md). To try a blind round, give a fresh isolated tester only a copy of the three generated files, the rule to use the CLI only and this goal.

> Pick a room for four people. Explore changing your mind and recovering from an interruption. Tell me what you tried and where the instructions fell short.

For regression, separately give the original finder another clean copy and their own issue record. A directory alone cannot isolate an agent with access to the repo. Use a separate sandbox and conversation without shared memory. The Python archive contains executable code. Do not allow source inspection during the exercise. No real booking provider exists. Live smoke is inapplicable here.

## Developer demonstration

Run `python tools/demo.py` to reproduce [the recorded CLI output](demo-output.txt). It builds twice, verifies both inventories, drives the packaged CLI, checks cancellation, interruption, recovery, invalid input and clean-session isolation, then removes the fixture in a disposable copy and confirms failure. The directory adapter reads only the embedded room list. It cannot make a reservation.

The recorded run retained Cedar after canceling Maple, kept Maple as a draft during disconnection and accepted it after reconnection. The other copy opened with no choice. These scripted checks do not establish independent user acceptance.

## See two seeded mistakes

Run `python tools/lesson.py`. The script deliberately changes a disposable copy of the instructions and the app. It drives both packages through the same CLI and prints their separate inventory hashes. See [observed output](lesson-output.txt).

| Teaching example | Seeded copy | Unchanged sample |
| --- | --- | --- |
| First command in the guide | `browse` returned the help hint | `list` returned both rooms |
| Confirm Cedar, draft Maple, cancel | No selection remained | Cedar remained selected |

The first issue belongs to the guide. The second belongs to the app. These mistakes were planted for teaching. No tester discovered them. Keep this page, the scripts and their outputs away from any blind run.

## One-minute walkthrough

| Time | Show |
| --- | --- |
| 0–10s | The ten-minute recovery and the missing seated step |
| 10–20s | Freeze the CLI, point out the inventory hash and separate profiles |
| 20–35s | List rooms, confirm Cedar, draft Maple, cancel and inspect status |
| 35–45s | Draft Maple again, disconnect, confirm, reconnect and retry |
| 45–55s | Compare the blind brief with the original finder’s private repro |
| 55–60s | Show the coverage boundary and invite a local run |
