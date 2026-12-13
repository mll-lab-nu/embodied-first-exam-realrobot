# Buzz wire (real robot)

| | |
|---|---|
| Task ID | `roboarc-buzz-wire-real-practice` |
| Version | real-practice: [`roboarc-buzz-wire-real`](../roboarc-buzz-wire-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, parallel two-finger grippers with insulated finger pads) side by side at a table, or any two-arm robot that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a parallel two-finger gripper, stand side by side at a table.
A bent metal wire stands on a wooden deck. A wand with a metal ring lies on the deck, its ring around the wire's start
end. This is the classic buzz-wire game:
1. Pick up the wand.
2. Guide the ring along the whole wire, from the start end to the finish end, without the ring or its stem ever
   touching the wire.
3. Lay the wand down on the deck at the finish end, its ring around the finish block, and let go of it.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/roboarc/roboarc-buzz-wire-3d-01-i01-realtime-practice`](../roboarc-buzz-wire-3d-01-i01-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`roboarc-buzz-wire-real`](../roboarc-buzz-wire-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
