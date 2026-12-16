"""P12 (PREDICTION_P12_margin.md, committed first): breaks and controls for the margin's movable terms, on T1's songs less 70.
    python3 p12_margin.py <worktree of luthier-v8-stage1>     writes <song>/<song>__P12_*_s1.json.gz and P12_MANIFEST.json"""
import sys, os, json, gzip, copy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import probes as P
D, T = P.D, P.T

def sung_secs(V):
    names = {n["sec"] for n in V.notes}
    return [S for S in V.secs if S["name"] in names]

def chorus_hearings(V): return [S for S in sung_secs(V) if S["kind"] == "chorus"]
def notes_in(V, S): return sorted([n for n in V.notes if n["sec"] == S["name"]], key=lambda n: n["on"])
def line_lasts(V, S):
    by = {}
    for n in notes_in(V, S): by.setdefault(n.get("line", 0), []).append(n)
    return [ns[-1] for _, ns in sorted(by.items())]
def step(V, n, k): b = V.bar_of(n["on"]) if hasattr(V, "bar_of") else n["on"] // V.bar; n["midi"] = D.scale_step(n["midi"], k, V.scale(b))

def k_seq(i): return [1, -1, 2, -2, 3, -3, 1, -1][i % 8]

def p12_count_split(V, s, rng):
    H = chorus_hearings(V)
    if len(H) < 2: return 0, ["fewer than 2 chorus hearings"]
    n = 0
    for i, S in enumerate(H[1:]):
        for x in line_lasts(V, S): step(V, x, k_seq(i)); n += 1
    return n, [f"{len(H) - 1} chorus hearing(s) after the first: each line's last note moved by a different scale step per hearing ({n} notes)"]

def p12_count_ctrl(V, s, rng):
    H = chorus_hearings(V)
    if len(H) < 2: return 0, ["fewer than 2 chorus hearings"]
    ns = notes_in(V, H[1])
    for x in ns: x["midi"] += 2
    return len(ns), [f"{H[1]['name']}: transposed up a whole tone ({len(ns)} notes)"]

def swap_secs(V, A, B):
    """A ends where B starts: A's notes move later by B's length, B's earlier by A's length"""
    la, lb = A["end"] - A["start"], B["end"] - B["start"]
    for n in V.notes:
        if A["start"] <= n["on"] < A["end"] and n["sec"] == A["name"]: n["on"] += lb
        elif B["start"] <= n["on"] < B["end"] and n["sec"] == B["name"]: n["on"] -= la

def p12_span_short(V, s, rng):
    secs = V.secs; sung = {n["sec"] for n in V.notes}
    i = next((j for j, S in enumerate(secs) if S["kind"] == "chorus" and S["name"] in sung), None)
    if i is None or i + 1 >= len(secs): return 0, ["no section after the first chorus"]
    A, B = secs[i], secs[i + 1]
    if B["kind"] == "chorus" or B["name"] not in sung or A["end"] != B["start"]: return 0, ["the section after the first chorus is a chorus, unsung or not adjacent"]
    swap_secs(V, A, B); return 1, [f"{A['name']} and {B['name']} traded places: the first chorus comes later"]

def p12_span_ctrl(V, s, rng):
    sung = {n["sec"] for n in V.notes}; secs = V.secs
    for j in range(len(secs) - 1):
        A, B = secs[j], secs[j + 1]
        if A["kind"] == B["kind"] == "verse" and A["name"] in sung and B["name"] in sung and A["end"] == B["start"]:
            swap_secs(V, A, B); return 1, [f"{A['name']} and {B['name']} traded places (adjacent verses)"]
    return 0, ["no two adjacent sung verses: no control copy, said"]

def p12_vary_early(V, s, rng):
    H = chorus_hearings(V)
    if len(H) < 2: return 0, ["fewer than 2 chorus hearings"]
    x = line_lasts(V, H[1])[0]; step(V, x, 1)
    return 1, [f"{H[1]['name']}: line 1's last note up a scale step"]

def p12_vary_ctrl(V, s, rng):
    tgt = next((S for S in sung_secs(V) if S["kind"] == "bridge"), None) or ([S for S in sung_secs(V) if S["kind"] == "verse"] or [None])[-1]
    if tgt is None: return 0, ["no bridge or verse"]
    x = line_lasts(V, tgt)[0]; step(V, x, 1)
    return 1, [f"{tgt['name']}: line 1's last note up a scale step (a line heard once)"]

ALLOWED = {"lead", "melody", "harm", "harm_hi", "harm_lo"}
PROBES = [("P12", "P12_count_split", p12_count_split, ALLOWED), ("P12", "P12_count_ctrl", p12_count_ctrl, ALLOWED),
          ("P12", "P12_span_short", p12_span_short, ALLOWED | {"RHYTHM"}), ("P12", "P12_span_ctrl", p12_span_ctrl, ALLOWED | {"RHYTHM"}),
          ("P12", "P12_vary_early", p12_vary_early, ALLOWED), ("P12", "P12_vary_ctrl", p12_vary_ctrl, ALLOWED)]

def main(lv8):
    man = []
    for song, path, key, turns, mark in T.ours(lv8):
        if song == "song70": man.append(dict(song=song, made=False, notes=["not opened by test songs"])); continue
        R = json.load(open(path))
        for pr, probe, fn, allowed in PROBES:
            Dm = copy.deepcopy(R); V = D.Rec(Dm, key, turns)
            try: done, notes = fn(V, 1, P.rng_for(song, probe, 1))
            except Exception as e: done, notes = 0, [f"error: {type(e).__name__}: {e}"]
            changed = json.dumps(R, sort_keys=True) != json.dumps(Dm, sort_keys=True)
            bad = P.check(R, Dm, allowed, probe) if changed else []
            f = None
            if done and changed and not bad:
                f = os.path.join(HERE, song, f"{song}__{probe}_s1.json.gz")
                with gzip.GzipFile(f, "wb", mtime=0) as g: g.write(json.dumps(Dm, separators=(",", ":"), sort_keys=True).encode())
                f = os.path.relpath(f, P.REPO)
            man.append(dict(song=song, principle=pr, probe=probe, strength=1, control="ctrl" in probe, made=bool(f), file=f,
                            notes=notes + ([f"CHECK FAILED: {bad}"] if bad else []) + ([] if changed or not done else ["nothing changed"])))
    json.dump(man, open(os.path.join(HERE, "P12_MANIFEST.json"), "w"), indent=1)
    for m in man: print(m["song"], m.get("probe"), m["made"], "; ".join(m["notes"])[:160])

if __name__ == "__main__": main(sys.argv[1])
