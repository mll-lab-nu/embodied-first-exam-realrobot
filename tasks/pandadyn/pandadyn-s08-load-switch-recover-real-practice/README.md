# Load, switch and recover (real robot)

| | |
|---|---|
| Task ID | `pandadyn-s08-load-switch-recover-real-practice` |
| Version | real-practice: [`pandadyn-s08-load-switch-recover-real`](../pandadyn-s08-load-switch-recover-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM with its stock linear gripper, or any YAM arm that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
One real I2RT YAM arm with an I2RT linear gripper (parallel, 94 mm stroke) stands at a table with two belts.
A short conveyor carries a small cube (the part) under the gripper; a wide, slow lane belt carries an open cart
towards a switch, a pivoting blade that sends the cart into one of two lanes. First press the start button with a
fingertip: it starts both belts. Then, in this order:
1. Grip the part with both fingers while it still rides the conveyor, and lift it about a hand's width.
2. Drop it into the moving cart and let go, without stopping the cart.
3. Before the cart reaches the switch, push the switch over with a finger so that it sends the cart into the lane
   nearer to you; it must stay there.
4. Let the switch turn the cart into that lane.
5. Grip the part again, lift it out of the cart and hold it up, clear of the cart, before the cart runs far down the
   lane.

All five must be done within **30 s of the robot's first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-s08-load-switch-recover-i00-realtime-practice`](../pandadyn-s08-load-switch-recover-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-s08-load-switch-recover-real`](../pandadyn-s08-load-switch-recover-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
