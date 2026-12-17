"""PATH section 15: the bass as its own part. Made-up songs only.
The bass is evidence about home like any part (probe-tone profiles on its pitch class, duration-weighted, leaky with
expectation_path's TAU_MEM). By default it plays each chord's root; a pedal holds one note under changing chords.
PULL bass-harmony = the Levy area of (d_bass, d_harmony). The earlier readings (sections 4 to 14) did not have the bass
and are unchanged; this is read beside them."""
import numpy as np
import expectation_path as EP

def d_part(s, notes, key):
    T = EP._grid(s); t0 = T[0]; lam = np.exp(-EP.STEP / EP.TAU_MEM)
    ev = np.zeros((len(T), 24))
    for o, du, m in notes:
        i = int(round((o - t0) / EP.STEP))
        if 0 <= i < len(T): ev[i] += du * EP.LOGP[:, m % 12]
    L = np.zeros(24); d = np.zeros(len(T))
    for i in range(len(T)):
        L = L * lam + ev[i]; b = L - L.max(); b -= np.log(np.exp(b).sum()); d[i] = -b[key]
    return d

def read(s, bass=None):
    key, _ = EP.home(s)
    if bass is None: bass = [(o, du, 36 + r) for o, du, r, q in s["har"]]
    st = EP.state(s); j = len(EP._grid(s)) - len(st["d"])
    db = d_part(s, bass, key)[j:]
    return {"PULL bass-har": round(EP.levy(db, st["har"]), 3), "PULL bass-mel": round(EP.levy(db, st["mel"]), 3),
            "bass doubt, mean": round(float(db.mean()), 3)}

if __name__ == "__main__":
    from demos import build
    prog = ["I", "IV", "V", "I", "vi", "IV", "V7", "I"]
    s = build(prog)
    roots = None
    tonic_pedal = [(4.0 * b, 4.0, 36) for b in range(8)]
    dom_pedal = [(4.0 * b, 4.0, 36) for b in range(4)] + [(16.0 + 4 * b, 4.0, 43) for b in range(3)] + [(28.0, 4.0, 36)]
    for name, bs in (("bass on the roots", roots), ("tonic pedal throughout", tonic_pedal),
                     ("dominant pedal under bars 5 to 7", dom_pedal)):
        print(f"{name:34s}", read(s, bs))
    print("backwards, bass on the roots      ", read(__import__("demos").reverse(s)))
