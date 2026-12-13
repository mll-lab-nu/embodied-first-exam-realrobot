# Sliding receive, align and deliver (real robot)

| | |
|---|---|
| Task ID | `pandadyn-s05-sliding-receive-align-deliver-real-practice` |
| Version | real-practice: [`pandadyn-s05-sliding-receive-align-deliver-real`](../pandadyn-s05-sliding-receive-align-deliver-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM arm clamped on the table, its linear 4310 gripper closed on a 3D-printed tray tool, or any 6-joint arm that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
One real I2RT YAM arm stands on a table and holds a shallow square tray, open on one side. A small cube waits at
the top of a slightly sloping, slippery lane; when a light beam under the tray is first broken, a latch lets the cube
go and it slides down the lane and off its end. Beside the lane a flat platform slides slowly to and fro on a rail,
started by the same beam. In this order:
1. Receive the cube on the tray as it slides off the lane.
2. With the tray kept level, move the tray so that the cube slides across it by itself to the staging mark, and comes to
   rest there.
3. Carry the cube on the tray through waypoint A, then waypoint B.
4. Bring the tray to the match point beside the moving platform and move along with the platform.
5. Put the cube onto the platform, so that it rests there, clear of the tray.

All of it must be done within **30 s of the robot's first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-s05-sliding-receive-align-deliver-i00-realtime-practice`](../pandadyn-s05-sliding-receive-align-deliver-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-s05-sliding-receive-align-deliver-real`](../pandadyn-s05-sliding-receive-align-deliver-real/README.md). The
AI's prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts
the practice service.
