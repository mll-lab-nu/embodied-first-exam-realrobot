# Toss, recatch and delivery (real robot)

| | |
|---|---|
| Task ID | `pandadyn-s09-toss-recatch-delivery-real-practice` |
| Version | real-practice: [`pandadyn-s09-toss-recatch-delivery-real`](../pandadyn-s09-toss-recatch-delivery-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM arm on a 190 mm riser, with a 3D-printed toss cup clamped to its gripper on a 400 mm side bar (SOP §2) |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
One real I2RT YAM arm stands on a riser at a table. A shallow cup, open on one side, is clamped to its
gripper on a long side bar, and a small ball lies in the cup. A box slides back and forth on a rail by itself. In this
order:
1. Hold the ball steadily in the cup.
2. Bring the cup to the launch point, the ball still in it.
3. Toss the ball straight up out of the cup with a real throw, the cup about level, so that it flies free.
4. Move the cup sideways and catch the ball again as it comes down.
5. Drop the ball into the sliding box, so that it lies there, clear of the cup, while the box moves.

All five must be done within **30 s of the robot's first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-s09-toss-recatch-delivery-i00-realtime-practice`](../pandadyn-s09-toss-recatch-delivery-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-s09-toss-recatch-delivery-real`](../pandadyn-s09-toss-recatch-delivery-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
