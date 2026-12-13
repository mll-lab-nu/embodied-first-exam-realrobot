# Moving bank relay (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d06-moving-bank-relay-real-practice` |
| Version | real-practice: [`pandadyn-d06-moving-bank-relay-real`](../pandadyn-d06-moving-bank-relay-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms on the table facing each other, each holding a 3D-printed paddle clamped in its linear gripper, or any two YAM arms that meet SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms face each other across a table, each holding a flat paddle. Between them stands a wall
of posts with two gaps, a side rail and a backstop; on the left arm's side a motor slides a yellow bank board back and
forth. A puck lies in front of the right paddle. Working together, in this order:
1. Strike the puck with the right paddle briskly back towards the left arm, so that it goes through the gap in front
   of it, bounces off the moving bank board and then hits the left paddle.
2. Strike it back again with the right paddle (after the left paddle has returned it) so that it comes through the
   other gap, next to the side rail, and hits the left paddle, now held at a clearly different place and angle.
3. Send it with the left paddle back out through that gap and across the goal line in front of the middle of the
   backstop.

All of it must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d06-moving-bank-relay-i00-realtime-practice`](../pandadyn-d06-moving-bank-relay-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`pandadyn-d06-moving-bank-relay-real`](../pandadyn-d06-moving-bank-relay-real/README.md).
The AI's prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5
starts the practice service.
