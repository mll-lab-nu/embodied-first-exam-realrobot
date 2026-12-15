# The simulated twins

Every real-robot task here has its versions as sibling folders of its suite folder `tasks/<suite>/`, named in its
`task.toml` `[metadata.versions]`:

| Version | Folder | What it is |
|---|---|---|
| real | `<task>-real` | the task on real hardware |
| real-practice | `<task>-real-practice` | the same, with simulator practice before the live episode (Panda Dynamic Scenes only) |
| sim | `<twin>-sim` | its simulated twin: the same scene in simulation, run in real time (live on a clock that does not stop) |
| sim-practice | `<twin>-sim-practice` | the twin, with simulator practice before the live episode (Panda Dynamic Scenes only) |

real = the hardware task, sim = its simulated twin (run in real time), a `-practice` suffix = with simulator practice
before the live episode. Practice versions exist in `tasks/pandadyn/` only ([README](../README.md#versions)). In a
practice version, the agent may practise before the live episode as often as it likes on a perturbed simulated copy of
the task. The copy never says whether a try succeeded and is never graded. It closes for good when the live episode
starts (the agent's first request to the live robot; on a twin, its first live `submit`); a live reset does not reopen
it. Practice time counts against the same time limit and is recorded separately.

The 78 twin folders of the 53 tasks (25 sim and 25 sim-practice twins of Panda Dynamic Scenes, 28 sim twins of the other
suites) are copies of task folders of [Embodied First Exam](https://github.com/mll-lab-nu/embodied-first-exam) (MIT
License), from one commit,
[`b56a00b`](https://github.com/mll-lab-nu/embodied-first-exam/tree/b56a00bc2f1ee2920f771bd729d7999590049119/tasks)
(the head of Embodied First Exam's pull request ref `refs/pull/584/head`, commit `dec5f1f`, has the same tree). This
folder holds their alias table; this page says what was copied and how to update it. The same scenes in Embodied First
Exam's other modes (standard, privileged, and realtime-sim outside Panda Dynamic Scenes) are in
[sim_modes/](../sim_modes/README.md), and the files of Embodied First Exam that the twins name are in
[efe/](../efe/README.md).

## What was copied

- **Byte for byte.** Every file of a twin folder but `SOURCE` is the file of its source folder at that commit: the
  same names, contents and executable bits. Its `task.toml` `[task] name`, its `DIGEST` (the digest results are
  attributed by) and its images are therefore those of Embodied First Exam, and a twin's results there are its results
  here.
- **Names.** Only the folder is renamed: Embodied First Exam's `<twin>-realtime` (its realtime mode) is `<twin>-sim`
  here, and `<twin>-realtime-sim` (the realtime mode with simulator practice) is `<twin>-sim-practice`. Its files keep
  the names of Embodied First Exam (`realtime` and `realtime_sim` in `[metadata.sim_twins]`, `-realtime` and
  `-realtime-sim` in its `[task] name`). Embodied First Exam's main branch also has 19 core tasks
  `pandadyn-*-i00-realtime` on two Franka Pandas with the same names as Panda Dynamic Scenes twins' sources: results are
  keyed by `DIGEST`, never by name.
- **`SOURCE`** in each twin folder: the repository, the commit, the source folder's path (its name in Embodied First
  Exam: `-realtime` for a sim twin, `-realtime-sim` for a sim-practice twin), that folder's git tree id, the real task
  and the version. Paths named in a twin's files (`docs/`, `scripts/`, `images/`, `embodied_first_exam/`,
  `tasks/<suite>/README.md`) are paths of Embodied First Exam at that commit, copied to `efe/<path>` in this
  repository ([efe/README.md](../efe/README.md)).
- **[ALIASES.tsv](ALIASES.tsv)**: one row per version of every task (156 rows): `suite`, `real_task`, `version`
  (`real`, `real-practice`, `sim`, `sim-practice`), `dir` (the folder in `tasks/<suite>/`) and `core_path`
  (for a twin, its source folder in Embodied First Exam: results recorded under that name are this folder's). It is
  derived from the tasks' `[metadata.versions]` and the twins' `SOURCE`; `scripts/check_tasks.py --write-aliases`
  rewrites it.

## Self-contained

A twin folder needs nothing else from either repository. The sources of the images it pins, and the documents and
scripts its files name, are in [efe/](../efe/README.md). Its images are pulled from `ghcr.io/mll-lab-nu/efe` (public)
or Docker Hub, each pinned by digest, except the simulator base image of the `sim` service, which Embodied First Exam
pins by its version tag. Those tags, and their digests on 2026-12-13:

| `FROM` in `environment/sim/Dockerfile` | Digest | Twins |
|---|---|---|
| `ghcr.io/mll-lab-nu/efe:pandadyn-0.3.1` | `sha256:713452bae7d19df52f6bf22ea40e7f1278d1ee4846c17f02c8c128c0b80f5d22` | 50 Panda Dynamic Scenes |
| `ghcr.io/mll-lab-nu/efe:roboarc-yam-0.1.0` | `sha256:75aca02d27d8e3e975f7f0ed1ed520993cb036044f2babaa3d63a9b3da679553` | 7 RoboARC |
| `ghcr.io/mll-lab-nu/efe:roboarc-yam-0.1.2` | `sha256:4c69ebc4c3e8e0992e8095638b34ece9cf06441da4442e00b727fb1c85e6c8d2` | 3 RoboARC |
| `ghcr.io/mll-lab-nu/efe:roboarc-yam-0.1.4` | `sha256:884be1e9a79226849def32955ee6c40dd0611fc6a4ff102675a86e8ff61ef8a1` | 1 RoboARC |
| `ghcr.io/mll-lab-nu/efe:roboarc-yam-claws-0.1.0` | `sha256:9c009a2ca15b9702103f02971d307cea10bfa5592d123a69040df8b81797881b` | 1 RoboARC |
| `ghcr.io/mll-lab-nu/efe:robopaint-0.2.0` | `sha256:70defef62964ce8fa2ee20032d1c2df88dd537a04de97a08d1d43b9593379d1e` | 8 RoboPaint |

The RoboDojo twins build their simulator image from the recipe in their `environment/sim/Dockerfile` (Isaac Sim from
NVIDIA's package index, RoboDojo's code and assets at pinned commits, the Python packages set to a lock file); building
it accepts the NVIDIA Isaac Sim licence. Their compose file names a prebuilt copy as `cache_from`, a private image:
where it cannot be pulled, Docker builds the recipe. The IKEA 365+ twin starts from a digest-pinned image. A twin runs
as a task of Embodied First Exam does, on a host with an NVIDIA GPU
([running.md](../efe/docs/protocol/running.md) and [operations.md](../efe/docs/operations.md), copies of that
commit's).

## Checks

`scripts/check_twins.py` (in `scripts/check_repo.sh`) computes each twin folder's git tree id from its files, all but
`SOURCE`, and compares it with the one `SOURCE` records: the contents, not the names, so a renamed folder passes and a
changed file fails. `--core-fetch` also checks each recorded tree id against the source folder at the recorded commit,
fetched from GitHub (trees only, a few seconds); `--core <clone>` does the same with a local clone.
`scripts/check_tasks.py` checks that every task names its versions (four in `tasks/pandadyn/`, two elsewhere), that each
exists, that every folder of `tasks/<suite>/` is a version of exactly one task, and that `ALIASES.tsv` matches.

## Updating a twin

A twin changes only by a new copy from Embodied First Exam. Replace the folder's files with those of the source folder
at the new commit (`git archive <commit> <path>`), set `commit` and `tree` (`git rev-parse <commit>:<path>`) in its
`SOURCE`, and run `python3 scripts/check_twins.py --core-fetch`. A renamed source folder also changes `path`, the real
task's `[metadata.sim_twins]` and `[metadata.versions]`, and `ALIASES.tsv`.
