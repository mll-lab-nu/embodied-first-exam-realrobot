# Interlocked claws (real robot)

| | |
|---|---|
| Task ID | `roboarc-interlocked-claws-real-practice` |
| Version | real-practice: [`roboarc-interlocked-claws-real`](../roboarc-interlocked-claws-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a parallel two-finger gripper, stand side by side at a table.
Two claw-shaped pieces, one brown and one blue, lie on the table hooked into each other. There are two goals, and both
must hold at the end:
1. **Brown claw in the green square**: take the brown claw off the blue one and lay all of it inside the green square
   taped on the table.
2. **Blue claw stays left of the red line**: the blue claw stays behind; no part of it may reach the red line taped
   between the claws and the square.
3. Let go of both claws.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/roboarc/roboarc-interlocked-claws-01-i01-realtime-practice`](../roboarc-interlocked-claws-01-i01-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`roboarc-interlocked-claws-real`](../roboarc-interlocked-claws-real/README.md). The AI's
prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the
practice service.
