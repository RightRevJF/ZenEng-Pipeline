"""Test songs' reversal yardstick for ORDER_the_debate (23 Dec 2026, written before any arrow candidate exists).

The question the order asks: does a measure get the direction of a song right, telling it from its own reverse?
Made-up songs only. Two sets, both built forward by construction:
  CAD   200 of path_test's made-up songs (GEN_H) with an authentic close written into every line: the last note of
        the line is moved to the nearest home pitch, the line's last chord span is set to I and the span before it to
        V (when the line has two or more spans). Nothing else is changed. Their reverses open every line on I after
        a home note and close it wherever the line began.
  PROBES the probes of counterexamples.py that are written forward with closes home (named below).
For each song the measure is read on the song and on path_test.backwards(song). A module may give its own
direction quantity as A(song) (positive = forward); else the sign of P(song) - P(backwards(song)) is used.
Two controls (research vectors, 23 Dec 13:15, before any candidate): C1 the order of lines reversed with each
line kept forwards; C2 the true reverse after every line's last note is set to the line's mean length.
Printed: the share of CAD songs read in the right direction (with its 95% interval), the median margin in units of
the measure's spread over CAD, and the probes one by one.

  python3 reversal_test.py --measure module.py [--out file] [--n 200]
"""
import sys, json, copy, argparse, importlib.util, math
import numpy as np
import path_test as PT, counterexamples as C

FORWARD_PROBES = ["nursery", "chorus_transposed", "waltz", "metre_3", "metre_4", "nursery_minor", "minor_leading",
                  "minor_sixth", "blues_major", "strophic", "grouped_4", "riff_one_note"]
SCALE = [0, 2, 4, 5, 7, 9, 11]

def _home_near(m, key):
    best = None
    for o in range(-2, 3):
        h = 60 + key + 12 * o
        if best is None or abs(h - m) < abs(best - m): best = h
    return best

def cadenced(song):
    s = copy.deepcopy(song); key = s["key"]
    for sec in s["sections"]:
        for i, ln in enumerate(sec["lines"]):
            idx = [k for k, (d, m) in enumerate(ln) if m is not None]
            if idx:
                k = idx[-1]; d, m = ln[k]; ln[k] = (d, _home_near(m, key))
            ch = sec["chords"][i]
            if ch:
                ch[-1] = (ch[-1][0], 0)
                if len(ch) >= 2: ch[-2] = (ch[-2][0], 4)
    return s

def lines_reversed(song):
    """Research vectors' C1 (23 Dec 13:15): the order of lines reversed across the song, each line kept forwards;
    the section shape (how many lines each section holds, and its kind) kept."""
    s = copy.deepcopy(song); flat = [(ln, ch) for sec in s["sections"] for ln, ch in zip(sec["lines"], sec["chords"])][::-1]
    it = iter(flat)
    for sec in s["sections"]:
        pairs = [next(it) for _ in sec["lines"]]; sec["lines"] = [a for a, _ in pairs]; sec["chords"] = [b for _, b in pairs]
    return s

def no_final_lengthening(song):
    """Research vectors' C2: every line's last note set to the line's mean note length (rests included in the
    mean); the line's last chord span is changed by the same amount, so harmony stays aligned."""
    s = copy.deepcopy(song)
    for sec in s["sections"]:
        for i, ln in enumerate(sec["lines"]):
            if not ln: continue
            mean = sum(d for d, _ in ln) / len(ln); d, m = ln[-1]; ln[-1] = (mean, m); diff = mean - d
            ch = sec["chords"][i]
            if ch: ch[-1] = (max(ch[-1][0] + diff, 1e-6), ch[-1][1])
    return s

def load(path):
    sp = importlib.util.spec_from_file_location("measure_under_test", path); m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m); return m

