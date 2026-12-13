# Cooperative puck course (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d03-cooperative-puck-course-real-practice` |
| Version | real-practice: [`pandadyn-d03-cooperative-puck-course-real`](../pandadyn-d03-cooperative-puck-course-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms on the table facing each other, each holding a 3D-printed paddle clamped in its linear gripper, or any two YAM arms that meet SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms face each other across a table, each holding a flat paddle. Between them a row of four
posts stands across the table, with a side rail beyond its far end and a backstop near the right arm. A puck lies in
front of the left paddle. Hit the puck with the paddles in turn, left, right, left, right:
1. Left: through the end gap of the row away from the side rail, towards the right arm.
2. Right: back through the end gap next to the side rail, towards the left arm.
3. Left: through the middle gap, towards the right arm.
4. Right: across the goal line in front of the middle of the backstop.

All four must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d03-cooperative-puck-course-i00-realtime-practice`](../pandadyn-d03-cooperative-puck-course-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-d03-cooperative-puck-course-real`](../pandadyn-d03-cooperative-puck-course-real/README.md). The AI's prompt
is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
