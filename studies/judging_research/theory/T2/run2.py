"""run2.py: run 2 of T2a to T2c (RUNS.md): core_fixed.py in place of core.py, every test exactly as t2_run.py has it.

  python3 -I run2.py /home/claude/corp/mtc /home/claude/corp/t2/core_out2.jsonl.gz /home/claude/corp/t2/RESULT_raw2.json
Refuses unless PREDICTION.md, RUNS.md, t2_run.py, core_fixed.py and this file are committed, unmodified and pushed.
"""
import gzip, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import t2_run as T

T.guard()
for p in ("RUNS.md", "core_fixed.py", "run2.py"):
    if not T.pushed_clean(os.path.join(HERE, p)):
        raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: nothing read")
os.makedirs(os.path.dirname(sys.argv[2]), exist_ok=True)
subprocess.run([sys.executable, "-I", os.path.join(HERE, "core_fixed.py"), "run", sys.argv[1], sys.argv[2]], check=True)
fams = [json.loads(l) for l in gzip.open(sys.argv[2], "rt")]
w = [s["w"] for f in fams for d in f["draws"] for s in d["sites"]]
out = dict(rule="studies/judging_research/theory/T2/PREDICTION.md", run=2, code="core_fixed.py@" + T.git("rev-parse", "HEAD"),
           weight_class_shares={k: w.count(k) / len(w) for k in (0, 1, 2)})
print("weights", out["weight_class_shares"])
a = T.t2a(fams)
out["T2a"] = {k: v for k, v in a.items() if k != "families"}
out["T2a_families"] = [{k: (round(v, 4) if isinstance(v, float) else v) for k, v in o.items()} for o in a["families"]]
print("T2a", json.dumps(out["T2a"]), flush=True)
if a["verdict"] != "KILLED":
    b = T.t2b(fams); out["T2b"] = b; print("T2b", json.dumps(b), flush=True)
    if b["verdict"] != "KILLED":
        c = T.t2c(a["families"]); out["T2c"] = c; print("T2c", json.dumps(c), flush=True)
json.dump(out, open(sys.argv[3], "w"), indent=1)
