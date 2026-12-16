"""D1b: D1 unchanged; only the give-back floor G is read at every scale, as FRAMEWORK's own give-back is (CARRY_SCALES, M3).
Declared 16 Dec 2026 ~16:1x ET, AFTER D1's clone test failed (d1_clone_test_RESULT_v1.txt: marks 3, 4, 5; the ends ran
the line-scale HELD floor down and broke returns). That fail stands as D1's result. This is a second submission, named as
such, not a mend of the first.
Why G changes: d1_module.py's HELD counted whole lines only. FRAMEWORK's give-back counts a figure heard in two unlike
lines as a figure heard twice (M3). With that floor, a song can meet the floor by sharing figures across unlike lines.
Expected BEFORE the run: forms spread more than under D1 (mark 4's form part above 0.36); mark 5 still at risk, since
I rises with the song's length (rho 0.94 with notes on the seeds) and the template correlation may carry length."""
import os, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("d1", os.path.join(here, "d1_module.py"))
d1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(d1)
I = d1.I; MOVES = d1.MOVES; ct = d1.ct; STEPS = d1.STEPS; CANDIDATES = d1.CANDIDATES

def HELD2(song):
    ty, D = d1._types(song)
    hold = {k: d1._held(tuple(ts), D) for k, (ts, mv) in ty.items()}
    num = den = 0.0
    for sec in song["sections"]:
        for ln in sec["lines"]:
            mv = tuple(b[1] - a[1] for a, b in zip(ln, ln[1:])); rr = tuple(round(b[0] / a[0], 3) for a, b in zip(ln, ln[1:]))
            figs = [hold[("F", mv[i:i + 4], rr[i:i + 4])] for i in range(len(mv) - 3)]
            v = max(hold[("L", mv, rr)], sum(figs) / len(figs) if figs else 0.0)
            num += v * len(ln); den += len(ln)
    return num / den

H0 = sorted(HELD2(w) for w in d1.WORLD)[len(d1.WORLD) // 2]
def G(song): return ct.default_G(song) and HELD2(song) >= H0
