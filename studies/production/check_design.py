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
    for sec, _k, nb in R["form"]: start[sec] = t_; t_ += nb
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
        if "line" not in r:
            st = [h for h in (R.get("parts_honoured") or []) if h[1] == "state_cell" and h[2]]; row(f"the cell returns: {r.get('section')} (an instrument states it)", bool(st), f"{[(h[0], [b + 1 for b in h[2]]) for h in st]}"); continue
        q = P(r["section"], r["line"] - 1); want = [DS.M.Engine.mode_map(None, x, set(S["scale"]), set(S["scale_by"].get(r["section"], S["scale"]))) for x in p]
        row(f"the cell returns: {r['section']} line {r['line']}", q[:len(want)] == want, f"{q} against {want}")
    heads = {(s_, s["line"] - 1): P(s_, s["line"] - 1)[:4] for s in tc.get("seeds", []) for s_ in (s.get("sections") or [s["section"]])}; heads[(cs, ci)] = p[:4]
    row("the cell and its seeds open on the same four pitches", len(set(map(tuple, heads.values()))) == 1, str({f"{k[0]}:{k[1] + 1}": v for k, v in heads.items()}))
for k_, g_ in (S.get("gaps") or {}).items():
    sec_, i_ = k_.rsplit(":", 1); ln = L[(sec_, int(i_))]; a_ = ln[g_["after"]]; b_ = ln[g_["after"] + 1]; bar = R["bar"]
    row(f"the voice silent inside {sec_} line {int(i_) + 1}, after {a_['text']!r}", (b_["on"] // bar) - ((a_["on"] + a_["dur"] - 1) // bar) >= g_["bars"] + 1, f"{a_['text']!r} ends at bar {(a_['on'] + a_['dur'] - 1) // bar + 1}, {b_['text']!r} begins in bar {b_['on'] // bar + 1}")
    if g_.get("head_from"):
        src = L[(g_["head_from"][0], g_["head_from"][1])]; want = [DS.M.Engine.mode_map(None, n["midi"], set(S["scale"]), set(S["scale_by"].get(sec_, S["scale"]))) for n in src]
        row(f"the cell at the head of {sec_} line {int(i_) + 1}", [n["midi"] for n in ln[:len(src)]] == want and [n["on"] % (99 * bar) - ln[0]["on"] for n in ln[:len(src)]] == [n["on"] - src[0]["on"] for n in src], f"{[n['midi'] for n in ln[:len(src)]]} against {want}")
if tc:
    up = p[:p.index(max(p)) + 1]; row("the cell climbs (up by a fourth or less, down by a step)", not any(b < a - 2 or b > a + 5 for a, b in zip(up, up[1:])) and up[-1] - up[0] >= 7, str(up))
kinds = {f["section"]: f for f in D["form"] if f.get("lines")}; firstref = next((s for s, f in kinds.items() if f["kind"] == "refrain"), None)
for s, f in kinds.items():
    lo, cap = f["range"]["low"]["midi"], f["range"]["cap"]["midi"]; ps = [n["midi"] for n in ns if n["sec"] == s]; over = [x for x in ps if x < lo or x > cap]
    asked = {a_["lands"]["midi"] for a_ in D.get("aimed", []) if a_["section"] == s} | ({sm["pitch"]["midi"]} if sm and sm["section"] == s and sm.get("pitch") else set())      # a pitch the design itself asks may pass the section's cap
    row(f"range: {s}", not [x for x in over if x not in asked], f"{min(ps)} to {max(ps)}, asked {lo} to {cap}")
v = D["voice"]["range"]; ps = [n["midi"] for n in ns]; row("the voice", v["low"]["midi"] <= min(ps) and max(ps) <= v["top"]["midi"], f"{min(ps)} to {max(ps)}")
for name in ("tempo", "dynamics"):
    if D.get(name): row(f"{name} ({len(D[name])} entries) carried in the record for the score and the parts", R.get(name) == D[name], "equal to the design's" if R.get(name) == D[name] else "not carried")
for h in R.get("parts_honoured") or []:
    if h[1] == "hold" and not h[2]:      # a hold the writer's function lists no bars for: read from the notes whether that player sounds where the design asks
        import design as DG2; jb = next(j_ for p_ in D["players"] if p_["name"] == h[0] for j_ in p_["jobs"] if j_["job"] == "hold"); b0 = DG2.where(jb["at"], R)["bar"]
        snd = [e for e in R["parts"].get(h[0], []) if e["on"] // R["bar"] == b0]; row(f"player: {h[0]}, hold", bool(snd), f"bar {b0 + 1}: {[e['p'] for e in snd][:2]} (read from the notes; parts.write lists no bars for it)"); continue
    row(f"player: {h[0]}, {h[1]}", bool(h[2]) or h[1] == "silent", f"bars {[b + 1 for b in h[2]][:3]}{'...' if len(h[2]) > 3 else ''} ({len(h[2])})")
if D.get("players"): row("every job of every player written", len(R.get("parts_honoured") or []) == sum(len(p_["jobs"]) for p_ in D["players"]), f"{len(R.get('parts_honoured') or [])} of {sum(len(p_['jobs']) for p_ in D['players'])}")
if D.get("players") and not R.get("parts_honoured"): row(f"players ({len(D['players'])})", False, "no parts in the record")
if R.get("parts"):
    import design as DG
    for sl in D.get("silences", []):
        if sl.get("who") == "voice": continue
        w = DG.where(sl.get("at") or sl["between"], R); bs = set(range(w["bar"], w["bar"] + int(sl.get("bars", 1)))); bar = R["bar"]
        who = list(R["parts"]) if sl["who"] == "band" else [x for x in R["parts"] if x in sl["who"]]
        sounding = [x for x in who if any(((e["on"] // bar) in bs) or (e["on"] // bar < min(bs) and (e["on"] + e["dur"] - 1) // bar >= min(bs)) for e in R["parts"][x])]
        row(f"silence: {sl['who']}, bar {min(bs) + 1}", not sounding, "sounding there: " + str(sounding))
for k_, v_ in (S.get("line_rules") or {}).items():
    if v_.get("shape"):
        sec_, i_ = k_.rsplit(":", 1); q = P(sec_, int(i_)); sh = v_["shape"]; pk = min(sh["peak"], len(q) - 1); sc = set(S["scale_by"].get(k_) or S["scale_by"].get(sec_) or S["scale"])
        deg = sum(1 for x in range(min(q[0], q[pk]) + 1, max(q[0], q[pk]) + 1) if x % 12 in sc) * (1 if q[pk] >= q[0] else -1)
        ok = max(q) == q[pk] and (sh.get("degree") is None or pk == 0 or deg == sh["degree"]) and (sh["kind"] != "fall" or q[-1] < q[0]) and (sh["kind"] != "arch" or pk == len(q) - 1 or q[-1] <= q[pk] - 3)
        row(f"shape: {sec_} line {int(i_) + 1}, {sh['kind']}", ok, f"{q}; peak on syllable {pk + 1}, {deg} steps over the first note")
for name, ok, said in rows: print(("honoured     " if ok else "NOT honoured ") + name + " | " + said)
print(f"{sum(1 for r in rows if r[1])} of {len(rows)} rows honoured")
