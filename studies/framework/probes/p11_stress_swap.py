"""P11 (PREDICTION_P11.md, committed first): the stress swap and its control on T1's songs less song 70.
    python3 p11_stress_swap.py <worktree of luthier-v8-stage1>     writes <song>/<song>__P11_*_s1.json.gz and P11_MANIFEST.json"""
import sys, os, json, gzip, copy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import probes as P
D, T = P.D, P.T

def verse_lines(V):
    secs = [S for S in P.chosen_secs(V, 1) if S.get("kind") == "verse"]; names = {S["name"] for S in secs}
    return [(sec, li, ns) for sec, li, ns in P.lines_order(V) if sec in names]

def on_beat(V, x):
    beat = D.beat_of(V)
    b = x["on"] // V.bar if not V.prod else next(i for i in range(V.nbars()) if P.bstart(V, i) <= x["on"] < P.bstart(V, i) + P.blen(V, i))
    return (x["on"] - P.bstart(V, b)) % beat == 0

def p11_swap(V, s, rng):
    n = 0
    for sec, li, ns in verse_lines(V):
        for j in range(len(ns) - 1):
            a, b = ns[j], ns[j + 1]
            if j + 1 == len(ns) - 1 and False: pass
            if a.get("stress") is True and on_beat(V, a) and b.get("stress") is not True and not b.get("melisma") and not a.get("melisma") and j < len(ns) - 1 and a["on"] + a["dur"] <= b["on"]:
                t0 = a["on"]; gap = b["on"] - (a["on"] + a["dur"])
                b["on"] = t0; a["on"] = t0 + b["dur"] + gap; n += 1; break
    return n, [f"{n} verse line(s): the first stressed on-beat syllable traded places in time with the unstressed note after it"]

def p11_ctrl(V, s, rng):
    n = 0
    for sec, li, ns in verse_lines(V):
        for j in range(len(ns) - 1):
            a, b = ns[j], ns[j + 1]
            if a.get("stress") is not True and b.get("stress") is not True and a["midi"] != b["midi"]:
                a["midi"], b["midi"] = b["midi"], a["midi"]; n += 1; break
    return n, [f"{n} verse line(s): two adjacent unstressed notes traded pitches"]

ALLOWED = {"lead", "melody", "harm", "harm_hi", "harm_lo"}
PROBES = [("P11", "P11_stress_swap", p11_swap, ALLOWED | {"RHYTHM"}), ("P11", "P11_ctrl", p11_ctrl, ALLOWED)]

def main(lv8):
    man = []
    for song, path, key, turns, mark in T.ours(lv8):
        if song == "song70": man.append(dict(song=song, made=False, notes=["not opened by test songs"])); continue
        R = json.load(open(path))
        for pr, probe, fn, allowed in PROBES:
            Dm = copy.deepcopy(R); V = D.Rec(Dm, key, turns)
            done, notes = fn(V, 1, P.rng_for(song, probe, 1))
            changed = json.dumps(R, sort_keys=True) != json.dumps(Dm, sort_keys=True)
            bad = P.check(R, Dm, allowed, probe) if changed else []
            f = None
            if done and changed and not bad:
                f = os.path.join(HERE, song, f"{song}__{probe}_s1.json.gz")
                with gzip.GzipFile(f, "wb", mtime=0) as g: g.write(json.dumps(Dm, separators=(",", ":"), sort_keys=True).encode())
                f = os.path.relpath(f, P.REPO)
            man.append(dict(song=song, principle=pr, probe=probe, strength=1, control="ctrl" in probe, made=bool(f), file=f,
                            notes=notes + ([f"CHECK FAILED: {bad}"] if bad else [])))
    json.dump(man, open(os.path.join(HERE, "P11_MANIFEST.json"), "w"), indent=1)
    for m in man: print(m)

if __name__ == "__main__": main(sys.argv[1])
