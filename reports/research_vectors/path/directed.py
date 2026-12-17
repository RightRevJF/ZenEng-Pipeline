"""PATH, second piece: the pull back. Made-up songs only.

The first piece's anticipation a was the leaky integral of doubt: it builds whenever home is withheld, whether or not
the way home is in sight. A scrambled song wanders far from home, so it builds a and encloses area: test songs' T10
found that damage did not lower V. Expectation in time has a second, DIRECTED part: how strongly the music now points
home, i.e. the listener's predicted chance that the next arrival is home. That is the pull back.

  e_h(t): harmony. P(the next chord is the tonic | the chord now), from a functional table stated before any reading
          (tonic chords lead anywhere; predominants lead to dominants; dominants lead home), times how near the next
          change is (the chord's share of its bar already sounded).
  e_m(t): melody.  P(the next note is the tonic | the scale degree now): the leading tone and the supertonic pull home.
  e_r(t): rhythm.  how near the next phrase downbeat is (bars 4 and 8 of an 8-bar phrase), as a share of the way there.
  e(t):   the three together. Mean (parts add) and geometric mean (all must point at once) are both printed.

Then RETURN = the Levy area of (d, e): doubt about home against the pull toward it. It is positive when the music
first goes far, then points home while still far, then arrives. Wandering goes far without pointing, so encloses little.
Constants stated, not fitted: the table below; the degree pulls below."""
import numpy as np
import expectation_path as EP

# chord function and the chance that the NEXT chord is the tonic (a stated reading of common-practice root motion)
FUNC = {0: ("T", 0.15), 9: ("T", 0.10), 4: ("T", 0.10), 5: ("PD", 0.25), 2: ("PD", 0.10), 7: ("D", 0.80), 11: ("D", 0.70)}
DEG_PULL = {11: 0.80, 2: 0.45, 0: 0.20, 4: 0.20, 7: 0.15, 5: 0.10, 9: 0.10}   # semitone above the tonic -> pull home


def pull(s, key=None):
    T = EP._grid(s); t0 = T[0]
    key = EP.home(s)[0] if key is None else key
    tonic = key % 12
    har = sorted(s["har"]); mel = sorted(s["mel"])
    eh, em, er = np.zeros(len(T)), np.zeros(len(T)), np.zeros(len(T))
    for i, t in enumerate(T):
        ch = [c for c in har if c[0] <= t + 1e-9 < c[0] + c[1]]
        if ch:
            o, d, r, q = ch[-1]
            f = FUNC.get((r - tonic) % 12, ("X", 0.05))[1]
            eh[i] = f * min(1.0, (t - o + EP.STEP) / d)
        nt = [m for m in mel if m[0] <= t + 1e-9 < m[0] + m[1]]
        if nt:
            em[i] = DEG_PULL.get((nt[-1][2] - tonic) % 12, 0.05)
        bar = int((t - t0) // 4); pos = ((t - t0) % 16) / 16.0      # share of the way through a 4-bar half-phrase
        er[i] = pos
    return T, eh, em, er


TAU_HOLD = 4.0   # beats: an expectation once formed is held, fading with this time constant, until home discharges it


def held(e, d):
    """E(t): the pull toward home, once felt, is held (a promise) and fades slowly; the drop of doubt at an arrival
    does not wipe it at once, so the return is paid at the expectation the journey built."""
    lam = np.exp(-EP.STEP / TAU_HOLD); E = np.zeros(len(e)); E[0] = e[0]
    for i in range(1, len(e)): E[i] = max(E[i - 1] * lam, e[i])
    return E


def kept(s, key=None):
    """the pull as a PROMISE, part by part: when a chord or note pulls home and the next one IS home, the promise is
    kept and its pull is carried into the arrival; when the next one is not home, the promise is broken and the pull
    is only what the new event itself offers. Between events it fades with TAU_HOLD. So a scrambled tune that pulls
    at random and does not resolve keeps no promise."""
    T = EP._grid(s); key = EP.home(s)[0] if key is None else key; tonic = key % 12
    lam = np.exp(-EP.STEP / TAU_HOLD)
    out = []
    for part, evs, pullof, ishome in (
            ("har", sorted(s["har"]), lambda e: FUNC.get((e[2] - tonic) % 12, ("X", 0.05))[1], lambda e: (e[2] - tonic) % 12 == 0),
            ("mel", sorted(s["mel"]), lambda e: DEG_PULL.get((e[2] - tonic) % 12, 0.05), lambda e: (e[2] - tonic) % 12 == 0)):
        E = np.zeros(len(T)); cur = 0.0; prev = None; k = 0
        for i, t in enumerate(T):
            cur *= lam
            while k < len(evs) and evs[k][0] <= t + 1e-9:
                e = evs[k]; p_now = pullof(e)
                cur = max(cur, p_now) if (prev is not None and ishome(e)) else p_now
                prev = e; k += 1
            E[i] = cur
        out.append(E)
    return out


def read(s):
    st = EP.state(s); j = len(EP._grid(s)) - len(st["d"])
    T, eh, em, er = pull(s)
    Kh, Km = kept(s)
    eh, em, er = Kh[j:], Km[j:], er[j:]
    e_mean = (eh + em + er) / 3
    e_geo = np.cbrt(np.maximum(eh, 1e-6) * np.maximum(em, 1e-6) * np.maximum(er, 1e-6))
    return {"RETURN mean": round(EP.levy(st["d"], e_mean), 3),
            "RETURN together": round(EP.levy(st["d"], e_geo), 3),
            "END": round(float(st["d"][-1] - st["d"][0]), 3)}
