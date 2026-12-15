#!/usr/bin/env python3
"""The check of the copies from Embodied First Exam besides the twins (efe/README.md, sim_modes/README.md):

  1. efe/: every path efe/SOURCE lists hashes to the git object id it records (a tree for a folder, a blob for a file),
     and efe/ holds nothing else (but SOURCE and README.md);
  2. sim_modes/<suite>/<dir>/: its files (all but SOURCE) hash to the tree id its SOURCE records, its name is its
     source folder's, and sim_modes/MODES.tsv lists exactly these folders (--write-modes rewrites it);
  3. DIGEST: in every twin (tasks/<suite>/*/ with a SOURCE) and every folder of sim_modes/, the DIGEST file is the
     digest of the folder's files as Embodied First Exam computes it (ci_checks/check-dataset-manifest.sh there):
     the copies keep the digest results are attributed by.

  python3 scripts/check_copies.py                 the checks above, offline
  python3 scripts/check_copies.py --core CLONE    also: every recorded id is the source's at the recorded commit, in a
                                                  clone of Embodied First Exam
  python3 scripts/check_copies.py --core-fetch    the same, from a blobless fetch from GitHub (network); when the
                                                  commit cannot be fetched, from efe/SOURCE's also_ref (the same tree)
  python3 scripts/check_copies.py --write-modes   rewrite sim_modes/MODES.tsv from the SOURCE files

Prints `FAIL <what>`; exit code 1 when anything fails. Standard library only (and git, for --core and --core-fetch)."""
import argparse, fnmatch, hashlib, os, pathlib, subprocess, sys, tempfile, tomllib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_twins import ROOT, git_tree, twins  # noqa: E402

EFE = os.path.join(ROOT, "efe")
MODES_DIR = os.path.join(ROOT, "sim_modes")
MODES_TSV = os.path.join(MODES_DIR, "MODES.tsv")
MODE_KEYS = ("repo", "commit", "path", "tree", "real_task", "mode")
MODES_HEADER = ("suite", "dir", "mode", "robot", "digest", "real_task", "core_path")
MODES_NOTE = "# names equal core task names; results are keyed by DIGEST\n"
EFE_OWN = ("SOURCE", "README.md", ".gitignore")

# Embodied First Exam's task digest (ci_checks/check-dataset-manifest.sh, scripts/task_conventions.py digest()):
# task.toml, instruction.md, README.md, trajectory.json and every file under environment/, tests/, solution/, steps/,
# sorted by path, Harbor's default ignores left out. SOURCE and DIGEST are not among them.
IGNORE_NAMES = ("*.pyc", ".DS_Store", "*.swp", "*.swo", "*~")


def digest(task):
    task = pathlib.Path(task)
    files = [task / n for n in ("task.toml", "instruction.md", "README.md", "trajectory.json") if (task / n).exists()]
    for sub in ("environment", "tests", "solution", "steps"):
        if (task / sub).exists():
            files += [p for p in (task / sub).rglob("*") if p.is_file()]
    rels = sorted({p.relative_to(task).as_posix() for p in files})
    rels = [r for r in rels if "__pycache__" not in r.split("/")[:-1]
            and not any(fnmatch.fnmatchcase(r.rsplit("/", 1)[-1], pat) for pat in IGNORE_NAMES)]
    outer = hashlib.sha256()
    for rel in rels:
        outer.update(f"{rel}\0{hashlib.sha256((task / rel).read_bytes()).hexdigest()}\n".encode())
    return "sha256:" + outer.hexdigest()


def staged(rel):
    """A build context a script of efe/ stages (efe/.gitignore): images/<name>/context/, never part of the copy."""
    q = rel.split("/")
    return len(q) >= 3 and q[0] == "images" and q[2] == "context"


def efe_tree(path):
    """git_tree of efe/PATH without the staged build contexts under it."""
    def tree(rel):
        ents = []
        for n in os.listdir(os.path.join(EFE, rel)):
            r = f"{rel}/{n}"; p = os.path.join(EFE, r)
            if n == "__pycache__" or n.endswith(".pyc") or staged(r):
                continue
            if os.path.isdir(p) and not os.path.islink(p):
                sub = tree(r)
                if sub:
                    ents.append((n + "/", b"40000", sub))
            else:
                mode = b"120000" if os.path.islink(p) else b"100755" if os.stat(p).st_mode & 0o100 else b"100644"
                ents.append((n, mode, bytes.fromhex(blob_id(p))))
        if not ents:
            return None
        body = b"".join(m + b" " + n.rstrip("/").encode() + b"\0" + h for n, m, h in sorted(ents, key=lambda e: e[0].encode()))
        return hashlib.sha1(b"tree %d\0" % len(body) + body).digest()
    t = tree(path)
    return t.hex() if t else None


def blob_id(p):
    if os.path.islink(p):
        raw = os.readlink(p).encode()
    else:
        raw = open(p, "rb").read()
    return hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()


