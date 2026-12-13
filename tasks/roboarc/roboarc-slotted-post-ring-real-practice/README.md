# Slotted post ring (real robot)

| | |
|---|---|
| Task ID | `roboarc-slotted-post-ring-real-practice` |
| Version | real-practice: [`roboarc-slotted-post-ring-real`](../roboarc-slotted-post-ring-real/README.md) with simulator practice before the live episode |
| Robot | Two I2RT YAM arms (6 joints each, parallel two-finger grippers) side by side at a table, or any two-arm robot that meets SOP §2 |
| Mode | real-practice |
| Time limit | 1 h |
| Reference solution | None |

## Task
Two real I2RT YAM arms, each with a parallel two-finger gripper, stand side by side at a table.
A wooden post with a slot stands on a base board fixed to the table. A dark brown ring lies around the foot of the
post, and a cord runs through the slot and under the ring; each end of the cord carries a wooden bead and is tied to a
dark brown disc.
1. Take the ring off the post and lay it entirely inside the green square taped on the table, right of the post.
2. Leave the cord, the beads and the discs left of the blue line taped between the post and the square.
3. Let go of the ring.

## Practice
Before the live episode, the AI may practise as often as it likes on a perturbed simulated copy of the task, the twin
[`tasks/roboarc/roboarc-slotted-post-ring-01-i01-realtime-practice`](../roboarc-slotted-post-ring-01-i01-realtime-practice/README.md).
The copy never says whether a try succeeded and is never graded. It closes for good at the AI's first request to the
robot; a reset does not reopen it. Practice time counts against the same time limit and is recorded separately.

## Others
Everything else (the scene, the robot, the objects, the success criteria, the judging, the resources, the files and
their licences) is that of [`roboarc-slotted-post-ring-real`](../roboarc-slotted-post-ring-real/README.md). The AI's
prompt is [instruction.md](instruction.md); the operator's procedure is [SOP.md](SOP.md), whose section 5 starts the
practice service.
