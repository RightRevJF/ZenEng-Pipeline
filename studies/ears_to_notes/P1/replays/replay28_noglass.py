"""replay28_noglass.py: song 28's second set-aside search, tried. Copies songs/p28 to a scratch folder, removes the refit's GLASS guard
(the fix the test report names: "the refit now never borrows from the source's held last note"), runs 500, and reads each living build's
GLASS (chorus line 1's held last note) in every chorus. The kept run reproduces the report (500 built, 801 attempts, 256 living, dede2d3b460a).

    python3 replay28_noglass.py /tmp/p1/p28work      (the copy must exist, with its paths pointed at itself)

Result, 10 Dec 2026: 500 built, 910 attempts, 251 living, pick 7606ec4a72c2. Its GLASS is not cut to an eighth (4, 4, 2, 2 eighths), so the
second pick is NOT reproduced. The guard's effect is real: 5 of the guard-off run's top 60 cut GLASS to an eighth in a later chorus; none of the
kept run's top 60 do. The first search (before FOG was designed) cannot be tried: the script holds only the final code."""
import sys, os, subprocess, pickle
d = sys.argv[1]; src = open(os.path.join(d, "melody_p28.py")).read()
old = """        if i > 0:                                                        # never into the source's previous line's held last note (GLASS keeps its length)
            pl = [n for n in src_ns if n[4] == i - 1][-1]; pend = pl[0] + pl[1] - SECS[sec_src][i - 1]["at"]
            mpk = max(1, min(mpk, SECS[sec_src][i - 1]["n"] - pend - 1))
"""
assert src.count(old) == 1
open(os.path.join(d, "melody_p28_noglass.py"), "w").write(src.replace(old, "        pass\n").replace("melody_result.pkl", "melody_result_noglass.pkl"))
subprocess.run(["timeout", "590", "python3", "melody_p28_noglass.py", "500"], cwd=d, env=dict(os.environ, PYTHONHASHSEED="0"), check=True)
for f in ("melody_result.pkl", "melody_result_noglass.pkl"):
    R = pickle.load(open(os.path.join(d, f), "rb"))
    g = [{s: [n for n in c[s] if n[4] == 0][-1][1] for s in ("Chorus 1", "Chorus 2", "Chorus 3", "Chorus 4")} for c in R["alive"]]
    print(f, R["alive"][0]["fp"], g[0], "| top 60 with GLASS an eighth in a later chorus:", sum(min(x["Chorus 2"], x["Chorus 3"]) == 1 for x in g))
