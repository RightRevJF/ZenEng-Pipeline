"""Research vectors, 25 Dec: the two systems as one command, not in series by hand. Each of my made-up songs enters as
ONE stream of notes and silences; my listener finds the line ends (long note, silence, return: the_return.cut_with_return);
those cuts, with the lengths and silences, are handed at once to formulas' read_lines.py (copied READ-ONLY from
origin/formulas to /tmp); its readings are printed beside mine. A join, not a judgement. Made-up songs only."""
import os, subprocess, io, contextlib
R = os.path.dirname(os.path.abspath(__file__)); D = "/tmp/rv_fm_lines"; os.makedirs(D, exist_ok=True)
for f in subprocess.run(["git", "-C", R, "ls-tree", "-r", "--full-tree", "--name-only", "origin/formulas", "reports/formulas/ideas/"],
                        capture_output=True, text=True, check=True).stdout.split():
    if f.endswith(".py"):
        open(os.path.join(D, os.path.basename(f)), "w").write(subprocess.run(["git", "-C", R, "show", f"origin/formulas:{f}"], capture_output=True, text=True, check=True).stdout)
from one_page_check import song1, song2, song3a, song4
from online_signs import song5
from found_lines import flatten
from the_return import cut_with_return
from the_ear_check import ear
def as_read_lines(lines):
    fmt = lambda d: ("%g" % d)
    return " | ".join(" ".join(f"{p}" if d == 1 else f"{p}:{fmt(d)}" for d, p in ln) + (f" ~{fmt(r)}" if r else "") for ln, r in lines)
for name, s in (("song 1", song1), ("song 2", song2), ("song 4", song4), ("song 5", song5)):
    lines, why = cut_with_return(flatten(s))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): ear(lines, name)
    mine = "; ".join(l.strip() for l in buf.getvalue().splitlines() if "rest r" in l or "rest taught before" in l)
    arg = as_read_lines(lines)
    res = subprocess.run(["python3", "read_lines.py", arg, "--range", "8", "--moves"], cwd=D, capture_output=True, text=True, timeout=600)
    theirs = [l for l in res.stdout.splitlines() if "REST" in l or "LEDGER" in l][:2]
    print(f"==== {name}: {len(lines)} lines found by my listener ({', '.join(sorted(set(why)))}), handed across as: {arg}")
    print(f"   mine: {mine}")
    for l in theirs: print(f"   formulas' read_lines: {l.strip()}")
    if res.returncode: print("   read_lines error:", res.stderr.strip().splitlines()[-1])
