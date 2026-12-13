# Lock picking (real robot)

| | |
|---|---|
| Task ID | `roboarc-lock-picking-real-practice` |
| Version | real-practice: [`roboarc-lock-picking-real`](../roboarc-lock-picking-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a parallel two-finger gripper, stand side by side at a table.
A key with two tabs lies on its rest, in line with a lock of three upright plates: two rotor plates that turn and a
fixed END plate.
1. Pick up the key and push it through both rotor plates and the END plate, passing its tabs only through the plates'
   keyways, until its long tab is clear past the END plate.
2. Let go of the key.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/roboarc/roboarc-lock-picking-01-i01-realtime-practice`](../roboarc-lock-picking-01-i01-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`roboarc-lock-picking-real`](../roboarc-lock-picking-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
