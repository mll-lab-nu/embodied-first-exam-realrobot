# One-stroke ensō (real robot)

| | |
|---|---|
| Task ID | `robopaint-enso-taido-real-practice` |
| Version | real-practice: [`robopaint-enso-taido-real`](../robopaint-enso-taido-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM whose linear 4310 gripper clamps a printed brush adapter, or any 6-joint arm with a parallel gripper that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
A real I2RT YAM arm holds a Chinese writing brush (linear 4310 gripper, closed on a printed brush adapter) above a writing board.
Copy the target picture `/app/task/target.png` onto the main sheet with the brush and ink: a Zen brush circle (ensō),
**in one single stroke**.

1. The brush starts inked; dip it in the ink dish again if you want more.
2. Put the brush down on the main sheet and write the whole ring as one continuous contact, pressing deeper where the
   ring is wider, then lift. Lifting and putting the brush down again makes a second stroke.
3. Call `/finish`.

The practice sheet is yours to try the brush on, with as many dips as you like. Ink is permanent: nothing on the main
sheet can be removed. After a reset the main and practice sheets are new and the brush is inked again.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/robopaint/robopaint-enso-taido-yam-i01-realtime-practice`](../robopaint-enso-taido-yam-i01-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`robopaint-enso-taido-real`](../robopaint-enso-taido-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
