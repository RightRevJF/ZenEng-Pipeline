"""PATH section 14, worked: the lift read by a listener who knows a style in which the last chorus often lifts.
The style's table of moves adds the step up (and the half step up) as near moves, and the style's hazard is higher at
a phrase downbeat (every 4 bars) and low elsewhere. Same evidence, same arrival formula (moving_home.worth). Made-up
songs only. The first listener (fifths near, a flat hazard) is kept beside it, unchanged."""
import numpy as np
import moving_home as MH
import expectation_path as EP

def table(lift=True):
    W = np.full((24, 24), 0.1)
    for k in range(24):
        maj, t = k < 12, k % 12
        base = 0 if maj else 12
        near = [((t + 7) % 12) + base, ((t + 5) % 12) + base, ((t + 9) % 12) + 12 if maj else ((t + 3) % 12)]
        if lift: near += [((t + 2) % 12) + base, ((t + 1) % 12) + base]
        for n in near: W[k, n] = 1.0
        W[k, k] = 0.0
    return W / W.sum(1, keepdims=True)

def belief_style(s, lift=True, rho_down=1 / 8, rho_else=1 / 256):
    T, ev = EP._evidence(s); E = ev["mel"] + ev["har"]; W = table(lift)
    b = np.full(24, 1 / 24); out = np.zeros((len(T), 24)); t0 = T[0]
    for i, t in enumerate(T):
        rho = rho_down if abs((t - t0) % 16) < 1e-9 and t > t0 else rho_else
        b = b * (1 - rho) + (b @ W) * rho
        lb = np.log(b) + E[i]; lb -= lb.max(); b = np.exp(lb); b /= b.sum(); out[i] = b
    return T, out

def worth_style(s, lift=True):
    orig = MH.belief
    MH.belief = lambda song: belief_style(song, lift)
    try: return MH.worth(s, detail=True)
    finally: MH.belief = orig

if __name__ == "__main__":
    from moving_demos import song, CASES
    for k in ("lift to D, prepared by its V7 (A7)", "lift to D, abrupt (no A7)", "8 bars in C, cadences at 4 and 8"):
        v0 = MH.worth(song(CASES[k]))
        v1, rows = worth_style(song(CASES[k]))
        print(f"{k:38s} first listener {v0:6.3f}   style listener {v1:6.3f}   arrivals {rows}")
