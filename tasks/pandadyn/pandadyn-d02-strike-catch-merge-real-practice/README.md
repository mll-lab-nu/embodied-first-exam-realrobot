# Strike, catch and merge (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d02-strike-catch-merge-real-practice` |
| Version | real-practice: [`pandadyn-d02-strike-catch-merge-real`](../pandadyn-d02-strike-catch-merge-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms on the table, the left holding a 3D-printed paddle and the right a 3D-printed open cup, each clamped in its linear gripper, or any two YAM arms that meet SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms work on a table with two sloping ball lanes: the left arm holds a flat paddle, the
right arm an open square cup. A ball waits at the top of each lane behind a closed gate. Working together, in this
order:
1. Press the start button with the right cup: the first gate opens 0.25 s later and the second about 3.8 s later.
2. Touch each ball with the paddle once it has flown off the end of its lane.
3. Catch the first ball in the cup and carry it well away from where it was caught; then catch the second ball in the
   same cup while still holding the first.
4. Put both balls into the basin.

All of it must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d02-strike-catch-merge-i00-realtime-practice`](../pandadyn-d02-strike-catch-merge-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`pandadyn-d02-strike-catch-merge-real`](../pandadyn-d02-strike-catch-merge-real/README.md).
The AI's prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5
starts the practice service.
