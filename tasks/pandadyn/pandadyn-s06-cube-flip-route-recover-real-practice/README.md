# Cube flip, chute run, downstream intercept and pocket delivery (real robot)

| | |
|---|---|
| Task ID | `pandadyn-s06-cube-flip-route-recover-real-practice` |
| Version | real-practice: [`pandadyn-s06-cube-flip-route-recover-real`](../pandadyn-s06-cube-flip-route-recover-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM arm on the table, its linear 4310 gripper closed on a 3D-printed pusher tool, or any 6-joint arm that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
One real I2RT YAM arm stands on a table beside a short route and holds a small pusher blade. An orange cube
stands on a raised launch surface; past the surface's edge a chute runs down to a pocket on the table. In this order:
1. With a short push of the blade, tip the cube over so that its −x face (the one turned away from the chute, marked
   with a black dot) ends up on top: the blade leaves the cube before it has tipped 45°, and the cube finishes the tip
   on its own.
2. Push the cube onto the chute with that face still on top.
3. Let it slide down by itself, then meet it with the blade near the chute's lower end, from the downhill side, while
   it is still sliding.
4. Bring it to rest in the pocket with the same face on top.

All of it must be done within **30 s of the robot's first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-s06-cube-flip-route-recover-i00-realtime-practice`](../pandadyn-s06-cube-flip-route-recover-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-s06-cube-flip-route-recover-real`](../pandadyn-s06-cube-flip-route-recover-real/README.md). The AI's prompt
is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
