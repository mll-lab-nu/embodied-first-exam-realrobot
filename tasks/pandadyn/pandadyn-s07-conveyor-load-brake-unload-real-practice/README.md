# Conveyor load, brake and unload (real robot)

| | |
|---|---|
| Task ID | `pandadyn-s07-conveyor-load-brake-unload-real-practice` |
| Version | real-practice: [`pandadyn-s07-conveyor-load-brake-unload-real`](../pandadyn-s07-conveyor-load-brake-unload-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM with its stock linear two-finger gripper, or any 6-joint arm with a parallel two-finger gripper that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
One real I2RT YAM arm with its linear two-finger gripper (parallel, 94 mm stroke) stands at a table.
A small part lies on a belt conveyor, and a carriage stands on a straight rail beside it; both start moving by
themselves when the robot first breaks a light beam over the belt. In this order:
1. Grip the part with both fingers while it is still riding the running belt, and lift it.
2. Set the part on the running carriage's tray and let go of it while the carriage is still running.
3. Grip the carriage's upright handle with both fingers, so that the carriage stops, the part still on its tray.
4. Grip the part again and lift it off the carriage.
5. Set the part down in a small open box (the dock), near its centre, and leave it there at rest.

All five must be done within **30 s of the robot's first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-s07-conveyor-load-brake-unload-i00-realtime-practice`](../pandadyn-s07-conveyor-load-brake-unload-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-s07-conveyor-load-brake-unload-real`](../pandadyn-s07-conveyor-load-brake-unload-real/README.md). The AI's
prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the
practice service.
