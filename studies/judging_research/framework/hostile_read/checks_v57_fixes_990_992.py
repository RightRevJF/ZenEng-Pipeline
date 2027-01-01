"""Judging research, 1 Jan 2027, 18:17 pass: v57 fixes 990 (the pick's lines_made / lines_of), 991 and 992 (intake) read as a hostile reader.
Runs the engine's committed code READ-ONLY from two worktrees: BEFORE = cf1d4c56^ (ae6e205d, before fix 990) and AFTER = cd2f2d9c
(luthier-v8-stage1 as read at this pass). Lyrics 78 and 79 are copied to a scratch folder; nothing is written into any repo.

FORECASTS, committed and pushed before the first run:
  Q1  for each lyric, built 200 builds, K 4, the same seed: AFTER with no intake fields gives every melody note identical to BEFORE,
      and the whole record identical apart from melody.lines_made, melody.lines_of and intake (survivors, deaths, stats included).
  Q2  AFTER with every intake field filled gives the same as AFTER blank, apart from the intake field.
  Q3  every line named in lines_of is made "copy", "again" or "818 again"; no "818 rhythm" line has a source written, though the
      engine knows which line's rhythm it took (metre_engine.py line 873).
  Q4  a line's label is its last: a line that waited a kept rest (870) and then took 818's rhythm or line carries only the 818 label.
      (Forecast only if such a line occurs in these builds; otherwise reported "not met".)
  Q5  intake(), on made-up lyrics: (a) a sung_by key that names no section is dropped with no note; (b) sung_by {"verse": ...} also
      tags a section whose name holds no known kind (e.g. "Hook", "Middle 8"), since kind_of() falls back to "verse"; (c) a
      room_range given with no section for all or both is dropped with no note; (d) a turns_at naming no section or line
      ("Verse 9:99") is recorded as given with no note; (e) the record holds no definition of one, all, both; (f) a room_range
      given high-first is recorded as given.
Usage: python3 checks_v57_fixes_990_992.py <before worktree> <after worktree> <scratch dir>
"""
import copy, importlib.util, json, os, shutil, subprocess, sys

before, after, scratch = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(scratch, exist_ok=True)
LYR = {"78": "songs/p88/lyric78.json", "79": "songs/p89/lyric79.json"}


def build(tree, L, tag):
    p = os.path.join(scratch, f"{tag}.json"); json.dump(L, open(p, "w"), indent=1)
    r = subprocess.run([sys.executable, os.path.join(tree, "lib", "luthier", "song_from_lyric.py"), p, "200", "4"], capture_output=True, text=True, cwd=tree)
    if r.returncode: print(tag, "FAILED", r.stdout[-500:], r.stderr[-1500:]); return None
    return json.load(open(p.replace(".json", "") + ".song.json"))


def strip(rec):
    r = copy.deepcopy(rec); r.pop("intake", None); r["melody"].pop("lines_made", None); r["melody"].pop("lines_of", None); return r


def where_differs(x, y, path=""):
    if type(x) != type(y): return [path]
    if isinstance(x, dict):
        out = []
        for k in sorted(set(x) | set(y), key=str):
            if k not in x or k not in y: out.append(f"{path}.{k} (only one side)")
            else: out += where_differs(x[k], y[k], f"{path}.{k}")
        return out
    if isinstance(x, list):
        if len(x) != len(y): return [f"{path} (length {len(x)} vs {len(y)})"]
        out = []
        for i, (u, v) in enumerate(zip(x, y)): out += where_differs(u, v, f"{path}[{i}]")
        return out[:5]
    return [] if x == y else [path]


FILL = dict(sung_by={"chorus": "all", "verse": "one"}, room_range=[55, 72], says="An old man's last fiddle is played at his wake.", turns_at="Verse 3:2")
for k, rel in LYR.items():
    L = json.load(open(os.path.join(after, rel)))
    b0 = build(before, L, f"L{k}_before"); a0 = build(after, L, f"L{k}_after_blank")
    Lf = dict(L, **FILL); a1 = build(after, Lf, f"L{k}_after_filled")
    if not (b0 and a0 and a1): continue
    same_notes = b0["melody"]["notes"] == a0["melody"]["notes"]
    d01 = where_differs(strip(b0), strip(a0)); d11 = where_differs(strip(a0), strip(a1))
    print(f"\n== lyric {k}: Q1 notes identical BEFORE vs AFTER blank: {same_notes}; record differs at {d01 or 'nowhere'} (beyond the three new fields)")
    print(f"   Q2 AFTER blank vs filled: notes identical {a0['melody']['notes'] == a1['melody']['notes']}; record differs at {d11 or 'nowhere'}")
    print(f"   survivors {a0['melody']['survivors']} of {a0['melody']['made']}; intake filled = {json.dumps(a1.get('intake'))}")
    lm, lo = a0["melody"].get("lines_made") or {}, a0["melody"].get("lines_of") or {}
    from collections import Counter
    print(f"   lines_made: {dict(Counter(lm.values()))}; lines_of: {lo}")
    print(f"   Q3 labels of lines with a source: {sorted(set(lm[x] for x in lo))}; '818 rhythm' lines: {[x for x, v in lm.items() if v == '818 rhythm']} with a source: {[x for x, v in lm.items() if v == '818 rhythm' and x in lo]}")
    st = a0["melody"].get("stats") or {}
    print(f"   Q4 builds' stats: 870 waits {st.get('870: a line waits a kept rest', 0)}, 818 rhythm {st.get(chr(56)+'18: a line takes an earlier line' + chr(39) + 's rhythm', 0)}, 818 again {st.get('818: a line sings an earlier line of its section again', 0)} (over all builds, not the pick)")
    notes_of = {}
    for n in a0["melody"]["notes"]:
        if "of" in n: notes_of[f"{n['sec']}:{n['line']}"] = n["of"]
    print(f"   notes' own 'of' (older field) agrees with lines_of: {all(lo.get(x) == v for x, v in notes_of.items()) and set(notes_of) == set(lo)}")

print("\n== Q5: intake() on made-up lyrics (AFTER)")
spec = importlib.util.spec_from_file_location("sfl", os.path.join(after, "lib", "luthier", "song_from_lyric.py"))
sys.path.insert(0, os.path.join(after, "lib", "luthier")); sfl = importlib.util.module_from_spec(spec); spec.loader.exec_module(sfl)
S = [["Verse 1", []], ["Hook", []], ["Middle 8", []], ["Chorus", []]]
cases = {"a typo key": dict(sections=S, sung_by={"Chrous": "all"}),
         "verse key, odd names": dict(sections=S, sung_by={"verse": "one"}),
         "range, nobody for all": dict(sections=S, sung_by={"chorus": "one"}, room_range=[55, 72]),
         "range, no sung_by": dict(sections=S, room_range=[55, 72]),
         "turn at no line": dict(sections=S, turns_at="Verse 9:99"),
         "range high first": dict(sections=S, sung_by={"chorus": "all"}, room_range=[74, 55])}
for k, L in cases.items(): print(f"  {k}: {json.dumps(sfl.intake(L))}")
