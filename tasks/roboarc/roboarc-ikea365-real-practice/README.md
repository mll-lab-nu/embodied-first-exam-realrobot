# IKEA 365+ serving stand (real robot)

| | |
|---|---|
| Task ID | `roboarc-ikea365-real-practice` |
| Version | real-practice: [`roboarc-ikea365-real`](../roboarc-ikea365-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 (one arm is not enough) |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a parallel two-finger gripper, stand side by side at a table.
On the table lie the parts of an IKEA 365+ serving stand (two wooden members that cross, joined by one screw), a bowl
and a cross-head screwdriver. Rebuild the stand, in this order:
1. Take the screw out of member A by turning it, and set it down on the table by itself, away from both members.
2. Lay member B across member A, down in its notch.
3. Put the screw back and turn it in through member B into member A until its head seats.
4. Lift the stand about a hand's width off the table, turn it upside down in the air and set it down.
5. Put the bowl on the stand.
6. Let go of everything and move both arms clear of the parts.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/roboarc/roboarc-ikea-ikea365-i00-realtime-practice`](../roboarc-ikea-ikea365-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`roboarc-ikea365-real`](../roboarc-ikea365-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
