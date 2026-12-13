# Horseshoe ring (real robot)

| | |
|---|---|
| Task ID | `roboarc-horseshoe-ring-real-practice` |
| Version | real-practice: [`roboarc-horseshoe-ring-real`](../roboarc-horseshoe-ring-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 (one arm is not enough in practice) |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a parallel two-finger gripper, stand side by side at a table.
A puzzle lies on the table: two flat horseshoes joined by two chain links, and a copper ring caught around one of the
horseshoes.
1. Take the ring off the puzzle and lay all of it inside the green square taped on the table.
2. Leave the horseshoes and the chain links left of the blue line taped on the table, every chain link still hooked in
   its horseshoes.
3. Let go of everything.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/roboarc/roboarc-horseshoe-ring-01-i01-realtime-practice`](../roboarc-horseshoe-ring-01-i01-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`roboarc-horseshoe-ring-real`](../roboarc-horseshoe-ring-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
