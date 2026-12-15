# The other simulated modes

`tasks/<suite>/` holds each real-robot task's versions: real, real-practice (Panda Dynamic Scenes only), and its
simulated twins sim and sim-practice ([twins/README.md](../twins/README.md)). The same simulated scenes on the I2RT YAM
arms also exist in Embodied First Exam's other modes. This folder holds those, 188 task folders, as copies of
[Embodied First Exam](https://github.com/mll-lab-nu/embodied-first-exam) (MIT License) at commit `b56a00b`:

| Mode | Folders | What it is |
|---|---|---|
| `standard` | 80 | the scene with the world frozen between calls, 3 resets, no privileged state (Embodied First Exam's standard mode) |
| `privileged` | 80 | the same instance with the simulator's privileged state |
| `realtime-sim` | 28 | the realtime twin with simulator practice, for RoboARC (13), RoboDojo (7) and RoboPaint (8); Panda Dynamic Scenes has it as its `-sim-practice` version |

The 160 standard and privileged folders are the 53 tasks' twin instances (106) and 27 more RoboARC instances of the
same families (54). They are not versions of a real-robot task, so they stay out of `tasks/` and its version checks.

**Names.** A folder keeps the name of its source folder in Embodied First Exam, and its `task.toml` `[task] name` is that
of Embodied First Exam. For the Panda Dynamic Scenes standard and privileged folders and the 80 RoboARC ones, Embodied
First Exam's main branch has core tasks with the same names on other robots (two Franka Pandas, ALOHA 2, a Franka with a
Robotiq gripper). The twins in `tasks/pandadyn/*-sim/` likewise share their `[task] name` with the core
`pandadyn-*-i00-realtime` tasks. Results are therefore keyed by `DIGEST`, never by name: a folder here and a core task
with the same name have different digests.

**What was copied.** Every file of a folder but `SOURCE` is the file of its source folder at that commit, byte for
byte, so its `DIGEST` is the one its results are attributed by. `SOURCE` records the repository, the commit, the source
folder's path and git tree id, the real-robot task of the same scene (`real_task`) and the mode. Paths named in a
folder's files (`docs/`, `scripts/`, `images/`, `embodied_first_exam/`, `tasks/<suite>/README.md`) are under
[efe/](../efe/README.md). Its images are pinned by digest in its Dockerfiles, as in the twins.

**[MODES.tsv](MODES.tsv)**: one row per folder: `suite`, `dir`, `mode`, `robot`, `digest`, `real_task` (the real-robot
task of the same scene), `core_path` (its folder in Embodied First Exam). `python3 scripts/check_copies.py
--write-modes` rewrites it.

**Checks.** `python3 scripts/check_copies.py` (in `scripts/check_repo.sh`): each folder's files hash to the tree id
its `SOURCE` records, `MODES.tsv` matches, and the `DIGEST` of every folder here and every twin is the digest of its
files as Embodied First Exam computes it. `--core-fetch` also checks the tree ids against GitHub.
