#!/bin/bash
# The repository's checks, before merging a change to the service, the tools or a task (docs/maintainers.md;
# each rule and its check: docs/protocol/tasks.md, "Checks"):
#   1. one protocol id, eai-standard/3.0, in every tracked file, and /spec.timing.deviations as robot_api.md lists them;
#   2. every task's structure and its versions, four in pandadyn and two elsewhere (scripts/check_tasks.py); every
#      simulated twin byte-identical to its source in Embodied First Exam (scripts/check_twins.py); every relative link
#      of the Markdown files resolves;
#   3. every task's generated SOP.md and instruction.md, and its generated -real-practice folder (pandadyn), are up to
#      date (make_task.py --check, with its reference /spec);
#   4. the robot service's self-check and conformance test pass with the fake robot, alone and for every real-robot task,
#      -real and -real-practice (pandadyn) (the fake robot serves the task's cameras);
#   5. every end of an episode, and /reset with its 503 window, with the fake robot (robot_service/test_end_paths.py),
#      also with the service.json of every task that has a reset budget;
#   6. the MCP server efe-robot: every tool against the service with the fake robot (agent_side/test_mcp.py).
# The whole pipeline with Harbor and the MuJoCo robot: testbed/run_pipeline.sh.
set -u
R=$(cd "$(dirname "$0")/.." && pwd); cd "$R"; fail=0
DATA=$(mktemp -d); trap 'rm -rf "$DATA"' EXIT
echo "== one protocol id"
# efe/ and the folders of sim_modes/ are byte copies of Embodied First Exam (scripts/check_copies.py checks them)
if git grep -nIP 'efe-robot/\d|eai-standard/(?!3\.0\b)\d' -- . ':!scripts/check_repo.sh' ':!scripts/check_tasks.py' ':!efe/' ':!sim_modes/*/'; then
  echo "FAIL  another protocol id than eai-standard/3.0 (above)"; fail=1
else echo "ok    eai-standard/3.0 only"; fi
echo "== /spec.timing.deviations: every row of docs/protocol/robot_api.md section 6, in every reference /spec"
if python3 - <<'PY'
import glob, json, re, sys
sys.path.insert(0, "robot_service"); import service
doc = open("docs/protocol/robot_api.md").read().split("## 6.", 1)[1].split("\n## ", 1)[0]
rows = [ln for ln in doc.splitlines() if ln.startswith("| ") and not ln.startswith(("| eai-standard", "|---"))]
bad = [] if len(rows) == len(service.DEVIATIONS) else [f"robot_api.md section 6 has {len(rows)} rows, DEVIATIONS {len(service.DEVIATIONS)}"]
bad += [f for f in ["testbed/spec.json"] + glob.glob("tasks/*/*/sites/reference_spec.json")
        if json.load(open(f))["timing"]["deviations"] != service.DEVIATIONS]
bad and print("\n".join(bad)); sys.exit(1 if bad else 0)
PY
then echo "ok    the same differences in the docs, the service and the reference specs"
else echo "FAIL  (above)"; fail=1; fi
echo "== task structure and versions"
python3 scripts/check_tasks.py --summary || fail=1
echo "== simulated twins (scripts/check_twins.py; --core-fetch also checks the sources on GitHub)"
python3 scripts/check_twins.py || fail=1
echo "== the other copies from Embodied First Exam: efe/, sim_modes/, every copy's DIGEST (scripts/check_copies.py)"
python3 scripts/check_copies.py || fail=1
echo "== relative links in the Markdown files"
if python3 - <<'PY'
import os, re, subprocess, sys, urllib.parse
bad = []
for f in subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "*.md"], capture_output=True, text=True).stdout.split():
    if not os.path.isfile(f) or f.startswith("efe/") or f.count("/") >= 3 and f.startswith("sim_modes/"):
        continue                                  # byte copies of Embodied First Exam: their links are its paths
    text = re.sub(r"```.*?```", "", open(f, encoding="utf-8").read(), flags=re.S)
    base = os.path.dirname(f)                     # a task's template/ renders into the task folder: its links are from there
    base = os.path.dirname(base) if os.path.basename(base) == "template" else base
    for m in re.finditer(r"\]\(([^)\s]+)\)", text):
        u = m.group(1)
        if re.match(r"[a-z][a-z0-9+.-]*:", u) or u.startswith("#"):
            continue
        p = os.path.normpath(os.path.join(base, urllib.parse.unquote(u.split("#")[0])))
        if not os.path.exists(p):
            bad.append(f"{f}: {u}")
bad and print("\n".join(bad)); sys.exit(1 if bad else 0)
PY
then echo "ok    every relative link resolves"
else echo "FAIL  (above)"; fail=1; fi
echo "== generated files"
for t in tasks/*/*-real/; do
  t=${t%/}; spec=testbed/spec.json
  [ -f "$t/sites/reference_spec.json" ] && spec=$t/sites/reference_spec.json
  if python3 scripts/make_task.py "$t" --spec "$spec" --check; then echo "ok    $t"
  else echo "STALE $t"; fail=1; fi
done
echo "== the robot service with the fake robot (serving each task's cameras)"
for t in "" tasks/*/*-real/ tasks/*/*-real-practice/; do
  t=${t%/}
  cams=$([ -n "$t" ] && python3 -c 'import json, sys; c = json.load(open(sys.argv[1])).get("cameras"); print(json.dumps({"cameras": c}) if c else "{}")' "$t/service.json" || echo "{}")
  if python3 robot_service/service.py --driver fake --driver-args "$cams" --check ${t:+--task "$t"} --data "$DATA" > "$DATA/log" 2>&1; then
    echo "ok    ${t:-(no task)}: $(grep '^\[check\] [0-9]' "$DATA/log" | cut -d';' -f1)"
  else echo "FAIL  ${t:-(no task)}"; grep -E "^(FAIL|\[check\]|\[robot\] refusing)" "$DATA/log"; fail=1; fi
done
echo "== the episode's ends and /reset with the fake robot (robot_service/test_end_paths.py)"
resets=$(for t in tasks/*/*-real/; do python3 -c 'import json, sys; sys.exit(0 if json.load(open(sys.argv[1])).get("resets") else 1)' "$t/service.json" && echo "${t%/}"; done)
if python3 robot_service/test_end_paths.py --data "$DATA/end_paths" --task $resets > "$DATA/log" 2>&1; then
  echo "ok    $(tail -1 "$DATA/log" | cut -d';' -f1), with the /reset of: $(echo $resets | xargs -n1 basename | xargs)"
else echo "FAIL  end paths"; grep -E "^(FAIL|[0-9]+/[0-9]+ checks)" "$DATA/log"; fail=1; fi
echo "== the MCP server efe-robot with the fake robot (agent_side/test_mcp.py)"
if python3 agent_side/test_mcp.py --data "$DATA/mcp" > "$DATA/log" 2>&1; then echo "ok    $(tail -1 "$DATA/log")"
else echo "FAIL  MCP tools"; grep -E "^(FAIL|[0-9]+/[0-9]+ checks)" "$DATA/log"; fail=1; fi
exit $fail
