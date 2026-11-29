"""749.288's test: song 32's design (songs/p32/design.json) given to lib/luthier/parts.py, on song 32's melody, against
build_p32.py's own parts on the same melody (songs/p32/song_record.pkl, rebuilt by melody_p32.py 500 at its seed, the top pick,
then build_p32.py). The adapter below turns song 32's record into the engine's record shape; it is the test's, not the engine's.
Reads the marks of studies/production/PREDICTION_288_design_where_parts.md and prints them; writes test_288.json."""
import pickle, json, sys, os, collections
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(H, "..", ".."))
sys.path[:0] = [os.path.join(ROOT, "lib", "luthier"), H, "/home/claude/carol", "/home/claude/pop"]
import design as D, parts as PW
REF = pickle.load(open(f"{H}/song_record.pkl", "rb")); DES = json.load(open(f"{H}/design.json"))
import melody_p32 as M
KIND = {"Intro": "intro", "Interlude": "instrumental", "Coda": "coda", "The Name": "bridge"}
form = [[s, KIND.get(s, "refrain" if s.startswith("Refrain") else "verse"), nb] for s, nb, b0, met in REF["plan"]]
notes = []; prev_word = None
lines = collections.OrderedDict()
for n in REF["lead"]: lines.setdefault((n["sec"], n["line"]), []).append(n)
for (s, li), ns in lines.items():
    words = []                                                   # song 32's syllables carry their whole word: a new word where it changes
    for n in ns:
        if not words or n["syl"][0] != words[-1][0]["syl"][0]: words.append([n])
        else: words[-1].append(n)
    for w in words:
        text = w[0]["syl"][0]
        for i, n in enumerate(w): notes.append(dict(on=n["on"], dur=n["dur"], midi=n["midi"], sec=s, line=li, text=text, stress=bool(n["syl"][2]), word_start=i == 0))
rec = dict(form=form, bar=6, melody=dict(notes=notes), line_starts={s: [ln["at"] for ln in M.SECS[s]] for s in M.SECS}, bar_chords=[b["implied"] for b in REF["bars"]])
assert sum(f[2] for f in form) == len(REF["bars"])
# mark 4: every position resolves, every job honoured
pos_ok = True; bad = []
def walk(x):
    global pos_ok
    if isinstance(x, dict):
        for k_, v_ in x.items():
            if k_ in ("at", "from", "between") and isinstance(v_, dict) and "section" in v_:
                try: D.where(v_, rec)
                except D.DesignError as e: pos_ok = False; bad.append(str(e))
            walk(v_)
    elif isinstance(x, list):
        for y in x: walk(y)
walk(DES)
for k_ in ("summit",):
    try: D.where(DES[k_], rec)
    except D.DesignError as e: pos_ok = False; bad.append(str(e))
for a in DES["aimed"]:
    try: D.where(a, rec)
    except D.DesignError as e: pos_ok = False; bad.append(str(e))
parts, honoured = PW.write(rec, DES)
njobs = sum(len(p["jobs"]) for p in DES["players"])
MAP = {"piano": "pno", "cello": "cello", "strings": "strings"}
out = dict(rebuild=dict(order="3952c8b096ff (9 Nov: c0bfe2d3ef48; the libraries have changed since, so 9 Nov's melody cannot be rebuilt)", pick="536ccf8641d1"), parts={})
def key(e): return (e["on"], e["dur"], tuple(sorted(e["p"])))
for nm_, rk in MAP.items():
    mine = parts.get(nm_, []); ref = REF[rk]
    bm = sorted({e["on"] // 6 for e in mine}); br = sorted({e["on"] // 6 for e in ref})
    sm, sr = collections.Counter(map(key, mine)), collections.Counter(map(key, ref))
    same = sum((sm & sr).values())
    out["parts"][nm_] = dict(bars_same=bm == br, bars_only_mine=sorted(set(bm) - set(br)), bars_only_ref=sorted(set(br) - set(bm)),
                             notes_mine=len(mine), notes_ref=len(ref), notes_equal=same, share_equal=round(same / max(1, len(ref)), 3),
                             only_mine=sorted(sm - sr)[:12], only_ref=sorted(sr - sm)[:12])
# mark 2: exact for the cello's answers, the interlude, the coda cell
def sel(lst, pred): return sorted(key(e) for e in lst if pred(e))
exact = {"cello answers": sel(parts["cello"], lambda e: e["job"] == "answer") == sel(REF["cello"], lambda e: e["art"] == "answer"),
         "cello interlude (DAWN raised)": sel(parts["cello"], lambda e: e["job"] == "sing") == sel(REF["cello"], lambda e: e["art"] == "interlude"),
         "piano coda cell": sel(parts["piano"], lambda e: e["job"] == "state_cell") == sel(REF["pno"], lambda e: e["art"] == "coda")}
nc = REF["nc_bar"] // 6; hush = REF["hush_bar"] // 6
m3 = (not any(e["on"] // 6 == nc for p in parts.values() for e in p)) and all(not any(e["on"] // 6 == hush for e in parts[x]) for x in ("piano", "cello")) and any(e["on"] // 6 == hush for e in parts["strings"])
marks = {"1 the same jobs in the same bars (piano, cello, strings)": all(v["bars_same"] for v in out["parts"].values()),
         "2 note for note: answers, interlude, coda cell": all(exact.values()),
         "3 nothing in the 'said my name' bar; only strings in refrain 3 line 5 bar 3": m3,
         "4 every position resolves; every job honoured": pos_ok and len(honoured) == njobs}
out.update(exact=exact, marks=marks, honoured=[(a, b, c) for a, b, c in honoured], positions_bad=bad, jobs=njobs)
json.dump(out, open(f"{H}/test_288.json", "w"), indent=1, default=str)
for k_, v_ in marks.items(): print(("MET   " if v_ else "MISSED") + " " + k_)
for k_, v_ in exact.items(): print("   exact:", k_, v_)
for nm_, v in out["parts"].items(): print(f"   {nm_}: bars same {v['bars_same']} (only mine {v['bars_only_mine'][:8]}, only ref {v['bars_only_ref'][:8]}); notes equal {v['notes_equal']}/{v['notes_ref']} ({v['share_equal']}); mine {v['notes_mine']}")
