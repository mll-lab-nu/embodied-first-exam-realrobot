# Cylinder rescue, guide route and oriented delivery (real robot)

| | |
|---|---|
| Task ID | `pandadyn-s11-cylinder-rescue-route-deliver-real-practice` |
| Version | real-practice: [`pandadyn-s11-cylinder-rescue-route-deliver-real`](../pandadyn-s11-cylinder-rescue-route-deliver-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM arm on a 150 mm riser, with a 3D-printed receiver tray clamped on its gripper (SOP §2); other arms do not qualify |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
One real I2RT YAM arm stands on a riser at a table; a receiver tray, open on one side, is clamped to its
gripper. A cylinder lies on a short sloping lane, held by a gate. In this order:
1. Press the start pad with the tray's underside: the gate drops and the cylinder rolls off the lane's end. Catch it
   in the tray.
2. Bring it to rest in the tray, lying left to right.
3. Put it into the guide channel near its entry and let it roll out past the channel's far end by itself.
4. Catch it again in the tray and bring it to rest there, lying left to right.
5. Lay it, still left to right, into the sliding pocket while the pocket moves, and leave it at rest there.

All five must be done within **30 s of the robot's first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-s11-cylinder-rescue-route-deliver-i00-realtime-practice`](../pandadyn-s11-cylinder-rescue-route-deliver-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-s11-cylinder-rescue-route-deliver-real`](../pandadyn-s11-cylinder-rescue-route-deliver-real/README.md). The
AI's prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts
the practice service.
