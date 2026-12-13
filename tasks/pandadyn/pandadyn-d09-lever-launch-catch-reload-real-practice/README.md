# Lever launch, catch and reload (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d09-lever-launch-catch-reload-real-practice` |
| Version | real-practice: [`pandadyn-d09-lever-launch-catch-reload-real`](../pandadyn-d09-lever-launch-catch-reload-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms facing each other (the left one on a 100 mm block), a 3D-printed mallet and cup fixed to their grippers, or any two arms that meet SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms face each other across a table. The left arm carries a mallet, the right arm an open
cup with a ball in it. Between them stands a launcher: a lever with a small basket at one end and a sprung strike pad on
a side arm. Beside it a box slides back and forth on a rail by itself. Working together, in this order:
1. Pour the ball from the cup into the launcher's basket, then move the cup well clear of the launcher.
2. Strike the pad (or the lever) with the mallet so that the ball flies up out of the basket.
3. Catch the ball in the cup.
4. Load it into the basket again and move the cup clear again.
5. Launch it again with the mallet.
6. Get the ball into the sliding box while the box is moving, and let it ride there.

The mallet must never touch the ball. All six must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d09-lever-launch-catch-reload-i00-realtime-practice`](../pandadyn-d09-lever-launch-catch-reload-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-d09-lever-launch-catch-reload-real`](../pandadyn-d09-lever-launch-catch-reload-real/README.md). The AI's
prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the
practice service.
