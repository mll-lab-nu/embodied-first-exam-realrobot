# Brush calligraphy: 風 in running script (real robot)

| | |
|---|---|
| Task ID | `robopaint-xingshu-feng-real-practice` |
| Version | real-practice: [`robopaint-xingshu-feng-real`](../robopaint-xingshu-feng-real/README.md) with simulator practice before the live episode |
| Robot | One I2RT YAM whose linear 4310 gripper clamps a printed brush adapter, or any 6-joint arm with a parallel gripper that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
A real I2RT YAM arm holds a Chinese writing brush (linear 4310 gripper, closed on a printed brush adapter) above a writing board.
Copy the target picture `/app/task/target.png` onto the main sheet with the brush and ink: the character 風 in running
script (行书), after the Shenlong copy of Wang Xizhi's Preface to the Orchid Pavilion Poems (神龍本《蘭亭序》, attributed to
馮承素, Tang dynasty), **in at most 6 strokes**.

1. The brush starts inked; dip it in the ink dish again whenever it needs more, as often as you like.
2. Write each stroke as one continuous contact with the paper, pressing deeper where the stroke is wider, then lift.
3. When the character is done, call `/finish`.

The practice sheet is yours to try the brush on. Ink is permanent: nothing on the main sheet can be removed. After a
reset the main and practice sheets are new and the brush is inked again.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/robopaint/robopaint-xingshu-feng-yam-i01-realtime-practice`](../robopaint-xingshu-feng-yam-i01-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`robopaint-xingshu-feng-real`](../robopaint-xingshu-feng-real/README.md). The AI's prompt is
[instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the practice
service.
