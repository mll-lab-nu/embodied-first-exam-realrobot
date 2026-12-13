# Spring gate switchyard (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d07-spring-gate-switchyard-real-practice` |
| Version | real-practice: [`pandadyn-d07-spring-gate-switchyard-real`](../pandadyn-d07-spring-gate-switchyard-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms on the table facing each other: the left one works a spring gate with its linear gripper, the right one holds a 3D-printed paddle clamped in its gripper; or any two YAM arms that meet SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms face each other across a table. A small yard on the table is fenced by low rails on
three sides; inside it a spring gate swings on an upright hinge, and it springs back shut whenever it is let go. The
left arm has no tool: its gripper works the gate by the handle on the gate's free end. The right arm holds a flat
paddle, and a puck lies in front of it. Working together, in this order:
1. With the left gripper, take the gate by its handle and swing it open towards the right arm; keep holding the handle
   from then on.
2. Hit the puck with the right paddle so that it runs past the gate's hinge, deep into the yard towards the far rail.
3. While the puck runs round, swing the gate over the other way, towards the left arm, so that it stands open that way
   when the puck hits the side rail on the left arm's left.
4. Intercept the returning puck with the right paddle.
5. Send it across the goal line in front of the middle of the backstop, beyond the yard's open end.

All of it must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d07-spring-gate-switchyard-i00-realtime-practice`](../pandadyn-d07-spring-gate-switchyard-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-d07-spring-gate-switchyard-real`](../pandadyn-d07-spring-gate-switchyard-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
