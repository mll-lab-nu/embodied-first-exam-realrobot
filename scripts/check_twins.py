#!/usr/bin/env python3
"""The check of the simulated twins (twins/README.md): every folder of tasks/ with a SOURCE file is a copy of a task
folder of Embodied First Exam, byte for byte.

  python3 scripts/check_twins.py                  every twin: its files (all but SOURCE) hash to the git tree id its
                                                  SOURCE records, compared by content, not by name; its folder name is
                                                  the source's with -realtime as -sim and -realtime-sim as -sim-practice
  python3 scripts/check_twins.py --core CLONE     also: that tree id is the source folder's at the recorded commit, in
                                                  a clone of Embodied First Exam that has the commit
  python3 scripts/check_twins.py --core-fetch     the same, from a blobless fetch of that commit from GitHub (network)

The tree id is git's own (`git rev-parse <commit>:<path>` in Embodied First Exam), computed here from the files: the
same id means the same files, names, contents and executable bits. Prints `FAIL <twin>: what`; exit code 1 when
anything fails. Standard library only (and git, for --core and --core-fetch)."""
import argparse, hashlib, os, stat, subprocess, sys, tempfile, tomllib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYS = ("repo", "commit", "path", "tree", "real_task", "version")
RENAME = (("-realtime-sim", "-sim-practice"), ("-realtime", "-sim"))   # core's mode suffix -> this repository's
JUNK = ("__pycache__", ".DS_Store")                    # never tracked here (.gitignore), so never part of a twin


def git_tree(top, skip=("SOURCE",)):
    """The git tree id of the folder TOP (its files; the top-level names in `skip` left out)."""
    def tree(d, top_level):
        ents = []
        for n in os.listdir(d):
            p = os.path.join(d, n)
            if (top_level and n in skip) or n in JUNK or n.endswith(".pyc"):
                continue
            if os.path.islink(p):
                raw = os.readlink(p).encode()
                ents.append((n, b"120000", hashlib.sha1(b"blob %d\0" % len(raw) + raw).digest()))
            elif os.path.isdir(p):
                sub = tree(p, False)
                if sub:
                    ents.append((n + "/", b"40000", sub))
            else:
                raw = open(p, "rb").read()
                mode = b"100755" if os.stat(p).st_mode & stat.S_IXUSR else b"100644"   # as git records it
                ents.append((n, mode, hashlib.sha1(b"blob %d\0" % len(raw) + raw).digest()))
        if not ents:
            return None
        body = b"".join(m + b" " + n.rstrip("/").encode() + b"\0" + h for n, m, h in sorted(ents, key=lambda e: e[0].encode()))
        return hashlib.sha1(b"tree %d\0" % len(body) + body).digest()
    t = tree(top, True)
    return t.hex() if t else None


def twins():
    base = os.path.join(ROOT, "tasks")
    for b in sorted(os.listdir(base)):
        bd = os.path.join(base, b)
        if os.path.isdir(bd):
            for t in sorted(os.listdir(bd)):
                if os.path.isfile(os.path.join(bd, t, "SOURCE")):
                    yield os.path.join(bd, t)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--core", help="a clone of Embodied First Exam that has the recorded commits")
    g.add_argument("--core-fetch", action="store_true", help="fetch the recorded commits from GitHub (trees only)")
    a = ap.parse_args()
    fails, n, srcs = [], 0, {}
    for t in twins():
        n += 1; name = os.path.basename(t); W = os.path.relpath(t, ROOT)
        try:
            s = tomllib.load(open(os.path.join(t, "SOURCE"), "rb"))
        except tomllib.TOMLDecodeError as e:
            fails.append(f"{W}: SOURCE is not TOML: {e}"); continue
        miss = [k for k in KEYS if not isinstance(s.get(k), str) or not s[k]]
        if miss:
            fails.append(f"{W}: SOURCE lacks {miss}"); continue
        src = os.path.basename(s["path"].rstrip("/"))
        want = next((src[: -len(a)] + b for a, b in RENAME if src.endswith(a)), None)
        if name != want:
            fails.append(f"{W}: the folder's name is not its source's ({src}) with -realtime as -sim, -realtime-sim as "
                         f"-sim-practice ({want})")
        if s["path"] != f"tasks/{os.path.basename(os.path.dirname(t))}/{src}":
            fails.append(f"{W}: SOURCE path {s['path']} is not in the same suite folder")
        got = git_tree(t)
        if got != s["tree"]:
            fails.append(f"{W}: its files (all but SOURCE) are not the source's: tree {got}, SOURCE has {s['tree']}")
        srcs.setdefault((s["repo"], s["commit"]), []).append((W, s["path"], s["tree"]))
    if a.core or a.core_fetch:
        for (repo, commit), items in srcs.items():
            with tempfile.TemporaryDirectory() as tmp:
                clone = a.core
                if a.core_fetch:
                    clone = tmp
                    subprocess.run(["git", "init", "-q", "--bare", tmp], check=True)
                    subprocess.run(["git", "-C", tmp, "fetch", "-q", "--depth", "1", "--filter=blob:none", repo, commit], check=True)
                for W, path, tree in items:
                    r = subprocess.run(["git", "-C", clone, "rev-parse", f"{commit}:{path}"], capture_output=True, text=True)
                    if r.returncode or r.stdout.strip() != tree:
                        fails.append(f"{W}: {path} at {commit[:12]} is tree {r.stdout.strip() or '(missing)'}, not {tree}")
    print("\n".join(f"FAIL  {f}" for f in fails))
    print(f"{n} twins: {len(fails)} failures" + (", checked against Embodied First Exam" if a.core or a.core_fetch else ""))
    sys.exit(1 if fails or not n else 0)


if __name__ == "__main__":
    main()
