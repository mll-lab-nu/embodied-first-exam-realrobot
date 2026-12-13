# Hedgehog in cage (real robot)

| | |
|---|---|
| Task ID | `roboarc-hedgehog-in-cage-real-practice` |
| Version | real-practice: [`roboarc-hedgehog-in-cage-real`](../roboarc-hedgehog-in-cage-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a parallel two-finger gripper, stand side by side at a table.
A spiky ball, the hedgehog, lies inside a cage with three wide windows; the cage is fixed to the table.
1. Take the hedgehog out of the cage and lay all of it, every spike included, inside the green square taped on the
   table.
2. Let go of it.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/roboarc/roboarc-hedgehog-in-cage-01-i01-realtime-practice`](../roboarc-hedgehog-in-cage-01-i01-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`roboarc-hedgehog-in-cage-real`](../roboarc-hedgehog-in-cage-real/README.md). The AI's
prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the
practice service.
