# Shared tray transport and discharge (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d04-shared-tray-transport-discharge-real-practice` |
| Version | real-practice: [`pandadyn-d04-shared-tray-transport-discharge-real`](../pandadyn-d04-shared-tray-transport-discharge-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms facing each other on the table top, each holding a 3D-printed support fork in its closed linear gripper (SOP §2); other arms do not qualify |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms face each other across a table, each holding a support fork; the two forks
hold one tray between them, with a ball in it. Working together, in this order:
1. Hold the tray steadily, both forks supporting it.
2. Carry it through waypoint A, then waypoint B, both forks supporting it.
3. After B, bring the ball to rest near the tray's centre and hold it there.
4. Move the tray to the exit point beside a basin, both forks still supporting it.
5. Tip the ball out of the tray so that it comes to rest in the basin.

All five must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d04-shared-tray-transport-discharge-i00-realtime-practice`](../pandadyn-d04-shared-tray-transport-discharge-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-d04-shared-tray-transport-discharge-real`](../pandadyn-d04-shared-tray-transport-discharge-real/README.md).
The AI's prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5
starts the practice service.
