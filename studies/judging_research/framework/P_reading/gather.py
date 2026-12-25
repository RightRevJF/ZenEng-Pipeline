"""Gather the four objects of the reading onto judging-research, byte for byte, from the commits each window names.
Judging research, 25 Dec 2026 (18:17 pass), under rule 21 of coord/ORDER_the_reading.md. RUNS ON NO INSTRUMENT.

Why: read_instruments.py's and read_join.py's guards refuse a module, an EXPECTATIONS, CONSTANTS or CONFORMS file that is
not committed, unmodified and pushed on judging-research. The windows' files live on their own branches. So, at the hour
of the reading, this script copies them here, keeping each window's own layout (so that every wrapper's relative imports
resolve exactly as on its own branch), writes GATHERED.md (every file, its source branch, commit and sha256), and checks:
  G1 every named commit is on its window's pushed branch (an ancestor of origin/<branch>)
  G2 each CONFORMS_<name>.txt names the sha256 of the wrapper gathered, and says "conforms"
  G3 each EXPECTATIONS_<name>.md exists and has no BLANK
  G4 each wrapper still passes conform.py C1 to C5 in a throwaway copy of the gathered tree (conform.py's own twelve
     made-up songs; nothing of the instruments; the gathered CONFORMS file is not touched)
  G5 the call shapes read_instruments.py uses, on conform.py's twelve songs only: STATE(first four lines) returns a
     tuple; CLOSE(song, t) for t = 1.. returns a finite number; MEMORY_LINES an int. Pass or fail only; no value shown.
Then the gathered files are committed and pushed by hand ("Judging research framework reading: gathered ..."), and only
then are read_instruments.py and read_join.py run, in the order of READING_ORDER.md.

    python3 gather.py --into <dir> [--at "2026-12-26 07:30 -0500"] [formulas=<commit>] [research-vectors=<commit>] [main=<commit>]
        <dir> is a judging-research worktree (to gather for the reading) or a scratch copy (a dry run).
        A commit not named is the last commit on origin/<branch> at or before --at (rule 20: committed by 07:30 and then
        not changed), or its tip if --at is not given. Any gathered file that differs at the branch's tip is listed in
        GATHERED.md as changed after the hour; the pinned copy is the one read, and the change is reported.
"""
import sys, os, subprocess, hashlib, shutil, tempfile, datetime, json

HERE = os.path.dirname(os.path.abspath(__file__))
FW = "studies/judging_research/framework"
PI = f"{FW}/P_proof_instruments"
# (branch, path on that branch, path in the reading tree); a path ending in / is a whole folder
SOURCES = [
    ("formulas", "reports/formulas/ideas/", "reports/formulas/ideas/"),
    ("formulas", f"{PI}/CONFORMS_formulas.txt", f"{PI}/CONFORMS_formulas.txt"),
    ("formulas", f"{PI}/CONSTANTS_formulas.json", f"{PI}/CONSTANTS_formulas.json"),
    ("formulas", f"{PI}/EXPECTATIONS_formulas.md", f"{PI}/EXPECTATIONS_formulas.md"),
    ("research-vectors", "ideas/", "ideas/"),
    *[("research-vectors", f"{PI}/{k}_{n}.{e}", f"{PI}/{k}_{n}.{e}")
      for n in ("research_vectors", "joined") for k, e in (("CONFORMS", "txt"), ("CONSTANTS", "json"), ("EXPECTATIONS", "md"))],
    ("main", "studies/math_checks_test_songs/ideas/", "studies/math_checks_test_songs/ideas/"),
    ("main", "studies/math_checks_test_songs/wrapper/", "studies/math_checks_test_songs/wrapper/"),
    *[("main", f"studies/math_checks_test_songs/wrapper/{k}_test_songs.{e}", f"{PI}/{k}_test_songs.{e}")
      for k, e in (("CONFORMS", "txt"), ("CONSTANTS", "json"), ("EXPECTATIONS", "md"))],
]
WRAPPERS = {"formulas": "reports/formulas/ideas/wrapper_formulas.py",
            "research_vectors": "ideas/wrapper_research_vectors.py",
            "test_songs": "studies/math_checks_test_songs/wrapper/test_songs.py",
            "joined": "ideas/wrapper_joined.py"}

TOP = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=HERE, capture_output=True, text=True).stdout.strip()
def git(*a, check=True):
    r = subprocess.run(["git", *a], cwd=TOP, capture_output=True)
    if check and r.returncode: sys.exit(f"git {' '.join(a)} failed: {r.stderr.decode()[-300:]}")
    return r

def files_at(commit, path):
    if path.endswith("/"):
        out = git("ls-tree", "-r", "--name-only", commit, "--", path).stdout.decode().split("\n")
        return [p for p in out if p]
    return [path]

