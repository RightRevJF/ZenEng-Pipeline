"""check_design.py: a record read against its design, entry by entry, from the notes. Usage: check_design.py record.song.json design.json"""
import json, sys, os, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib", "luthier"))
import design_spec as DS
R = json.load(open(sys.argv[1])); D = json.load(open(sys.argv[2])); ns = R["melody"]["notes"]; S = R["spec"]; rows = []
L = collections.OrderedDict()
for n in ns: L.setdefault((n["sec"], n["line"]), []).append(n)
SY = {s: ls for s, _, ls in S["sung"]}; P = lambda sec, i: [n["midi"] for n in L[(sec, i)]]
def note(sec, line, word, nth=1): return L[(sec, line - 1)][DS.find([tuple(x) for x in SY[sec][line - 1]], word, nth)]
def row(name, ok, said): rows.append((name, bool(ok), said))
sm = D.get("summit")
if sm:
    top = max(n["midi"] for n in ns); at = [n for n in ns if n["midi"] == top]; n0 = note(sm["section"], sm["line"], sm["word"])
    row("summit: " + sm["word"], len(at) == 1 and at[0] is n0 and (not sm.get("pitch") or top == sm["pitch"]["midi"]), f"highest {top}, {len(at)} time(s), on {[(a['sec'], a['line'] + 1, a['text']) for a in at]}")
for a in D.get("aimed", []):
    for sec in [a["section"]] + ([a["also"]] if a.get("also") else []):
        n0 = note(sec, a["line"], a["word"], a.get("nth", 1)); row(f"aimed: {a['word']} ({sec})", n0["midi"] == a["lands"]["midi"], f"sings {n0['midi']}, asked {a['lands']['midi']}")
home = set(DS.scale(D["key"]["start"]))
for t in D["key"].get("turns", []):
    a = t["at"]; to = set(DS.scale(t["to"])); n0 = note(a["section"], a["line"], a["word"]); new = to - home; bar = R["bar"]
    flat = []; t_ = 0; start = {}
    for sec, nb in R["form"]: start[sec] = t_; t_ += nb
    def chord_at(n): 
        b = n["on"] // bar; sec = max((s for s in start if start[s] <= b), key=lambda s: start[s]); return set(DS.chord(R["chords"][sec][b - start[sec]]))
    early = [(n["sec"], n["line"] + 1, n["text"], n["midi"]) for n in ns if n["on"] < n0["on"] and n["midi"] % 12 in new and n["midi"] % 12 not in chord_at(n)]
    row("the turn: nothing of the new scale sung before " + a["word"], not early, f"{len(early)} early: {early[:4]}")
    late = [(n["sec"], n["line"] + 1, n["text"], n["midi"]) for n in ns if n["on"] >= n0["on"] and n["midi"] % 12 in (home - to) and n["midi"] % 12 not in chord_at(n)]
    row("the turn: the old scale's notes gone after " + a["word"], not late, f"{len(late)} late: {late[:4]}")
tc = D.get("title_cell")
if tc:
    cs, ci = tc["line"]["section"], tc["line"]["line"] - 1; sy = SY[cs][ci]; pk = max(i for i, x in enumerate(sy) if x[1]); cap = S["registers"][cs][2]; p = P(cs, ci)
    row("the cell: its peak the section's cap, held", all(x == cap for x in p[pk:]) and max(p[:pk] or [0]) < cap, f"{p}, cap {cap}")
    for r in tc.get("returns", []):
        r = dict(r, **(r.get("at") or {}))
        if "line" not in r: row(f"the cell returns: {r.get('section')}", False, "an instrument's return: not built in this step"); continue
        q = P(r["section"], r["line"] - 1); want = [DS.M.Engine.mode_map(None, x, set(S["scale"]), set(S["scale_by"].get(r["section"], S["scale"]))) for x in p]
        row(f"the cell returns: {r['section']} line {r['line']}", q[:len(want)] == want, f"{q} against {want}")
    heads = {(s_, s["line"] - 1): P(s_, s["line"] - 1)[:4] for s in tc.get("seeds", []) for s_ in (s.get("sections") or [s["section"]])}; heads[(cs, ci)] = p[:4]
    row("the cell and its seeds open on the same four pitches", len(set(map(tuple, heads.values()))) == 1, str({f"{k[0]}:{k[1] + 1}": v for k, v in heads.items()}))
kinds = {f["section"]: f for f in D["form"] if f.get("lines")}; firstref = next((s for s, f in kinds.items() if f["kind"] == "refrain"), None)
for s, f in kinds.items():
    lo, cap = f["range"]["low"]["midi"], f["range"]["cap"]["midi"]; ps = [n["midi"] for n in ns if n["sec"] == s]; over = [x for x in ps if x < lo or x > cap]
    asked = {a_["lands"]["midi"] for a_ in D.get("aimed", []) if a_["section"] == s} | ({sm["pitch"]["midi"]} if sm and sm["section"] == s and sm.get("pitch") else set())      # a pitch the design itself asks may pass the section's cap
    row(f"range: {s}", not [x for x in over if x not in asked], f"{min(ps)} to {max(ps)}, asked {lo} to {cap}")
v = D["voice"]["range"]; ps = [n["midi"] for n in ns]; row("the voice", v["low"]["midi"] <= min(ps) and max(ps) <= v["top"]["midi"], f"{min(ps)} to {max(ps)}")
for name in ("silences", "tempo", "dynamics", "players"):
    if D.get(name): row(f"{name} ({len(D[name])} entries)", False, "not built in this step")
for name, ok, said in rows: print(("honoured     " if ok else "NOT honoured ") + name + " | " + said)
print(f"{sum(1 for r in rows if r[1])} of {len(rows)} rows honoured")
