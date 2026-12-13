# Fiber bundling (real robot)

| | |
|---|---|
| Task ID | `roboarc-fiber-bundling-real-practice` |
| Version | real-practice: [`roboarc-fiber-bundling-real`](../roboarc-fiber-bundling-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a parallel two-finger gripper, stand side by side at a table.
A thick black cable comes out of a fixed box, hangs in a loop and lies in a cradle. Two fine red fibers stick out of
its front end, which points at a fixed copper ring standing on a post.
1. Feed both fibers, tip first, and then the front end of the cable through the ring.
2. Touch only the thick black cable with the grippers, never a fiber.
3. Leave the cable's rear end anchored in its box.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/roboarc/roboarc-fiber-bundling-01-i01-realtime-practice`](../roboarc-fiber-bundling-01-i01-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`roboarc-fiber-bundling-real`](../roboarc-fiber-bundling-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
