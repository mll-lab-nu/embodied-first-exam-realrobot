# Moving ramp relay (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d05-moving-ramp-relay-real-practice` |
| Version | real-practice: [`pandadyn-d05-moving-ramp-relay-real`](../pandadyn-d05-moving-ramp-relay-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms facing each other (the right one on an 80 mm riser), the left holding a 3D-printed open cup and the right a 3D-printed channel on a side adapter, each clamped in its linear gripper, or any two YAM arms that meet SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms face each other across a table: the left one holds an open square cup with a ball in
it, the right one a straight open channel. Working together, in this order:
1. Pass the ball from the cup into the inlet half of the channel.
2. Let it run out of the channel's outlet end while the outlet is moving briskly, and catch it again in the cup after
   it has flown free.
3. Do this a second time with the channel held at a clearly different angle from the first time.
4. Put the ball into the raised basin.

All of it must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d05-moving-ramp-relay-i00-realtime-practice`](../pandadyn-d05-moving-ramp-relay-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`pandadyn-d05-moving-ramp-relay-real`](../pandadyn-d05-moving-ramp-relay-real/README.md).
The AI's prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5
starts the practice service.
