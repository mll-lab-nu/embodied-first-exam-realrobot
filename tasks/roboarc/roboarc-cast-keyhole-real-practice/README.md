# Cast keyhole (real robot)

| | |
|---|---|
| Task ID | `roboarc-cast-keyhole-real-practice` |
| Version | real-practice: [`roboarc-cast-keyhole-real`](../roboarc-cast-keyhole-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 (one arm is not enough) |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a parallel two-finger gripper, stand side by side at a table.
Two flat keyhole-shaped plates, one gold and one silver, lie on the table interlocked: each passes through the other's
slot. There are two goals, and both must hold at the end:
1. **Silver in the green square**: take the silver plate out of the gold one and lay it entirely inside the green
   square taped on the table.
2. **Gold left of the blue line**: the whole gold plate must lie to the left of the blue line taped on the table,
   on the side away from the square. At the start the gold plate lies across the blue line by about 16 mm, so you
   must move it to the left as well.
3. Let go of both plates.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/roboarc/roboarc-cast-keyhole-01-yam-i01-realtime-practice`](../roboarc-cast-keyhole-01-yam-i01-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`roboarc-cast-keyhole-real`](../roboarc-cast-keyhole-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
