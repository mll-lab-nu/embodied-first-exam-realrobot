# Moving grasp handover (real robot)

| | |
|---|---|
| Task ID | `pandadyn-d10-moving-grasp-handover-real-practice` |
| Version | real-practice: [`pandadyn-d10-moving-grasp-handover-real`](../pandadyn-d10-moving-grasp-handover-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, linear parallel grippers) facing each other across a table, or any two 6-joint arms with parallel grippers that meet SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms face each other across a table. An orange bar lies on a stopped conveyor belt, and a
blue box (the slot) stands on a linear stage that can slide it back and forth. In this order:
1. Press the start button with a gripper's fingertips: the belt and the slot start moving.
2. Grasp the bar with the left gripper while it rides the running belt, and lift it a few centimetres.
3. Carry it, still moving, through the presentation point.
4. Hand it to the right gripper while it keeps moving: both grippers hold it together for a moment, then the left
   gripper opens wide and lets go.
5. Lay the bar into the sliding slot and let go while the slot is moving, so that it lies in the slot as the slot moves.

All of it must be done within **30 s of the robots' first motion**.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/pandadyn/pandadyn-d10-moving-grasp-handover-i00-realtime-practice`](../pandadyn-d10-moving-grasp-handover-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of
[`pandadyn-d10-moving-grasp-handover-real`](../pandadyn-d10-moving-grasp-handover-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
