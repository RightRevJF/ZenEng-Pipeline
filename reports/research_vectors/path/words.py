"""PATH section 16: words' stresses as evidence about the downbeat. Made-up songs only.
A sung syllable's stress is evidence about where the bar's strong beats are, as an onset is: a stressed syllable adds
the metric profile's evidence in full, an unstressed one a third of it (stated). Then a line whose stresses fall off
the beat (sung syncopation) raises the listener's doubt about the downbeat: a rhythmic journey. It pays when the
stresses come back onto the beat, foreseen."""
import numpy as np
import expectation_path as EP

def rhythm_doubt(s, stresses):
    T = EP._grid(s); t0 = T[0]; lam = np.exp(-EP.STEP / EP.TAU_MEM)
    ev = np.zeros((len(T), 8))
    for (o, du, m), st in zip(sorted(s["mel"]), stresses):
        i = int(round((o - t0) / EP.STEP)); g = int(round(o / EP.STEP)); w = 1.0 if st else 1 / 3
        for ph in range(8): ev[i, ph] += w * EP.METRE[(g - ph) % 8]
    L = np.zeros(8); d = np.zeros(len(T))
    for i in range(len(T)):
        L = L * lam + ev[i]; b = L - L.max(); b -= np.log(np.exp(b).sum()); d[i] = -b[0]
    return d

if __name__ == "__main__":
    from demos import build
    s = build(["I", "IV", "V", "I"] * 2)
    n = len(s["mel"])
    on_beat = [k % 2 == 0 for k in range(n)]                      # stress on beats 1 and 3
    off_beat = [k % 2 == 1 for k in range(n)]                     # stress on beats 2 and 4 throughout
    sync_then_home = [(k % 2 == 1) if k < n - 8 else (k % 2 == 0) for k in range(n)]   # off, then back on for the last 2 bars
    for name, st in (("stresses on the beat", on_beat), ("stresses off the beat throughout", off_beat),
                     ("off the beat, back on for the last two bars", sync_then_home)):
        d = rhythm_doubt(s, st)
        a = np.zeros_like(d); a[0] = d[0]
        for i in range(1, len(d)): a[i] = a[i - 1] + EP.STEP / EP.TAU_ANT * (d[i - 1] - a[i - 1])
        print(f"{name:46s} mean doubt about the downbeat {d.mean():.3f}   at the end {d[-1]:.3f}   JOURNEY {EP.levy(d, a):.3f}")
