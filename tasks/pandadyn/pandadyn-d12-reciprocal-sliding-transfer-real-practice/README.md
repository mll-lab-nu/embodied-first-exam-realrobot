# Reciprocal sliding transfer (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d12-reciprocal-sliding-transfer-real-practice` |
| Version | real-practice: [`pandadyn-d12-reciprocal-sliding-transfer-real`](../pandadyn-d12-reciprocal-sliding-transfer-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms facing each other, each carrying a 3D-printed scoop fixed to its gripper's housing, or any two 6-joint arms that meet SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms face each other across a table, each holding a flat scoop open towards the other; a
cube lies on the left scoop. Without tilting the scoops, in this order:
1. Let the cube slide along the left scoop towards its open edge.
2. Slide it onto the right scoop, which must be moving along with the left one when the cube arrives, then stop the
   right scoop with the cube resting on it.
3. Carry the cube on the right scoop to a new place.
4. Slide it back the same way onto the left scoop, which must be moving along with the right one when the cube
   arrives, then stop the left scoop with the cube resting on it.
5. Set the cube down on the output platform and leave it there at rest, clear of both scoops.

All five must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d12-reciprocal-sliding-transfer-i00-realtime-practice`](../pandadyn-d12-reciprocal-sliding-transfer-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-d12-reciprocal-sliding-transfer-real`](../pandadyn-d12-reciprocal-sliding-transfer-real/README.md). The AI's
prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the
practice service.
