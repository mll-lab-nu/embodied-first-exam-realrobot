# Stack blocks (real robot)

| | |
|---|---|
| Task ID | `robodojo-stack-blocks-real-practice` |
| Version | real-practice: [`robodojo-stack-blocks-real`](../robodojo-stack-blocks-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, linear_4310 parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a linear_4310 parallel two-finger gripper, stand side by side at a table.

1. Stack the three cubes on top of each other into one tower, anywhere on the table. Any cube may be at the bottom,
   in the middle or on top.
2. Return both arms to their start pose.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/robodojo/robodojo-yam-stack-blocks-i00-realtime-practice`](../robodojo-yam-stack-blocks-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`robodojo-stack-blocks-real`](../robodojo-stack-blocks-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
