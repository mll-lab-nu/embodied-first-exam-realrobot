# Moving bridge puck relay (real robot)

| | |
|---|---|
| Task ID | `pandadyn-s12-moving-bridge-puck-relay-real-practice` |
| Version | real-practice: [`pandadyn-s12-moving-bridge-puck-relay-real`](../pandadyn-s12-moving-bridge-puck-relay-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM arm with a 3D-printed paddle clamped to its gripper, or any YAM that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
One real I2RT YAM arm stands at a table, with a paddle fixed to its gripper. When the robot starts, a kicker
sends a puck sliding along a short lane towards the paddle; beside the lane a bridge keeps turning, and a gate across a
second lane, the exit lane, keeps opening and closing. In this order:
1. Strike the incoming puck with the paddle while it still slides fast, back towards the turning bridge.
2. Let the puck slide onto the bridge and from the bridge onto the exit lane.
3. Touch the puck with the paddle on the exit lane.
4. Let the paddle come away from the puck, then strike it again.
5. Send the puck through the gate's doorway while the gate is wide open, without touching the gate, and on across the
   goal line in front of the backstop, not touching the paddle and with the gate still open.

All five must be done within **30 s of the robot's first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-s12-moving-bridge-puck-relay-i00-realtime-practice`](../pandadyn-s12-moving-bridge-puck-relay-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-s12-moving-bridge-puck-relay-real`](../pandadyn-s12-moving-bridge-puck-relay-real/README.md). The AI's prompt
is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
