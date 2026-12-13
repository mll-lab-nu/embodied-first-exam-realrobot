# Swap blocks (real robot)

| | |
|---|---|
| Task ID | `robodojo-swap-blocks-real-practice` |
| Version | real-practice: [`robodojo-swap-blocks-real`](../robodojo-swap-blocks-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, linear_4310 parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a linear_4310 parallel two-finger gripper, stand side by side at a table.

Two identical red blocks stand on two of three mats; the third mat is empty. Swap the two blocks, using the empty mat
as a parking spot, and press the button after each move:
1. Pick up one block and put it on the empty mat. Press the button.
2. Pick up the other block and put it on the mat the first block came from. Press the button.
3. Pick up the first block from the parking mat and put it on the mat the second block came from. Press the button.
4. Return both arms to their start pose.

Either block may go first.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/robodojo/robodojo-yam-swap-blocks-i00-realtime-practice`](../robodojo-yam-swap-blocks-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`robodojo-swap-blocks-real`](../robodojo-swap-blocks-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
