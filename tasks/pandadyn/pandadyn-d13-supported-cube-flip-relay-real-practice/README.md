# Supported cube flip relay (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d13-supported-cube-flip-relay-real-practice` |
| Version | real-practice: [`pandadyn-d13-supported-cube-flip-relay-real`](../pandadyn-d13-supported-cube-flip-relay-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms facing each other, the left one carrying a 3D-printed tray and the right one a 3D-printed pusher, each fixed to its gripper's housing, or any two 6-joint arms that meet SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms face each other across a table. The left arm holds a shallow tray with a cube on it;
the right arm holds a small pusher plate. Working together, in this order:
1. Bring the tray, with the cube on it, to the presentation point.
2. While the tray keeps moving, tip the cube over with a short push of the pusher, so that its red face (the face
   towards the right arm at the start) ends up on top.
3. Move the cube on the tray to a new place.
4. While the tray keeps moving, tip it once more the same way, so that its blue face (its bottom face at the start)
   ends up on top.
5. Bring the tray to the output point and hold it there, the cube resting on it, blue face up.

All five must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d13-supported-cube-flip-relay-i00-realtime-practice`](../pandadyn-d13-supported-cube-flip-relay-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-d13-supported-cube-flip-relay-real`](../pandadyn-d13-supported-cube-flip-relay-real/README.md). The AI's
prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the
practice service.