def gather(into, pins, at=None):
    git("fetch", "-q", "origin", *sorted({b for b, _, _ in SOURCES}))
    commits, fails, rows = {}, [], []
    for b in sorted({b for b, _, _ in SOURCES}):
        c = pins.get(b) or (git("rev-list", "-1", f"--before={at}", f"origin/{b}").stdout.decode().strip() if at
                            else git("rev-parse", f"origin/{b}").stdout.decode().strip())
        c = git("rev-parse", c).stdout.decode().strip()
        if git("merge-base", "--is-ancestor", c, f"origin/{b}", check=False).returncode:
            fails.append(f"G1: {c[:10]} is not on origin/{b}")
        commits[b] = c
    for b, src, dst in SOURCES:
        if src.endswith("/"):                      # a whole folder: the folder in the tree becomes exactly the window's
            shutil.rmtree(os.path.join(into, dst), ignore_errors=True)
        for p in files_at(commits[b], src):
            data = git("show", f"{commits[b]}:{p}").stdout
            q = os.path.join(into, dst + p[len(src):] if src.endswith("/") else dst)
            os.makedirs(os.path.dirname(q), exist_ok=True); open(q, "wb").write(data)
            tip = git("show", f"origin/{b}:{p}", check=False)
            later = "" if tip.returncode == 0 and tip.stdout == data else "changed or gone at the tip; the pinned copy is used"
            rows.append((os.path.relpath(q, into), b, commits[b][:10], hashlib.sha256(data).hexdigest(), later))
    for name, w in WRAPPERS.items():
        wp = os.path.join(into, w); cf = os.path.join(into, PI, f"CONFORMS_{name}.txt")
        ex = os.path.join(into, PI, f"EXPECTATIONS_{name}.md")
        if not os.path.exists(wp): fails.append(f"G2: {name}: no wrapper at {w}"); continue
        sha = hashlib.sha256(open(wp, "rb").read()).hexdigest()
        if not os.path.exists(cf) or open(cf).read().split()[:2] != [sha, "conforms"]:
            fails.append(f"G2: {name}: CONFORMS does not name the gathered wrapper's sha256 {sha[:12]}")
        if not os.path.exists(ex): fails.append(f"G3: {name}: no EXPECTATIONS file")
        elif "BLANK" in "\n".join(open(ex).read().split("\n")[1:]):   # the title line may say "every BLANK filled"
            fails.append(f"G3: {name}: EXPECTATIONS still has BLANK")
    fails += recheck(into)
    with open(os.path.join(into, FW, "P_reading", "GATHERED.md"), "w") as f:
        f.write(f"# Gathered for the reading ({datetime.datetime.now().astimezone().isoformat(timespec='minutes')})\n\n")
        f.write("Written by gather.py. Each file is a byte-for-byte copy from its window's branch at the commit named.\n\n")
        f.write("| Branch | Commit |\n|---|---|\n" + "".join(f"| {b} | {c} |\n" for b, c in sorted(commits.items())))
        f.write("\n**Checks G1 to G5:** " + ("all pass." if not fails else "FAILED:\n" + "".join(f"- {x}\n" for x in fails)) + "\n")
        f.write(f"\nPinned at: {at or 'the tips at the time of the run'}. Files changed on their branch after the pin: "
                f"{sum(1 for x in rows if x[4])}.\n")
        f.write("\n| File | Branch | Commit | sha256 | After the pin |\n|---|---|---|---|---|\n" + "".join(f"| {r} | {b} | {c} | {h[:16]} | {l} |\n" for r, b, c, h, l in rows))
    return commits, fails, rows

def recheck(into):
    """G4 and G5 in a throwaway copy, so that conform.py's write of CONFORMS touches nothing gathered"""
    fails = []
    tmp = tempfile.mkdtemp(dir=os.environ.get("TMPDIR"))
    try:
        for top in ("ideas", "reports", "studies"):
            if os.path.exists(os.path.join(into, top)): shutil.copytree(os.path.join(into, top), os.path.join(tmp, top))
        conform = os.path.join(tmp, FW, "P5_parting", "conform.py")
        for name, w in WRAPPERS.items():
            r = subprocess.run([sys.executable, conform, name, os.path.join(tmp, w)], capture_output=True, text=True, cwd=tmp)
            if r.returncode or "conforms" not in r.stdout.split("\n")[0]:
                fails.append(f"G4: {name}: " + (r.stdout.strip().replace("\n", " | ") or r.stderr.strip()[-300:]))
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "--shapes", name, os.path.join(tmp, w),
                                os.path.join(tmp, FW)], capture_output=True, text=True, cwd=tmp)
            if r.returncode or r.stdout.strip() != "shapes pass": fails.append(f"G5: {name}: " + (r.stdout.strip() or r.stderr.strip()[-300:]))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return fails

def shapes(name, path, fw):
    import math, importlib.util
    sys.path.insert(0, os.path.join(fw, "P5_parting")); sys.path.insert(0, os.path.join(fw, "P_join_interface"))
    import conform as CF
    sys.path.insert(0, os.path.dirname(path))
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    bad = []
    if hasattr(m, "MEMORY_LINES") and not isinstance(m.MEMORY_LINES, int): bad.append("MEMORY_LINES is not an int")
    for s in CF.conformance_songs():
        L = [ln for sec in s["sections"] for ln in sec["lines"]]
        try:
            if hasattr(m, "STATE") and not isinstance(m.STATE(L[:4]), tuple): bad.append("STATE is not a tuple")
            if hasattr(m, "CLOSE"):
                for t in range(1, len(L)):
                    v = m.CLOSE(s, t)
                    if not (isinstance(v, (int, float)) and math.isfinite(v)): bad.append("CLOSE is not a finite number"); break
        except Exception as e:
            bad.append(f"raised {type(e).__name__}")
    print("shapes pass" if not bad else "shapes fail: " + "; ".join(sorted(set(bad))))

if __name__ == "__main__":
    if sys.argv[1:2] == ["--shapes"]: shapes(*sys.argv[2:5]); sys.exit()
    a = sys.argv[1:]
    if a[:1] != ["--into"] or len(a) < 2: sys.exit(__doc__)
    into = os.path.abspath(a[1]); rest = a[2:]; at = None
    if rest[:1] == ["--at"]: at, rest = rest[1], rest[2:]
    pins = dict(x.split("=", 1) for x in rest)
    commits, fails, rows = gather(into, pins, at)
    print(f"gathered {len(rows)} files from", {b: c[:10] for b, c in commits.items()})
    print("changed after the pin:", [r for r, *_, l in rows if l] or "none")
    print("G1 to G5: all pass" if not fails else "FAILED:\n  " + "\n  ".join(fails))
    sys.exit(1 if fails else 0)
