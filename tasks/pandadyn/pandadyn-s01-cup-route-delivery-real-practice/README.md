# Cup catch, route pour, rebound recatch and cart delivery (real robot)

| | |
|---|---|
| Task ID | `pandadyn-s01-cup-route-delivery-real-practice` |
| Version | real-practice: [`pandadyn-s01-cup-route-delivery-real`](../pandadyn-s01-cup-route-delivery-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM arm on a 300 mm pedestal, its linear 4310 gripper closed on a 3D-printed cup tool, or any 6-joint arm that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
One real I2RT YAM arm stands on a pedestal at the edge of a table and holds a square cup. A ball hangs in a
dropper high above the cup; it drops when a light beam beside the cup is first broken. Two level channels run along the
table beside the arm, each ending above a tilted rebound plate, and a small open cart slides to and fro on a rail in
front of the arm, started by the same beam. In this order:
1. Catch the falling ball in the cup.
2. Pour it into the channel farther from the arm, without it touching the nearer channel.
3. Let it roll along the channel by itself, drop off its end and bounce off the rebound plate below.
4. Catch it again in the cup while it is in the air.
5. Put it into the cart while the cart is moving, so that it rests there, clear of the cup.

All of it must be done within **30 s of the robot's first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-s01-cup-route-delivery-i00-realtime-practice`](../pandadyn-s01-cup-route-delivery-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`pandadyn-s01-cup-route-delivery-real`](../pandadyn-s01-cup-route-delivery-real/README.md).
The AI's prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5
starts the practice service.