def read(mod, n=200):
    P = getattr(mod, "P", None) or getattr(mod, "Q"); A = getattr(mod, "A", None)
    cad = [cadenced(x) for x in PT.songs(n)]
    f = np.array([P(x) for x in cad]); b = np.array([P(PT.backwards(x)) for x in cad])
    sd = float(np.std(f)) or 1e-9
    if A is not None:
        a = np.array([A(x) for x in cad]); right = a > 1e-12; wrong = a < -1e-12; margin = a / (float(np.std(a)) or 1e-9)
    else:
        right = f > b + 1e-12; wrong = f < b - 1e-12; margin = (f - b) / sd
    def share(pairs):
        if A is not None:
            return None
        ff = np.array([P(x) for x, _ in pairs]); bb = np.array([P(y) for _, y in pairs])
        return {"right": float(np.mean(ff > bb + 1e-12)), "wrong": float(np.mean(ff < bb - 1e-12)), "median_margin_sd": float(np.median((ff - bb) / sd))}
    c1 = [(x, lines_reversed(x)) for x in cad]
    c2 = [(no_final_lengthening(x), PT.backwards(no_final_lengthening(x))) for x in cad]
    controls = {"C1_lines_reversed_notes_kept": share(c1), "C2_true_reverse_no_final_lengthening": share(c2)}
    if A is not None:
        # formulas' reading of the controls for an A (23 Dec 14:17): C1 as the sign of A(song) - A(C1 of song);
        # C2 as the sign of A after the lengthening is removed. C3 (test songs, 23 Dec 14:2x, before the run):
        # every line's inner notes shuffled, first and last notes kept; is A changed at all?
        d1 = np.array([A(x) - A(y) for x, y in c1]); a2 = np.array([A(x) for x, _ in c2])
        rng3 = __import__("random").Random(31)
        def inner_shuffled(x):
            y = copy.deepcopy(x)
            for sec in y["sections"]:
                for i, ln in enumerate(sec["lines"]):
                    if len(ln) > 3:
                        mid = ln[1:-1]; rng3.shuffle(mid); sec["lines"][i] = [ln[0]] + mid + [ln[-1]]
            return y
        d3 = np.array([A(x) - A(inner_shuffled(x)) for x in cad])
        controls = {"C1_lines_reversed_notes_kept": {"right": float(np.mean(d1 > 1e-12)), "wrong": float(np.mean(d1 < -1e-12)), "tie": float(np.mean(abs(d1) <= 1e-12))},
                    "C2_true_reverse_no_final_lengthening": {"right": float(np.mean(a2 > 1e-12)), "wrong": float(np.mean(a2 < -1e-12))},
                    "C3_inner_notes_shuffled_first_last_kept": {"unchanged": float(np.mean(abs(d3) <= 1e-9)), "median_abs_change": float(np.median(abs(d3)))},
                    "antisymmetry_max_abs_A_plus_A_reverse": float(max(abs(A(x) + A(PT.backwards(x))) for x in cad[:50]))}
    p = float(np.mean(right)); se = math.sqrt(max(p * (1 - p), 1e-9) / len(cad))
    out = {"uses": "A" if A is not None else "sign of P(song) - P(reverse)", "CAD_n": len(cad),
           "CAD_right": p, "CAD_wrong": float(np.mean(wrong)), "CAD_right_ci95": [p - 1.96 * se, p + 1.96 * se],
           "CAD_median_margin_sd": float(np.median(margin)), "controls": controls, "probes": {}}
    pr = C.probes()
    for k in FORWARD_PROBES:
        s = pr[k]; r = PT.backwards(s)
        if r is None: continue
        if A is not None: v = float(A(s))
        else: v = float(P(s) - P(r))
        out["probes"][k] = {"forward_minus_reverse" if A is None else "A": v, "right": v > 1e-12}
    out["probes_right"] = sum(v["right"] for v in out["probes"].values()); out["probes_n"] = len(out["probes"])
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--measure", required=True); ap.add_argument("--out"); ap.add_argument("--n", type=int, default=200)
    a = ap.parse_args(); res = read(load(a.measure), a.n); txt = json.dumps(res, indent=1)
    if a.out: open(a.out, "w").write(txt)
    print(txt)
