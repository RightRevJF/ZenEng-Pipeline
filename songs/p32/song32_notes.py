"""Writes songs/p32/song32_notes.json: song 32's sung notes as data (section, line from 1, syllable, on, dur, midi), as far as the repo
holds them. Song 32's frozen melody (melody_final.pkl, 9 Nov) was never committed and cannot be rebuilt (its search now freezes another
order), so only the lines whose notes are written in the p32 scripts are exact: the designed lines (melody_p32.py) and the two hand
edits (finalize_p32.py). Line starts and syllables come from melody_p32.SECS, whose form has not changed. For every other line the
songbook's own description is given, marked "described" (not notes). Times in eighths (6/8 bar = 6), absolute from the song's start."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, "/home/claude/carol", "/home/claude/pop"]
import melody_p32 as M
MAJ = {5: 6, 0: 1, 10: 11}
def to_major(p): return p + 1 if p % 12 in MAJ else p
R14 = [(-1, 1, 67), (0, 2, 69), (2, 1, 72), (3, 2, 74), (5, 1, 69), (6, 4, 69)]          # finalize_p32.py edit 1, refrains 1-2 line 4
EXACT = {("Verse 1", 0): (M.SEED_V1, "designed: the seed"), ("Verse 2", 0): (M.SEED8, "designed: the seed"), ("Verse 3", 0): (M.SEED8, "designed: the seed"),
         ("Refrain 1", 0): (M.TITLE_CELL, "designed: the title cell"), ("Refrain 1", 3): (R14, "hand edit (finalize_p32.py 1)"),
         ("Refrain 2", 0): (M.TITLE_CELL, "designed: the title cell"), ("Refrain 2", 3): (R14, "hand edit (finalize_p32.py 1); the last note's length as the pick had it, not recorded"),
         ("The Name", 3): (M.MARY, "designed: MARY"), ("Verse 4", 0): (M.GOD, "designed"), ("Verse 4", 1): (M.V4L2, "designed"), ("Verse 4", 2): (M.V4L3, "designed"),
         ("Verse 4", 3): (M.V4L4, "designed"), ("Refrain 3", 0): ([(o, d, to_major(p)) for o, d, p in M.TITLE_CELL], "designed: the cell in D major"),
         ("Refrain 3", 2): (M.EARTH, "designed: EARTH"), ("Refrain 3", 4): (M.LAST5, "designed: the cell, a bar's silence, and he WAS")}
SB = {}; sec = None
for l in open(f"{H}/songbook.md"):
    l = l.rstrip("\n")
    if l.startswith("## "): sec = l[3:].split(" (")[0].strip()
    if sec and l.startswith("- **Melody:**"): SB.setdefault(sec, []).append(l[len("- **Melody:**"):].strip())
out = dict(song="I Took Him for the Gardener", unit="eighth (6/8 bar = 6)", source=__doc__.split("\n")[0], lines=[], missing=[])
for s in M.SINGS:
    for i, ln in enumerate(M.SECS[s]):
        row = dict(section=s, line=i + 1, words=ln["line"], line_start=ln["at"])
        if (s, i) in EXACT:
            cell, why = EXACT[(s, i)]; assert len(cell) == len(ln["syl"]), (s, i)
            row.update(kind="exact", why=why, notes=[dict(syllable=k + 1, text=x[0], on=ln["at"] + o, dur=(None if (s, i) == ("Refrain 2", 3) and k == len(cell) - 1 else d), midi=p)
                                                      for k, ((o, d, p), x) in enumerate(zip(cell, ln["syl"]))])
        else:
            row.update(kind="described", songbook=SB.get(s, ["(no description)"])); out["missing"].append(f"{s} line {i + 1}")
        out["lines"].append(row)
out["counts"] = dict(lines=len(out["lines"]), exact=sum(r["kind"] == "exact" for r in out["lines"]), notes_exact=sum(len(r.get("notes", [])) for r in out["lines"]))
json.dump(out, open(f"{H}/song32_notes.json", "w"), indent=1, ensure_ascii=False)
print(out["counts"], "missing:", len(out["missing"]))