def sim_modes():
    if not os.path.isdir(MODES_DIR):
        return
    for s in sorted(os.listdir(MODES_DIR)):
        sd = os.path.join(MODES_DIR, s)
        if os.path.isdir(sd):
            for t in sorted(os.listdir(sd)):
                if os.path.isdir(os.path.join(sd, t)):
                    yield os.path.join(sd, t)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--core", help="a clone of Embodied First Exam that has the recorded commit")
    g.add_argument("--core-fetch", action="store_true", help="fetch the recorded commit from GitHub (trees only)")
    ap.add_argument("--write-modes", action="store_true", help="rewrite sim_modes/MODES.tsv")
    a = ap.parse_args()
    fails, against = [], []   # against: (what, commit, path, object id)

    # 1. efe/
    src = tomllib.load(open(os.path.join(EFE, "SOURCE"), "rb"))
    objs = src["objects"]
    for path, oid in objs.items():
        p = os.path.join(EFE, path)
        got = efe_tree(path) if os.path.isdir(p) else blob_id(p) if os.path.lexists(p) else None
        if got != oid:
            fails.append(f"efe/{path}: {got or '(missing)'}, SOURCE has {oid}")
        against.append((f"efe/{path}", src["commit"], path, oid))
    for d, dirs, files in os.walk(EFE):
        dirs[:] = [x for x in dirs if x != "__pycache__" and not staged(os.path.relpath(os.path.join(d, x), EFE))]
        for f in files:
            rel = os.path.relpath(os.path.join(d, f), EFE)
            if rel in EFE_OWN or f.endswith(".pyc"):
                continue
            if not any(rel == k or rel.startswith(k + "/") for k in objs):
                fails.append(f"efe/{rel}: not under a path efe/SOURCE lists")

    # 2. sim_modes/
    rows, n_modes = [], 0
    for t in sim_modes():
        n_modes += 1; W = os.path.relpath(t, ROOT)
        try:
            s = tomllib.load(open(os.path.join(t, "SOURCE"), "rb"))
        except (OSError, tomllib.TOMLDecodeError) as e:
            fails.append(f"{W}: no SOURCE or not TOML: {e}"); continue
        miss = [k for k in MODE_KEYS if not isinstance(s.get(k), str) or not s[k]]
        if miss:
            fails.append(f"{W}: SOURCE lacks {miss}"); continue
        suite = os.path.basename(os.path.dirname(t))
        if s["path"] != f"tasks/{suite}/{os.path.basename(t)}":
            fails.append(f"{W}: SOURCE path {s['path']} is not tasks/{suite}/{os.path.basename(t)}")
        if not s["path"].endswith("-" + s["mode"]):
            fails.append(f"{W}: mode {s['mode']} is not the source folder's")
        if not os.path.isdir(os.path.join(ROOT, "tasks", suite, s["real_task"])):
            fails.append(f"{W}: real_task {s['real_task']} is not a folder of tasks/{suite}/")
        got = git_tree(t)
        if got != s["tree"]:
            fails.append(f"{W}: its files (all but SOURCE) are not the source's: tree {got}, SOURCE has {s['tree']}")
        against.append((W, s["commit"], s["path"], s["tree"]))
        try:
            robot = tomllib.load(open(os.path.join(t, "task.toml"), "rb"))["metadata"]["robot"]
            dg = open(os.path.join(t, "DIGEST")).read().strip()
        except (OSError, KeyError, tomllib.TOMLDecodeError) as e:
            fails.append(f"{W}: no [metadata] robot in task.toml or no DIGEST: {e}"); continue
        rows.append((suite, os.path.basename(t), s["mode"], robot, dg, s["real_task"], s["path"]))
    text = MODES_NOTE + "\t".join(MODES_HEADER) + "\n" + "".join("\t".join(r) + "\n" for r in sorted(rows))
    if a.write_modes:
        open(MODES_TSV, "w").write(text)
    elif not os.path.isfile(MODES_TSV) or open(MODES_TSV).read() != text:
        fails.append("sim_modes/MODES.tsv does not match the SOURCE files (scripts/check_copies.py --write-modes)")

    # 3. DIGEST of every copied task folder
    n_dig = 0
    for t in list(twins()) + list(sim_modes()):
        n_dig += 1; W = os.path.relpath(t, ROOT)
        f = os.path.join(t, "DIGEST")
        have = open(f).read().strip() if os.path.isfile(f) else None
        if have != digest(t):
            fails.append(f"{W}: DIGEST {have} is not the digest of its files {digest(t)}")

    # against Embodied First Exam
    if a.core or a.core_fetch:
        with tempfile.TemporaryDirectory() as tmp:
            clone, commits = a.core, {c for _, c, _, _ in against}
            alias = {}
            if a.core_fetch:
                clone = tmp
                subprocess.run(["git", "init", "-q", "--bare", tmp], check=True)
                for c in sorted(commits):
                    r = subprocess.run(["git", "-C", tmp, "fetch", "-q", "--depth", "1", "--filter=blob:none", src["repo"], c],
                                       capture_output=True)
                    if r.returncode and c == src["commit"]:   # not fetchable any more: the ref with the same tree
                        subprocess.run(["git", "-C", tmp, "fetch", "-q", "--depth", "1", "--filter=blob:none", src["repo"],
                                        src["also_ref"]], check=True)
                        alias[c] = "FETCH_HEAD"
            for c in commits:
                ref = alias.get(c, c)
                r = subprocess.run(["git", "-C", clone, "rev-parse", f"{ref}^{{tree}}"], capture_output=True, text=True)
                if c == src["commit"] and r.stdout.strip() != src["root_tree"]:
                    fails.append(f"{c[:12]} ({ref}): root tree {r.stdout.strip() or '(missing)'}, not {src['root_tree']}")
            for W, c, path, oid in against:
                r = subprocess.run(["git", "-C", clone, "rev-parse", f"{alias.get(c, c)}:{path}"], capture_output=True, text=True)
                if r.returncode or r.stdout.strip() != oid:
                    fails.append(f"{W}: {path} at {c[:12]} is {r.stdout.strip() or '(missing)'}, not {oid}")
    print("\n".join(f"FAIL  {f}" for f in fails))
    print(f"efe/: {len(objs)} paths; sim_modes/: {n_modes} folders; DIGEST: {n_dig} folders; {len(fails)} failures"
          + (", checked against Embodied First Exam" if a.core or a.core_fetch else ""))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
