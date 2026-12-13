# Clear the blocker, recover and bank into the goal (real robot)

| | |
|---|---|
| Task ID | `pandadyn-s03-clear-gate-hockey-real-practice` |
| Version | real-practice: [`pandadyn-s03-clear-gate-hockey-real`](../pandadyn-s03-clear-gate-hockey-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM arm on a riser beside an air table, its linear 4310 gripper closed on a 3D-printed paddle tool, or any 6-joint arm that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
One real I2RT YAM arm stands at the edge of an air table (a puck floats on it, nearly without friction) and
holds an upright paddle. A puck waits in a cradle at the far end of the table; it is knocked towards the arm when a light
beam across the table is first broken. A blue blocker bar, free to slide sideways on a rail, stands in front of the
goal. In this order:
1. Touch the incoming puck with the paddle.
2. Strike it into the blocker bar hard enough to push the bar aside.
3. Let the puck slide back towards you by itself.
4. Strike it again so that it banks off the green rail, without touching the grey one, and crosses the goal line in
   front of the middle of the backstop while the bar is still pushed aside.

All of it must be done within **30 s of the robot's first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-s03-clear-gate-hockey-i00-realtime-practice`](../pandadyn-s03-clear-gate-hockey-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`pandadyn-s03-clear-gate-hockey-real`](../pandadyn-s03-clear-gate-hockey-real/README.md).
The AI's prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5
starts the practice service.
