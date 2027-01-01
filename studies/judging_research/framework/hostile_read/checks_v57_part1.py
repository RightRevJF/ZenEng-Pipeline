"""Judging research, 1 Jan 2027, 18:17 pass: v57 Part 1 (fixes 988, 989) read as a hostile reader.
Runs the maintainer's committed DRAFT script reports/make_luthier_v57_from_v56.py (branch luthier-v8-stage1) READ-ONLY, on a copy
in a scratch folder, and compares every paragraph and table cell of v56 with the draft. Nothing is written into the repo but this
script's printed output (checks_v57_part1.out.txt).

FORECASTS, committed and pushed before the first run:
  P1  the draft script runs and reports 27 places changed; the paper's text units that differ number 27 or fewer (a cell seen twice
      as two copies of Table Z counts as two).
  P2  each of formulas' six "to look at" places is in v56 as formulas quotes it, and is unchanged in the draft.
  P3  the sentence "Optimal rhythmic-motor entrainment occurs at 100–133 BPM." stands unchanged at the head of Window 6's new text.
  P4  the draft says the 36 patterns of Witek's set were "taken from real" records or music in at least two places
      (the outside finding: 34 transcribed from real funk tracks and 2 from GarageBand templates).
  P5  the word "cardiac" survives in the draft in at least 3 text units.
  P6  "inverted U" / "inverted-U" survives in the draft, with no word of doubt in the same unit, in at least 2 units beyond the six.
  P7  Window 33's figure "35–43%" stands in the draft with no mention in the same unit of the 2024 reanalysis's 7 in 100.
Usage: python3 checks_v57_part1.py <luthier-v8-stage1 worktree> <scratch dir>
"""
import os, re, shutil, subprocess, sys
from docx import Document

lv8, scratch = sys.argv[1], sys.argv[2]
os.makedirs(scratch, exist_ok=True)
shutil.copy(os.path.join(lv8, "reports", "Luthier_v56.docx"), os.path.join(scratch, "Luthier_v56.docx"))
shutil.copy(os.path.join(lv8, "reports", "make_luthier_v57_from_v56.py"), os.path.join(scratch, "make.py"))
r = subprocess.run([sys.executable, "make.py"], cwd=scratch, capture_output=True, text=True)
print("== the draft script's own report"); print(r.stdout.strip()); print(r.stderr.strip()[-800:])


def units(path):
    d = Document(path); out = [p.text for p in d.paragraphs]; seen = set()
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                if c._tc in seen: continue
                seen.add(c._tc); out.append(c.text)
    return out


a, b = units(os.path.join(scratch, "Luthier_v56.docx")), units(os.path.join(scratch, "Luthier_v57_draft.docx"))
print(f"\n== units: v56 {len(a)}, draft {len(b)}")
diff = [(i, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y]
print(f"P1: units that differ = {len(diff)} (script says {re.search(r'(\d+) places', r.stdout).group(1) if re.search(r'(\d+) places', r.stdout) else '?'})")
print("\n== every changed unit, the new text (for reading against the outside findings)")
for i, x, y in diff: print(f"\n[{i}] NEW: {y}")

LOOK = {"Window 3's design line": "Phrase lengths of 5–8 seconds at performance tempo optimize cardiac synchronization",
        "Module 0, the body question": "Cardiac sync territory",
        "Clayton's reference row": "Basis for synchronization channel design spec",
        "row 96, Thayer and Siegle": "Slow-tempo music reliably produces parasympathetic dominance",
        "Window 67": "said to replicate across cultures",
        "Window 119": "found the wish to move highest at middling syncopation"}
print("\n== P2: formulas' six places to look at")
for k, s in LOOK.items():
    ia = [i for i, x in enumerate(a) if s in x]; ib = [i for i, x in enumerate(b) if s in x]
    print(f"  {k}: in v56 units {ia}; in draft units {ib}; unchanged: {all(a[i] == b[i] for i in ia) if ia else 'n/a'}")
    for i in ia[:2]: print(f"     v56 text: {a[i][:700]}")
ad = [i for i, x in enumerate(b) if "Window 47: inverted U" in x]
print(f"  Table AD ('Window 47: inverted U'): draft units {ad}")
for i in ad[:2]: print(f"     {b[i][:400]}")

print("\n== P3")
w6 = [y for _, _, y in diff if y.startswith("Optimal rhythmic-motor entrainment occurs at 100–133 BPM.")]
print("  Window 6's new text begins with the motor sentence unchanged:", bool(w6)); [print("   ", y[:900]) for y in w6]
print("\n== P4: '36 ... taken from real'")
p4 = [i for i, y in enumerate(b) if re.search(r"36 (breaks |patterns )?taken from real", y)]
print(f"  units {p4}"); [print("   ", re.search(r".{0,120}36 (breaks |patterns )?taken from real.{0,60}", b[i]).group(0)) for i in p4]
print("\n== P5: 'cardiac' left in the draft")
p5 = [i for i, y in enumerate(b) if re.search(r"[Cc]ardiac", y)]
print(f"  {len(p5)} units"); [print(f"   [{i}]", re.search(r".{0,140}[Cc]ardiac.{0,100}", b[i]).group(0)) for i in p5]
print("\n== P6: 'inverted U' with no doubt word in the same unit")
DOUBT = re.compile(r"contested|not confirmed|fix 989|some laboratory|in that set|in their set|a count", re.I)
p6 = [i for i, y in enumerate(b) if re.search(r"inverted[- ]U", y) and not DOUBT.search(y)]
print(f"  {len(p6)} units"); [print(f"   [{i}]", re.search(r".{0,160}inverted[- ]U.{0,120}", b[i]).group(0)) for i in p6]
print("\n== P7: 35–43%")
p7 = [i for i, y in enumerate(b) if "35–43" in y]
for i in p7: print(f"   [{i}] mentions 7 in 100 / .070 / reanalysis:", bool(re.search(r"7 in 100|\.070|7%|reanaly|second analysis", b[i])), "|", re.search(r".{0,160}35–43.{0,160}", b[i]).group(0))
