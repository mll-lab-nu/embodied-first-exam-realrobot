# Impact release, interception and passage relay (real robot)

| | |
|---|---|
| Task ID | `pandadyn-s04-impact-release-relay-real-practice` |
| Version | real-practice: [`pandadyn-s04-impact-release-relay-real`](../pandadyn-s04-impact-release-relay-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM arm on the table, its linear 4310 gripper closed on a 3D-printed paddle tool, or any 6-joint arm that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
One real I2RT YAM arm stands on a table and holds an upright paddle. On a raised deck beside it a small cue
ball waits at the top of a short launch ramp; it is let go when a light beam across the deck is first broken, and rolls
along the deck past the paddle. Next to the deck a ball rests in a sloping chute behind a gate; the gate's long tail
reaches across the deck. In this order:
1. Strike the rolling cue ball with the paddle.
2. Send it into the gate's tail so that the gate swings open and the ball rolls down the chute.
3. Once the ball has left the chute, hit it with the paddle through the passage between two walls.
4. Touch it again beyond the passage and stop it in the target circle.

All of it must be done within **30 s of the robot's first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-s04-impact-release-relay-i00-realtime-practice`](../pandadyn-s04-impact-release-relay-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-s04-impact-release-relay-real`](../pandadyn-s04-impact-release-relay-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
