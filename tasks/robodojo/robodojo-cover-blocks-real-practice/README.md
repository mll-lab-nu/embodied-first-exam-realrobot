# Cover blocks (real robot)

| | |
|---|---|
| Task ID | `robodojo-cover-blocks-real-practice` |
| Version | real-practice: [`robodojo-cover-blocks-real`](../robodojo-cover-blocks-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, linear_4310 parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a linear_4310 parallel two-finger gripper, stand side by side at a table.

1. Cover the three blocks with the three cups, one at a time: left block first, then middle, then right.
2. Remember which colour is under which cup. Once covered, the colours are hidden.
3. Uncover the blocks one at a time, in the order red, green, blue.
4. Return both arms to their start pose.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/robodojo/robodojo-yam-cover-blocks-i00-realtime-practice`](../robodojo-yam-cover-blocks-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`robodojo-cover-blocks-real`](../robodojo-cover-blocks-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
