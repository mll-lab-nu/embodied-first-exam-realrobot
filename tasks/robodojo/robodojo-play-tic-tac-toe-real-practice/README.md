# Play tic-tac-toe (real robot)

| | |
|---|---|
| Task ID | `robodojo-play-tic-tac-toe-real-practice` |
| Version | real-practice: [`robodojo-play-tic-tac-toe-real`](../robodojo-play-tic-tac-toe-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, linear_4310 parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a linear_4310 parallel two-finger gripper, stand side by side at a table.

Play tic-tac-toe as the first player against a person, and fill the board together: you place your five rings, the
person places their four crosses, until all nine cells hold a piece. Winning is not required.

1. Place one ring flat in an empty cell.
2. Bring both arms back to their start pose and hold them still.
3. The person then places one cross by hand on an empty cell of their choice and steps back.
4. Wait until the cross lies on the board and the person's hand has left the table. Then place your next ring.

Repeat until the board is full: your fifth ring goes on the last empty cell.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/robodojo/robodojo-yam-play-tic-tac-toe-i00-realtime-practice`](../robodojo-yam-play-tic-tac-toe-i00-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`robodojo-play-tic-tac-toe-real`](../robodojo-play-tic-tac-toe-real/README.md). The AI's
prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the
practice service.
