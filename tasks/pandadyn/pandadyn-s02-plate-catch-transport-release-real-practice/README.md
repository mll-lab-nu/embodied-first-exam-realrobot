# Plate catch, transport and release (real robot)

| | |
|---|---|
| Task ID | `pandadyn-s02-plate-catch-transport-release-real-practice` |
| Version | real-practice: [`pandadyn-s02-plate-catch-transport-release-real`](../pandadyn-s02-plate-catch-transport-release-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM arm on a 160 mm riser, its linear 4310 gripper closed on a 3D-printed plate tool, or any 6-joint arm that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
One real I2RT YAM arm stands on a riser at a table and holds a flat square plate with no rim. A ball hangs in
a dropper above the plate; it drops when a light beam in front of the plate is first broken. A small open basin slides
to and fro on a rail beside the plate, started by the same beam. In this order:
1. Catch the falling ball on the plate and bring it to rest near the plate's centre.
2. Carry it on the plate through waypoint A, then waypoint B, without letting it roll off.
3. Bring it to rest near the plate's centre again.
4. Tip it from the plate into the basin while the basin is moving, so that it rests there, off the plate.

All of it must be done within **30 s of the robot's first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-s02-plate-catch-transport-release-i00-realtime-practice`](../pandadyn-s02-plate-catch-transport-release-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-s02-plate-catch-transport-release-real`](../pandadyn-s02-plate-catch-transport-release-real/README.md). The
AI's prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts
the practice service.
