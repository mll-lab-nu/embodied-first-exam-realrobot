# Reciprocal two-cup air relay (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d01-reciprocal-cup-relay-real-practice` |
| Version | real-practice: [`pandadyn-d01-reciprocal-cup-relay-real`](../pandadyn-d01-reciprocal-cup-relay-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms on 200 mm risers facing each other, each holding a 3D-printed open cup clamped in its linear gripper, or any two YAM arms that meet SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms face each other across a table, each holding an open square cup. A ball waits in a
release holder high above the table. Working together, in this order:
1. Press the start button with the right cup; the holder drops the ball. Catch it in the left cup.
2. Send the ball flying freely through the air from the left cup to the right cup, which must be moving as it catches
   the ball.
3. Carry the ball in the right cup to the second transfer point and send it back through the air from there.
4. Catch it again in the left cup and drop it into the sliding cart while the cart is moving, so that it rests there.

All of it must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d01-reciprocal-cup-relay-i00-realtime-practice`](../pandadyn-d01-reciprocal-cup-relay-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-d01-reciprocal-cup-relay-real`](../pandadyn-d01-reciprocal-cup-relay-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
