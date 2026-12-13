# Embodied First Exam: real-robot trials

Evaluates AI coding agents (Claude Code, Codex, ...) on real robots: within a time limit, the AI writes its own program
and controls the robot through an HTTP API to complete a task. The same tasks run in simulation in
[Embodied First Exam](https://github.com/mll-lab-nu/embodied-first-exam), and each task's simulated twins are here
too, next to it ([Versions](#versions)).

We provide the tasks, their SOPs and everything that runs the AI; a lab writes one file, its robot's driver. The
interface is the robot service's HTTP API on the robot PC, `eai-standard/3.0`, the wire protocol of the simulated tasks:
`/spec`, `/status`, `/observe`, `/submit`, `/finish` ([docs/protocol/robot_api.md](docs/protocol/robot_api.md)).
The AI reaches it through its client or the same MCP tools as in simulation.

## How it works

```mermaid
flowchart LR
  subgraph AIH["AI computer: Linux + Docker"]
    RT["run_trial.py<br/>one command per trial"] --> HB["Harbor"] --> AC["AI container<br/>agent under test"]
    LB["live board<br/>optional"]
  end
  subgraph RPC["Robot PC"]
    SV["service.py<br/>API :8000, console :8080,<br/>safety checks, records"]
    DR["my_robot.py<br/>the lab's driver"]
  end
  subgraph CELL["Robot cell"]
    ARM["arms + controller<br/>limits, watchdog, e-stop"]
    CAM["AI cameras<br/>calibrated"]
    WIT["judges' cameras"]
  end
  OP(["operator"])
  JG(["judges"])
  AC -- "eai-standard/3.0 over the LAN" --> SV
  RT -. "console: Reset done?<br/>trial folder" .-> SV
  LB -. "console" .-> SV
  SV -- "info, read, command, hold, images" --> DR
  DR --> ARM
  DR --> CAM
  DR --> WIT
  OP -- "console: Reset done, Pause" --> SV
  RT -- "trial folder" --> JG
  classDef lab fill:#fde2c8,stroke:#d9822b,color:#000
  classDef ours fill:#e3e8ef,stroke:#7a8699,color:#000
  classDef ext fill:#ffffff,stroke:#7a8699,color:#000
  class DR,ARM,CAM,WIT,OP lab
  class RT,AC,LB,SV ours
  class HB ext
```

Orange: what the lab provides, with the two computers. Grey: this repository. White:
[Harbor](https://harborframework.com/docs), the agent runner. The AI container calls the robot PC directly; the AI
never sees the judges' cameras.

## For labs: run a task on your robot

You need a robot PC with Python 3.11+, an AI computer on the same network (Linux with Docker; we run the AI there) and
an operator.

1. **Write** [robot_service/my_robot.py](robot_service/my_robot.py): fill in its `TODO` methods (read the joints, send
   joint targets, grab camera images). A working example: [robot_service/fake_driver.py](robot_service/fake_driver.py).
2. **Check** it: `python3 robot_service/service.py --check --task tasks/<benchmark>/<task>`.
3. **Run a trial**: `python3 robot_service/service.py --task tasks/<benchmark>/<task> --trial <id>`, set the scene per
   the task's `SOP.md` and press "Reset done" in the console. We do the rest.

One page: [docs/lab_guide.md](docs/lab_guide.md).

## For us

One command per trial, on the lab's AI computer: `python3 scripts/run_trial.py <task> <robot PC> <agent> [model]`.
Setting up a lab, judging, the live board, the testbed and the repository's checks:
[docs/maintainers.md](docs/maintainers.md).

## Layout

| Path | Content |
|---|---|
| [docs/lab_guide.md](docs/lab_guide.md) | the lab's guide, one page |
| [docs/maintainers.md](docs/maintainers.md) | ours: a new lab, every trial, judging, the live board, checks |
| `docs/protocol/` | [robot_api.md](docs/protocol/robot_api.md) the API; [sop.md](docs/protocol/sop.md) the procedure for every task (operator, judges); [tasks.md](docs/protocol/tasks.md) the task format and its checks; [trial_sheet.csv](docs/protocol/trial_sheet.csv) |
| `robot_service/` | `my_robot.py` (the lab's driver, to fill in), `fake_driver.py` (a working example), `service.py` (API, safety checks, records, console; `--check`), `driver.py` (the contract), `selfcheck.py` and `conformance.py` (the checks), `test_end_paths.py` (the episode's ends and `/reset`, with the fake robot) |
| `scripts/` | `run_trial.py` (one trial), `make_task.py` (a task's prompt and SOP, and its -real-practice folder), `check_tasks.py` (the task-structure and versions check), `check_twins.py` (the twins are their sources, byte for byte), `check_repo.sh` (the repository's checks) |
| `agent_side/` | the AI container's side: `rw_client.py` (the AI's client), `efe_mcp/server.py` (the robot's MCP tools, `efe-robot`), `test_mcp.py` (their test, with the fake robot), `hooks/` (operator messages in assisted trials), `test_agent.py` (the scripted test agent) |
| `live_board/` | a live page of a running trial, on the AI computer |
| [testbed/](testbed/README.md) | a MuJoCo stand-in for a robot PC, to test the whole pipeline |
| `tasks/<benchmark>/<task>-real/` | one folder per task: `README.md` overview, `SOP.md` operator procedure, `instruction.md` the AI's prompt ([format](docs/protocol/tasks.md)) |
| `tasks/<benchmark>/<task>-real-practice/`, `<twin>-realtime/`, `<twin>-realtime-practice/` | the task's other versions ([Versions](#versions)) |
| [twins/](twins/README.md) | where the twins come from, and [ALIASES.tsv](twins/ALIASES.tsv), every version of every task |

## Versions

Each task has four versions, sibling folders of `tasks/<benchmark>/`, named in its `task.toml` `[metadata.versions]`:

| Version | Folder | What it is |
|---|---|---|
| real | `<task>-real` | the task on real hardware |
| real-practice | `<task>-real-practice` | the same, with simulator practice before the live episode |
| realtime | `<twin>-realtime` | its simulated twin: the same scene in simulation, live on a clock that does not stop |
| realtime-practice | `<twin>-realtime-practice` | the twin, with simulator practice before the live episode |

real = the hardware task, realtime = its simulated twin, and a `-practice` suffix = the version with simulator practice:
before the live episode, the agent may practise as often as it likes on a perturbed simulated copy of the task. The copy
never says whether a try succeeded and is never graded. It closes for good when the live episode starts (the agent's
first request to the live robot; on a twin, its first live `submit`); a live reset does not reopen it. Practice time
counts against the same time limit and is recorded separately.

A `-real-practice` folder is generated from its `-real` sibling (`scripts/make_task.py`), whose templates, values and
`files/` it shares; it is run like any task, by its own folder. The twins are copies of tasks of Embodied First Exam,
byte for byte ([twins/README.md](twins/README.md)).

## Tasks

| Task | Robot | Other versions |
|---|---|---|
| [robodojo-cover-blocks-real](tasks/robodojo/robodojo-cover-blocks-real/README.md) | two I2RT YAM arms | [real-practice](tasks/robodojo/robodojo-cover-blocks-real-practice/) · [realtime](tasks/robodojo/robodojo-yam-cover-blocks-i00-realtime/) · [realtime-practice](tasks/robodojo/robodojo-yam-cover-blocks-i00-realtime-practice/) |
| [robodojo-stack-blocks-real](tasks/robodojo/robodojo-stack-blocks-real/README.md) | two I2RT YAM arms | [real-practice](tasks/robodojo/robodojo-stack-blocks-real-practice/) · [realtime](tasks/robodojo/robodojo-yam-stack-blocks-i00-realtime/) · [realtime-practice](tasks/robodojo/robodojo-yam-stack-blocks-i00-realtime-practice/) |
| [robodojo-stack-bowls-real](tasks/robodojo/robodojo-stack-bowls-real/README.md) | two I2RT YAM arms | [real-practice](tasks/robodojo/robodojo-stack-bowls-real-practice/) · [realtime](tasks/robodojo/robodojo-yam-stack-bowls-i00-realtime/) · [realtime-practice](tasks/robodojo/robodojo-yam-stack-bowls-i00-realtime-practice/) |
| [robodojo-push-t-real](tasks/robodojo/robodojo-push-t-real/README.md) | two I2RT YAM arms | [real-practice](tasks/robodojo/robodojo-push-t-real-practice/) · [realtime](tasks/robodojo/robodojo-yam-push-t-i00-realtime/) · [realtime-practice](tasks/robodojo/robodojo-yam-push-t-i00-realtime-practice/) |
| [robodojo-swap-blocks-real](tasks/robodojo/robodojo-swap-blocks-real/README.md) | two I2RT YAM arms | [real-practice](tasks/robodojo/robodojo-swap-blocks-real-practice/) · [realtime](tasks/robodojo/robodojo-yam-swap-blocks-i00-realtime/) · [realtime-practice](tasks/robodojo/robodojo-yam-swap-blocks-i00-realtime-practice/) |
| [robodojo-play-tic-tac-toe-real](tasks/robodojo/robodojo-play-tic-tac-toe-real/README.md) | two I2RT YAM arms | [real-practice](tasks/robodojo/robodojo-play-tic-tac-toe-real-practice/) · [realtime](tasks/robodojo/robodojo-yam-play-tic-tac-toe-i00-realtime/) · [realtime-practice](tasks/robodojo/robodojo-yam-play-tic-tac-toe-i00-realtime-practice/) |
| [robodojo-arrange-largest-number-real](tasks/robodojo/robodojo-arrange-largest-number-real/README.md) | two I2RT YAM arms | [real-practice](tasks/robodojo/robodojo-arrange-largest-number-real-practice/) · [realtime](tasks/robodojo/robodojo-yam-arrange-largest-number-i00-realtime/) · [realtime-practice](tasks/robodojo/robodojo-yam-arrange-largest-number-i00-realtime-practice/) |
| [roboarc-buzz-wire-real](tasks/roboarc/roboarc-buzz-wire-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-buzz-wire-real-practice/) · [realtime](tasks/roboarc/roboarc-buzz-wire-3d-01-i01-realtime/) · [realtime-practice](tasks/roboarc/roboarc-buzz-wire-3d-01-i01-realtime-practice/) |
| [roboarc-cast-keyhole-real](tasks/roboarc/roboarc-cast-keyhole-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-cast-keyhole-real-practice/) · [realtime](tasks/roboarc/roboarc-cast-keyhole-01-yam-i01-realtime/) · [realtime-practice](tasks/roboarc/roboarc-cast-keyhole-01-yam-i01-realtime-practice/) |
| [roboarc-knot-untying-real](tasks/roboarc/roboarc-knot-untying-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-knot-untying-real-practice/) · [realtime](tasks/roboarc/roboarc-knot-untying-01-i01-realtime/) · [realtime-practice](tasks/roboarc/roboarc-knot-untying-01-i01-realtime-practice/) |
| [roboarc-blanket-flatten-real](tasks/roboarc/roboarc-blanket-flatten-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-blanket-flatten-real-practice/) · [realtime](tasks/roboarc/roboarc-blanket-flatten-01-i01-realtime/) · [realtime-practice](tasks/roboarc/roboarc-blanket-flatten-01-i01-realtime-practice/) |
| [roboarc-cast-coil-real](tasks/roboarc/roboarc-cast-coil-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-cast-coil-real-practice/) · [realtime](tasks/roboarc/roboarc-cast-coil-01-i01-realtime/) · [realtime-practice](tasks/roboarc/roboarc-cast-coil-01-i01-realtime-practice/) |
| [roboarc-fiber-bundling-real](tasks/roboarc/roboarc-fiber-bundling-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-fiber-bundling-real-practice/) · [realtime](tasks/roboarc/roboarc-fiber-bundling-01-i01-realtime/) · [realtime-practice](tasks/roboarc/roboarc-fiber-bundling-01-i01-realtime-practice/) |
| [roboarc-hedgehog-in-cage-real](tasks/roboarc/roboarc-hedgehog-in-cage-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-hedgehog-in-cage-real-practice/) · [realtime](tasks/roboarc/roboarc-hedgehog-in-cage-01-i01-realtime/) · [realtime-practice](tasks/roboarc/roboarc-hedgehog-in-cage-01-i01-realtime-practice/) |
| [roboarc-horseshoe-ring-real](tasks/roboarc/roboarc-horseshoe-ring-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-horseshoe-ring-real-practice/) · [realtime](tasks/roboarc/roboarc-horseshoe-ring-01-i01-realtime/) · [realtime-practice](tasks/roboarc/roboarc-horseshoe-ring-01-i01-realtime-practice/) |
| [roboarc-ikea365-real](tasks/roboarc/roboarc-ikea365-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-ikea365-real-practice/) · [realtime](tasks/roboarc/roboarc-ikea-ikea365-i00-realtime/) · [realtime-practice](tasks/roboarc/roboarc-ikea-ikea365-i00-realtime-practice/) |
| [roboarc-interlocked-claws-real](tasks/roboarc/roboarc-interlocked-claws-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-interlocked-claws-real-practice/) · [realtime](tasks/roboarc/roboarc-interlocked-claws-01-i01-realtime/) · [realtime-practice](tasks/roboarc/roboarc-interlocked-claws-01-i01-realtime-practice/) |
| [roboarc-lock-picking-real](tasks/roboarc/roboarc-lock-picking-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-lock-picking-real-practice/) · [realtime](tasks/roboarc/roboarc-lock-picking-01-i01-realtime/) · [realtime-practice](tasks/roboarc/roboarc-lock-picking-01-i01-realtime-practice/) |
| [roboarc-orbits-real](tasks/roboarc/roboarc-orbits-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-orbits-real-practice/) · [realtime](tasks/roboarc/roboarc-orbits-01-i01-realtime/) · [realtime-practice](tasks/roboarc/roboarc-orbits-01-i01-realtime-practice/) |
| [roboarc-slotted-post-ring-real](tasks/roboarc/roboarc-slotted-post-ring-real/README.md) | two I2RT YAM arms | [real-practice](tasks/roboarc/roboarc-slotted-post-ring-real-practice/) · [realtime](tasks/roboarc/roboarc-slotted-post-ring-01-i01-realtime/) · [realtime-practice](tasks/roboarc/roboarc-slotted-post-ring-01-i01-realtime-practice/) |
| [robopaint-kaishu-yong-real](tasks/robopaint/robopaint-kaishu-yong-real/README.md) | one I2RT YAM arm holding a Chinese brush | [real-practice](tasks/robopaint/robopaint-kaishu-yong-real-practice/) · [realtime](tasks/robopaint/robopaint-kaishu-yong-yam-i01-realtime/) · [realtime-practice](tasks/robopaint/robopaint-kaishu-yong-yam-i01-realtime-practice/) |
| [robopaint-enso-taido-real](tasks/robopaint/robopaint-enso-taido-real/README.md) | one I2RT YAM arm holding a Chinese brush | [real-practice](tasks/robopaint/robopaint-enso-taido-real-practice/) · [realtime](tasks/robopaint/robopaint-enso-taido-yam-i01-realtime/) · [realtime-practice](tasks/robopaint/robopaint-enso-taido-yam-i01-realtime-practice/) |
| [robopaint-xingshu-shan-real](tasks/robopaint/robopaint-xingshu-shan-real/README.md) | one I2RT YAM arm holding a Chinese brush | [real-practice](tasks/robopaint/robopaint-xingshu-shan-real-practice/) · [realtime](tasks/robopaint/robopaint-xingshu-shan-yam-i01-realtime/) · [realtime-practice](tasks/robopaint/robopaint-xingshu-shan-yam-i01-realtime-practice/) |
| [robopaint-xingshu-feng-real](tasks/robopaint/robopaint-xingshu-feng-real/README.md) | one I2RT YAM arm holding a Chinese brush | [real-practice](tasks/robopaint/robopaint-xingshu-feng-real-practice/) · [realtime](tasks/robopaint/robopaint-xingshu-feng-yam-i01-realtime/) · [realtime-practice](tasks/robopaint/robopaint-xingshu-feng-yam-i01-realtime-practice/) |
| [robopaint-xingshu-he-real](tasks/robopaint/robopaint-xingshu-he-real/README.md) | one I2RT YAM arm holding a Chinese brush | [real-practice](tasks/robopaint/robopaint-xingshu-he-real-practice/) · [realtime](tasks/robopaint/robopaint-xingshu-he-yam-i01-realtime/) · [realtime-practice](tasks/robopaint/robopaint-xingshu-he-yam-i01-realtime-practice/) |
| [robopaint-xingshu-nian-real](tasks/robopaint/robopaint-xingshu-nian-real/README.md) | one I2RT YAM arm holding a Chinese brush | [real-practice](tasks/robopaint/robopaint-xingshu-nian-real-practice/) · [realtime](tasks/robopaint/robopaint-xingshu-nian-yam-i01-realtime/) · [realtime-practice](tasks/robopaint/robopaint-xingshu-nian-yam-i01-realtime-practice/) |
| [robopaint-caoshu-wen-real](tasks/robopaint/robopaint-caoshu-wen-real/README.md) | one I2RT YAM arm holding a Chinese brush | [real-practice](tasks/robopaint/robopaint-caoshu-wen-real-practice/) · [realtime](tasks/robopaint/robopaint-caoshu-wen-yam-i01-realtime/) · [realtime-practice](tasks/robopaint/robopaint-caoshu-wen-yam-i01-realtime-practice/) |
| [robopaint-caoshu-zhen-real](tasks/robopaint/robopaint-caoshu-zhen-real/README.md) | one I2RT YAM arm holding a Chinese brush | [real-practice](tasks/robopaint/robopaint-caoshu-zhen-real-practice/) · [realtime](tasks/robopaint/robopaint-caoshu-zhen-yam-i01-realtime/) · [realtime-practice](tasks/robopaint/robopaint-caoshu-zhen-yam-i01-realtime-practice/) |
| [pandadyn-s10-swinging-load-transit-dock-real](tasks/pandadyn/pandadyn-s10-swinging-load-transit-dock-real/README.md) | one I2RT YAM arm | [real-practice](tasks/pandadyn/pandadyn-s10-swinging-load-transit-dock-real-practice/) · [realtime](tasks/pandadyn/pandadyn-s10-swinging-load-transit-dock-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-s10-swinging-load-transit-dock-i00-realtime-practice/) |
| [pandadyn-d04-shared-tray-transport-discharge-real](tasks/pandadyn/pandadyn-d04-shared-tray-transport-discharge-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d04-shared-tray-transport-discharge-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d04-shared-tray-transport-discharge-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d04-shared-tray-transport-discharge-i00-realtime-practice/) |
| [pandadyn-d01-reciprocal-cup-relay-real](tasks/pandadyn/pandadyn-d01-reciprocal-cup-relay-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d01-reciprocal-cup-relay-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d01-reciprocal-cup-relay-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d01-reciprocal-cup-relay-i00-realtime-practice/) |
| [pandadyn-d02-strike-catch-merge-real](tasks/pandadyn/pandadyn-d02-strike-catch-merge-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d02-strike-catch-merge-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d02-strike-catch-merge-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d02-strike-catch-merge-i00-realtime-practice/) |
| [pandadyn-d03-cooperative-puck-course-real](tasks/pandadyn/pandadyn-d03-cooperative-puck-course-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d03-cooperative-puck-course-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d03-cooperative-puck-course-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d03-cooperative-puck-course-i00-realtime-practice/) |
| [pandadyn-d05-moving-ramp-relay-real](tasks/pandadyn/pandadyn-d05-moving-ramp-relay-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d05-moving-ramp-relay-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d05-moving-ramp-relay-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d05-moving-ramp-relay-i00-realtime-practice/) |
| [pandadyn-d06-moving-bank-relay-real](tasks/pandadyn/pandadyn-d06-moving-bank-relay-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d06-moving-bank-relay-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d06-moving-bank-relay-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d06-moving-bank-relay-i00-realtime-practice/) |
| [pandadyn-d07-spring-gate-switchyard-real](tasks/pandadyn/pandadyn-d07-spring-gate-switchyard-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d07-spring-gate-switchyard-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d07-spring-gate-switchyard-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d07-spring-gate-switchyard-i00-realtime-practice/) |
| [pandadyn-d08-pendulum-energy-relay-real](tasks/pandadyn/pandadyn-d08-pendulum-energy-relay-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d08-pendulum-energy-relay-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d08-pendulum-energy-relay-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d08-pendulum-energy-relay-i00-realtime-practice/) |
| [pandadyn-d09-lever-launch-catch-reload-real](tasks/pandadyn/pandadyn-d09-lever-launch-catch-reload-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d09-lever-launch-catch-reload-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d09-lever-launch-catch-reload-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d09-lever-launch-catch-reload-i00-realtime-practice/) |
| [pandadyn-d10-moving-grasp-handover-real](tasks/pandadyn/pandadyn-d10-moving-grasp-handover-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d10-moving-grasp-handover-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d10-moving-grasp-handover-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d10-moving-grasp-handover-i00-realtime-practice/) |
| [pandadyn-d11-moving-fixture-unlock-real](tasks/pandadyn/pandadyn-d11-moving-fixture-unlock-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d11-moving-fixture-unlock-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d11-moving-fixture-unlock-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d11-moving-fixture-unlock-i00-realtime-practice/) |
| [pandadyn-d12-reciprocal-sliding-transfer-real](tasks/pandadyn/pandadyn-d12-reciprocal-sliding-transfer-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d12-reciprocal-sliding-transfer-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d12-reciprocal-sliding-transfer-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d12-reciprocal-sliding-transfer-i00-realtime-practice/) |
| [pandadyn-d13-supported-cube-flip-relay-real](tasks/pandadyn/pandadyn-d13-supported-cube-flip-relay-real/README.md) | two I2RT YAM arms | [real-practice](tasks/pandadyn/pandadyn-d13-supported-cube-flip-relay-real-practice/) · [realtime](tasks/pandadyn/pandadyn-d13-supported-cube-flip-relay-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-d13-supported-cube-flip-relay-i00-realtime-practice/) |
| [pandadyn-s01-cup-route-delivery-real](tasks/pandadyn/pandadyn-s01-cup-route-delivery-real/README.md) | one I2RT YAM arm | [real-practice](tasks/pandadyn/pandadyn-s01-cup-route-delivery-real-practice/) · [realtime](tasks/pandadyn/pandadyn-s01-cup-route-delivery-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-s01-cup-route-delivery-i00-realtime-practice/) |
| [pandadyn-s02-plate-catch-transport-release-real](tasks/pandadyn/pandadyn-s02-plate-catch-transport-release-real/README.md) | one I2RT YAM arm | [real-practice](tasks/pandadyn/pandadyn-s02-plate-catch-transport-release-real-practice/) · [realtime](tasks/pandadyn/pandadyn-s02-plate-catch-transport-release-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-s02-plate-catch-transport-release-i00-realtime-practice/) |
| [pandadyn-s03-clear-gate-hockey-real](tasks/pandadyn/pandadyn-s03-clear-gate-hockey-real/README.md) | one I2RT YAM arm | [real-practice](tasks/pandadyn/pandadyn-s03-clear-gate-hockey-real-practice/) · [realtime](tasks/pandadyn/pandadyn-s03-clear-gate-hockey-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-s03-clear-gate-hockey-i00-realtime-practice/) |
| [pandadyn-s04-impact-release-relay-real](tasks/pandadyn/pandadyn-s04-impact-release-relay-real/README.md) | one I2RT YAM arm | [real-practice](tasks/pandadyn/pandadyn-s04-impact-release-relay-real-practice/) · [realtime](tasks/pandadyn/pandadyn-s04-impact-release-relay-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-s04-impact-release-relay-i00-realtime-practice/) |
| [pandadyn-s05-sliding-receive-align-deliver-real](tasks/pandadyn/pandadyn-s05-sliding-receive-align-deliver-real/README.md) | one I2RT YAM arm | [real-practice](tasks/pandadyn/pandadyn-s05-sliding-receive-align-deliver-real-practice/) · [realtime](tasks/pandadyn/pandadyn-s05-sliding-receive-align-deliver-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-s05-sliding-receive-align-deliver-i00-realtime-practice/) |
| [pandadyn-s06-cube-flip-route-recover-real](tasks/pandadyn/pandadyn-s06-cube-flip-route-recover-real/README.md) | one I2RT YAM arm | [real-practice](tasks/pandadyn/pandadyn-s06-cube-flip-route-recover-real-practice/) · [realtime](tasks/pandadyn/pandadyn-s06-cube-flip-route-recover-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-s06-cube-flip-route-recover-i00-realtime-practice/) |
| [pandadyn-s07-conveyor-load-brake-unload-real](tasks/pandadyn/pandadyn-s07-conveyor-load-brake-unload-real/README.md) | one I2RT YAM arm | [real-practice](tasks/pandadyn/pandadyn-s07-conveyor-load-brake-unload-real-practice/) · [realtime](tasks/pandadyn/pandadyn-s07-conveyor-load-brake-unload-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-s07-conveyor-load-brake-unload-i00-realtime-practice/) |
| [pandadyn-s08-load-switch-recover-real](tasks/pandadyn/pandadyn-s08-load-switch-recover-real/README.md) | one I2RT YAM arm | [real-practice](tasks/pandadyn/pandadyn-s08-load-switch-recover-real-practice/) · [realtime](tasks/pandadyn/pandadyn-s08-load-switch-recover-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-s08-load-switch-recover-i00-realtime-practice/) |
| [pandadyn-s09-toss-recatch-delivery-real](tasks/pandadyn/pandadyn-s09-toss-recatch-delivery-real/README.md) | one I2RT YAM arm | [real-practice](tasks/pandadyn/pandadyn-s09-toss-recatch-delivery-real-practice/) · [realtime](tasks/pandadyn/pandadyn-s09-toss-recatch-delivery-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-s09-toss-recatch-delivery-i00-realtime-practice/) |
| [pandadyn-s11-cylinder-rescue-route-deliver-real](tasks/pandadyn/pandadyn-s11-cylinder-rescue-route-deliver-real/README.md) | one I2RT YAM arm | [real-practice](tasks/pandadyn/pandadyn-s11-cylinder-rescue-route-deliver-real-practice/) · [realtime](tasks/pandadyn/pandadyn-s11-cylinder-rescue-route-deliver-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-s11-cylinder-rescue-route-deliver-i00-realtime-practice/) |
| [pandadyn-s12-moving-bridge-puck-relay-real](tasks/pandadyn/pandadyn-s12-moving-bridge-puck-relay-real/README.md) | one I2RT YAM arm | [real-practice](tasks/pandadyn/pandadyn-s12-moving-bridge-puck-relay-real-practice/) · [realtime](tasks/pandadyn/pandadyn-s12-moving-bridge-puck-relay-i00-realtime/) · [realtime-practice](tasks/pandadyn/pandadyn-s12-moving-bridge-puck-relay-i00-realtime-practice/) |

## License

[MIT](LICENSE). The simulated twins are copies from Embodied First Exam (MIT). Some files come from or show
third-party work, under their own licences (Apache-2.0, MIT, CC BY 4.0, public domain, Arphic Public License, CC0): see
[NOTICE.md](NOTICE.md), each task's `files/README.md` and each twin's `README.md`.

## Citation

```bibtex
@misc{embodiedfirstexam2026,
  title        = {Embodied First Exam},
  author       = {Kangrui Wang and Qineng Wang and Changhe Chen and Pingyue Zhang and Chi Gui and Feishi Wang and Canyu Chen and Wenli Xiao and Xiaoyu Huang and Tonghe Zhang and Linjie Li and Zihan Wang and Minyeong Kim and Yiyou Sun and Mingkai Deng and Jinyu Hou and Qi Zhu and Han Liu and Eric P. Xing and Huaxiu Yao and Zhiwen Fan and Yuejiang Liu and Dawn Song and Pieter Abbeel and Li Fei-Fei and Jiajun Wu and Yuke Zhu and Guanya Shi and Ruohan Zhang and Manling Li},
  year         = {2026},
  eprint       = {2611.12177},
  archivePrefix = {arXiv},
  url          = {https://arxiv.org/abs/2611.12177}
}
```
