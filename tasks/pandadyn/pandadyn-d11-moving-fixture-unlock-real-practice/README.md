# Moving fixture unlock (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d11-moving-fixture-unlock-real-practice` |
| Version | real-practice: [`pandadyn-d11-moving-fixture-unlock-real`](../pandadyn-d11-moving-fixture-unlock-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms facing each other, the left one with its bare gripper and the right one, on a 150 mm riser, carrying a 3D-printed square peg fixed to its gripper's housing, or any two 6-joint arms that meet SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms face each other across a table. A small fixture with a ball locked inside stands on
a post; the right arm carries a square peg. Working together, in this order:
1. Grip the fixture by its handle with the left gripper and lift it off its stand.
2. While the fixture is still moving, push the peg into the fixture's socket.
3. Press the latch button inside the socket down with the peg until the gate opens.
4. Pull the peg back out, the left hand still holding the fixture.
5. Let the ball run out of the outlet into the top of the chute, down the chute and into the basin at its foot.

All five must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d11-moving-fixture-unlock-i00-realtime-practice`](../pandadyn-d11-moving-fixture-unlock-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-d11-moving-fixture-unlock-real`](../pandadyn-d11-moving-fixture-unlock-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
