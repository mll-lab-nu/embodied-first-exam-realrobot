# Pendulum energy relay (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d08-pendulum-energy-relay-real-practice` |
| Version | real-practice: [`pandadyn-d08-pendulum-energy-relay-real`](../pandadyn-d08-pendulum-energy-relay-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms facing each other, each with a 3D-printed paddle fixed to its gripper, or any two 6-joint arms with parallel grippers that meet SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms face each other across a table, each with a flat paddle fixed to its hand; between
them a pendulum hangs still from a stand. Working together, in this order:
1. Push the pendulum with the left paddle so that it swings out towards the right arm.
2. Catch it with the right paddle while it still swings fast, and brake it almost to a stop.
3. Push it back with the right paddle so that it swings out towards the left arm.
4. Touch it again with the left paddle.
5. Let it hang still, straight down, the right paddle no longer touching it.

All five must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d08-pendulum-energy-relay-i00-realtime-practice`](../pandadyn-d08-pendulum-energy-relay-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-d08-pendulum-energy-relay-real`](../pandadyn-d08-pendulum-energy-relay-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
