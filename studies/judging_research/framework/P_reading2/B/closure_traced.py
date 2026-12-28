"""Judging research, 28 Dec: formulas' one_state_closure_load.run (formulas at d70cd89b, unchanged since cf239efc), with ONE
added output: the chance, among the readings held at line t's own time, that a phrase ends after line t (the page's own
hearing reading, P_teeth DESIGN P3: "the chance of a cut at the line level after line t"). Everything else is run()'s code,
line for line; check_closure_traced.py shows the first five outputs equal run() on formulas' own patterns, both settings."""
import math
def run_traced(CL, pat, CH=None):
    W = CL.W; tune = [ord(c) - 65 for c in pat]; longs = [0] * len(tune); held = None; out = []
    for t in range(1, len(tune) + 1):
        Wt = W.weights(tune, longs, t)
        cand = {g: w for g, w in Wt.items() if held is None or g[:-1] in held}
        if CH is not None:
            cand = {g: w for g, w in cand.items() if CL.open_dear(tune[:t], g) <= CH}
            if CL.LOG_N:
                order = sorted(cand, key=cand.get)
                while len(cand) > 1 and max(CL.open_dear(tune[:t], g) for g in cand) + math.log2(len(cand)) > CH:
                    cand.pop(order.pop(0))
        z = sum(cand.values())
        o = sum(w / z * CL.open_avg(tune[:t], g) for g, w in cand.items()); p = CL.H(list(cand.values()))
        best = max(cand, key=cand.get); units, u = CL.parts(tune[:t], best)
        txt = ' | '.join(''.join(chr(65 + x) for x in un) for un in units + [u]) + (' |' if best[-1] else ' ..')
        cut = sum(w for g, w in cand.items() if g[-1]) / z          # the one added output
        out.append((o, p, o + p, txt, cand[best] / z, cut)); held = set(cand)
    return out
