"""P13 (PREDICTION_P13_given_back.md, committed first): GIVEN_BACK's new break (the most-heard tune made plainer), on T1's songs less 70.
P12's copies serve P13's other break and its controls.   python3 p13_given_back.py <worktree of luthier-v8-stage1>"""
import sys, os, json, gzip, copy, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import probes as P
D, T = P.D, P.T

def tune(ns): o = ns[0]["on"]; return tuple((n["midi"], n["on"] - o, n["dur"]) for n in ns)

def p13_hook_plain(V, s, rng):
    L = P.lines_order(V)
    cnt = collections.Counter(tune(ns) for _, _, ns in L)
    if not cnt: return 0, ["no lines"]
    T0, h = cnt.most_common(1)[0]
    if h < 3: return 0, [f"most-heard tune heard {h} times (under 3)"]
    first = next(ns for _, _, ns in L if tune(ns) == T0)
    moves = [(abs(first[j]["midi"] - first[j - 1]["midi"]), j) for j in range(1, len(first))]
    big, j = max(moves) if moves else (0, None)
    if big < 5: return 0, [f"its largest move is {big} semitones (under 5)"]
    up = first[j]["midi"] > first[j - 1]["midi"]; n = 0
    for sec, li, ns in L:
        if tune(ns) != T0: continue
        b = V.bar_of(ns[j - 1]["on"]) if hasattr(V, "bar_of") else ns[j - 1]["on"] // V.bar
        ns[j]["midi"] = D.scale_step(ns[j - 1]["midi"], 1 if up else -1, V.scale(b)); n += 1
    return n, [f"the most-heard tune (heard {h} times): its move of {big} at note {j + 1} made a step, in all {n} hearings"]

ALLOWED = {"lead", "melody", "harm", "harm_hi", "harm_lo"}

def main(lv8):
    man = []
    for song, path, key, turns, mark in T.ours(lv8):
        if song == "song70": man.append(dict(song=song, made=False, notes=["not opened by test songs"])); continue
        R = json.load(open(path)); Dm = copy.deepcopy(R); V = D.Rec(Dm, key, turns)
        try: done, notes = p13_hook_plain(V, 1, None)
        except Exception as e: done, notes = 0, [f"error: {type(e).__name__}: {e}"]
        changed = json.dumps(R, sort_keys=True) != json.dumps(Dm, sort_keys=True)
        bad = P.check(R, Dm, ALLOWED, "P13_hook_plain") if changed else []
        f = None
        if done and changed and not bad:
            f = os.path.join(HERE, song, f"{song}__P13_hook_plain_s1.json.gz")
            with gzip.GzipFile(f, "wb", mtime=0) as g: g.write(json.dumps(Dm, separators=(",", ":"), sort_keys=True).encode())
            f = os.path.relpath(f, P.REPO)
        man.append(dict(song=song, principle="P13", probe="P13_hook_plain", strength=1, control=False, made=bool(f), file=f,
                        notes=notes + ([f"CHECK FAILED: {bad}"] if bad else [])))
    man += [dict(note="P13's other break is P12_count_split; its controls are P12_vary_ctrl and P12_count_ctrl (P12_MANIFEST.json)")]
    json.dump(man, open(os.path.join(HERE, "P13_MANIFEST.json"), "w"), indent=1)
    for m in man: print(m)

if __name__ == "__main__": main(sys.argv[1])
