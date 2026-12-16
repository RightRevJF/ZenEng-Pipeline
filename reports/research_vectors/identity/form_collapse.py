"""Why every identity measure so far collapses form (research vectors, 16 Dec 2026). Made-up numbers only.
A song of 210 s has H hearing-slots to share among its units (a unit = a line-sized idea, 7 s a hearing). A unit heard h
times, spread evenly through the song, is held a week later with F3's recall R(h) (m1, both fitted sets).
Two measures that sum over units:
  NAMED  = P(at least one unit held)         = 1 - prod (1 - R(h_u))     (D1's form: any held unit names the song)
  COUNT  = sum R(h_u)                                                    (held matter: the join's and CARRY's form)
Best allocation of H over any number of units, by dynamic programming over integer hearings."""
import importlib.util, os, math, functools
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("m1", os.path.join(here, "..", "code", "m1_spacing_optimum.py"))
m1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(m1)
D, UNIT = 210.0, 7.0
for name, P in m1.SETS.items():
    R = {0: 0.0}
    for h in range(1, 31):
        ts = [i * (D - UNIT) / max(h - 1, 1) for i in range(h)] if h > 1 else [D / 2]
        R[h] = m1.recall(m1.activation_after(ts, D, 7, P), P)
    hstar = max(range(1, 31), key=lambda h: R[h] / h)
    print(f"{name}: R(h) for h = 1..8: " + " ".join(f"{R[h]:.3f}" for h in range(1, 9)) + f";  R(h)/h is greatest at h* = {hstar}")
    for H in (12, 24):
        @functools.lru_cache(None)
        def best_named(H, hmin):   # max of log prod(1-R) minimized: use sum of -log(1-R)
            if H == 0: return (0.0, ())
            out = (0.0, ())
            for h in range(hmin, H + 1):
                v, rest = best_named(H - h, h)
                v += -math.log(1 - R[h])
                if v > out[0]: out = (v, (h,) + rest)
            return out
        @functools.lru_cache(None)
        def best_count(H, hmin):
            if H == 0: return (0.0, ())
            out = (0.0, ())
            for h in range(hmin, H + 1):
                v, rest = best_count(H - h, h); v += R[h]
                if v > out[0]: out = (v, (h,) + rest)
            return out
        n = best_named(H, 1); c = best_count(H, 1)
        print(f"   H = {H}: NAMED best hearings per unit {sorted(n[1], reverse=True)};  COUNT best {sorted(c[1], reverse=True)}")
