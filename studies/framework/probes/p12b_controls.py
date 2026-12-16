"""P12b (PREDICTION_P12b.md, committed first): the mended controls, on T1's songs less 70. The breaks are P12's copies, unchanged.
  P12b_pad:  every sung note's onset later by one bar (the voice only; MARGIN2 reads the voice, and a whole bar keeps every beat).
  P12b_once: one note (the last) of the first line whose tune (pitches, onsets from its first note, lengths) is heard exactly once
             in the record, moved a scale step. Where no line is heard once (strophic songs), no copy, and that is said.
    python3 p12b_controls.py <worktree of luthier-v8-stage1>"""
import sys, os, json, gzip, copy, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import probes as P
D, T = P.D, P.T

def tune(ns): o = ns[0]["on"]; return tuple((n["midi"], n["on"] - o, n["dur"]) for n in ns)

def p12b_pad(V, s, rng):
    for n in V.notes: n["on"] += V.bar
    return len(V.notes), [f"every sung note one bar later ({V.bar} ticks)"]

def p12b_once(V, s, rng):
    L = P.lines_order(V); cnt = collections.Counter(tune(ns) for _, _, ns in L)
    for sec, li, ns in L:
        if cnt[tune(ns)] == 1 and len(ns) >= 2:
            x = ns[-1]; b = V.bar_of(x["on"]) if hasattr(V, "bar_of") else x["on"] // V.bar
            x["midi"] = D.scale_step(x["midi"], 1, V.scale(b))
            return 1, [f"{sec}, line {li}: a tune heard once; its last note up a scale step"]
    return 0, ["no line whose tune is heard once (strophic or every line returns): no control, said"]

ALLOWED = {"lead", "melody", "harm", "harm_hi", "harm_lo"}
PROBES = [("P12b", "P12b_pad", p12b_pad, ALLOWED | {"RHYTHM"}), ("P12b", "P12b_once", p12b_once, ALLOWED)]

def main(lv8):
    man = []
    for song, path, key, turns, mark in T.ours(lv8):
        if song == "song70": man.append(dict(song=song, made=False, notes=["not opened by test songs"])); continue
        R = json.load(open(path))
        for pr, probe, fn, allowed in PROBES:
            Dm = copy.deepcopy(R); V = D.Rec(Dm, key, turns)
            try: done, notes = fn(V, 1, None)
            except Exception as e: done, notes = 0, [f"error: {type(e).__name__}: {e}"]
            changed = json.dumps(R, sort_keys=True) != json.dumps(Dm, sort_keys=True)
            bad = P.check(R, Dm, allowed, probe) if changed else []
            f = None
            if done and changed and not bad:
                f = os.path.join(HERE, song, f"{song}__{probe}_s1.json.gz")
                with gzip.GzipFile(f, "wb", mtime=0) as g: g.write(json.dumps(Dm, separators=(",", ":"), sort_keys=True).encode())
                f = os.path.relpath(f, P.REPO)
            man.append(dict(song=song, principle=pr, probe=probe, strength=1, control=True, made=bool(f), file=f,
                            notes=notes + ([f"CHECK FAILED: {bad}"] if bad else [])))
    man.append(dict(note="P12b's breaks are P12's copies unchanged: P12_count_split, P12_span_short, P12_vary_early (P12_MANIFEST.json). Read with margin2_quantity.py at research-vectors d4275e35; floors against floor_marks/FLOOR_MARKS.json."))
    json.dump(man, open(os.path.join(HERE, "P12b_MANIFEST.json"), "w"), indent=1)
    for m in man: print({k: m.get(k) for k in ("song", "probe", "made", "notes", "note")})

if __name__ == "__main__": main(sys.argv[1])
