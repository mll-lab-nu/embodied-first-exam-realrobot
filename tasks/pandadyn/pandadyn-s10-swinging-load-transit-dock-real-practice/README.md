# Swinging load transit and dock (real robot)

| | |
|---|---|
| Task ID | `pandadyn-s10-swinging-load-transit-dock-real-practice` |
| Version | real-practice: [`pandadyn-s10-swinging-load-transit-dock-real`](../pandadyn-s10-swinging-load-transit-dock-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM arm on a 280 mm riser, with its stock linear two-finger gripper (SOP §2); other arms do not qualify unless they have the same kinematics |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
One real I2RT YAM arm with its linear two-finger gripper (parallel, 94 mm stroke) stands on a riser at a table.
A carrier rests on two small ledges just under the gripper's open fingers: a short bar with a pendulum (a rod ending in
a ball) hanging from a hinge under the bar's centre. At the start the pendulum hangs still. In this order:
1. Lower the hand onto the bar, grip the bar at its centre with both fingers, lift it off the ledges and let the
   pendulum settle.
2. Carry the carrier, still gripped, past a block obstacle so that the bar's centre passes through waypoint A. Neither
   the carrier nor the pendulum may touch the obstacle.
3. Stop the bar's centre at waypoint B.
4. Cancel the swing that the stop causes: let the pendulum settle again.
5. Lower the carrier slowly until the ball rests on the floor of a small open box (the dock), near its centre, with
   the pendulum settled and the bar still gripped.

All five must be done within **30 s of the robot's first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-s10-swinging-load-transit-dock-i00-realtime-practice`](../pandadyn-s10-swinging-load-transit-dock-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-s10-swinging-load-transit-dock-real`](../pandadyn-s10-swinging-load-transit-dock-real/README.md). The AI's
prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the
practice service.
