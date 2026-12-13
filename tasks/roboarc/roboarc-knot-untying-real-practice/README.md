# Knot untying (real robot)

| | |
|---|---|
| Task ID | `roboarc-knot-untying-real-practice` |
| Version | real-practice: [`roboarc-knot-untying-real`](../roboarc-knot-untying-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a parallel two-finger gripper, stand side by side at a table.
A soft rope lies flat on the table, crossing over itself once.
1. Untangle the rope so that, seen from straight above, it neither crosses nor overlaps itself anywhere.
2. Leave it lying flat and still on the table, and let go of it.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/roboarc/roboarc-knot-untying-01-i01-realtime-practice`](../roboarc-knot-untying-01-i01-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`roboarc-knot-untying-real`](../roboarc-knot-untying-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
