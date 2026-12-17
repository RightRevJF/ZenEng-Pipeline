"""ORDER_the_path, research vectors: the mathematics of expectation in time. Made-up songs only (no song read).

The listener is a predictor carried along the song. What it predicts slowly, and what tension and resolution are
about, is not the next note but WHERE IT IS: the song's home (its tonic and mode, its metre's downbeat). Each part
(melody, harmony, rhythm) is evidence about home. The listener's belief about home, part by part, is updated as the
song goes, with a leaky memory (F3's decay, a time constant TAU_MEM in beats, stated).

State, on a grid of half-beats:
  d_p(t) = -log b_p,t(home)   how far part p has taken the listener's belief from the song's own home (nats)
  d(t)   = the mean of d_p over the parts present
  a(t)   = anticipation: the leaky integral of d (time constant TAU_ANT, stated): the expectation of return that
           builds while home is withheld.
The path is the curve t -> (d_mel, d_harm, d_rhy, a). Its order-sensitive content is in its signature beyond level 1;
the first such terms are the Levy areas, computed here:
  JOURNEY = Levy area of (d, a)        > 0 when anticipation builds while away and is paid at the return
  PULL[p,q] = Levy area of (d_p, d_q)   which part leads home and which follows (a suspension, a pedal)
Home: the key and downbeat that the whole song's evidence favours (so the song's own; transposition-equivariant).
Constants are stated, not fitted: Krumhansl and Kessler's probe-tone profiles; a 4/4 metric weight profile;
TAU_MEM = 8 beats; TAU_ANT = 4 beats."""
import numpy as np

KK_MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
KK_MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
PROF = np.array([np.roll(KK_MAJ, k) for k in range(12)] + [np.roll(KK_MIN, k) for k in range(12)])
LOGP = np.log(PROF / PROF.sum(1, keepdims=True))          # 24 keys x 12 pitch classes
METRE = np.log(np.array([0.30, 0.04, 0.12, 0.04, 0.20, 0.04, 0.12, 0.04]
                        * 1) / 0.90)                          # 8 half-beats of a 4/4 bar, downbeat first
TAU_MEM, TAU_ANT, STEP = 8.0, 4.0, 0.5
OPEN = 4.0    # beats: the path is read from the end of the first bar
CHORD = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "sus4": (0, 5, 7)}


def song(melody, chords, beats=4):
    """melody: list of (onset_beat, dur_beats, midi); chords: list of (onset_beat, dur_beats, root_pc, quality)"""
    return {"mel": list(melody), "har": list(chords), "beats": beats}


def _start(s):
    return min([o for o, _, _ in s["mel"]] + [o for o, _, _, _ in s["har"]])


def _grid(s):
    """the path starts at the first sounded event, so silence before it changes nothing (and the metre's phase is
    counted from the bar grid, so a whole bar of silence leaves it too)"""
    t0 = _start(s)
    end = max([o + d for o, d, _ in s["mel"]] + [o + d for o, d, _, _ in s["har"]])
    return np.arange(t0, end + 1e-9, STEP)


def _evidence(s):
    T = _grid(s); n = len(T)
    ev = {"mel": np.zeros((n, 24)), "har": np.zeros((n, 24)), "rhy": np.zeros((n, 8))}
    t0 = T[0]
    for o, d, m in s["mel"]:
        i = int(round((o - t0) / STEP)); g = int(round(o / STEP))
        ev["mel"][i] += d * LOGP[:, m % 12]
        for ph in range(8): ev["rhy"][i, ph] += METRE[(g - ph) % 8]
    for o, d, r, q in s["har"]:
        i = int(round((o - t0) / STEP))
        for iv in CHORD[q]: ev["har"][i] += d * LOGP[:, (r + iv) % 12] / len(CHORD[q])
    return T, ev


def home(s):
    T, ev = _evidence(s)
    key = int(np.argmax(ev["mel"].sum(0) + ev["har"].sum(0)))
    phase = int(np.argmax(ev["rhy"].sum(0)))
    return key, phase


def state(s, h=None, tau_mem=None, tau_ant=None):
    tau_mem = tau_mem or TAU_MEM; tau_ant = tau_ant or TAU_ANT
    T, ev = _evidence(s)
    key, phase = h or home(s)
    lam = np.exp(-STEP / tau_mem)
    out = {}
    for p, nh in (("mel", 24), ("har", 24), ("rhy", 8)):
        hp = key if p != "rhy" else phase
        L = np.zeros(nh); dp = np.zeros(len(T)); seen = True
        for i in range(len(T)):
            L = L * lam + ev[p][i]
            seen = seen or bool(np.any(ev[p][i]))
            b = L - L.max(); b = b - np.log(np.exp(b).sum())
            dp[i] = -b[hp] if seen else np.log(nh)
        out[p] = dp
    d = (out["mel"] + out["har"] + out["rhy"]) / 3
    j = int(round(OPEN / STEP))            # the path is read from the end of the opening bar: the listener has
    for kk in out: out[kk] = out[kk][j:]     # heard the song's first bar, so "away" means away from what it set up
    d = d[j:]; T = T[j:]
    a = np.zeros(len(T)); a[0] = d[0]; k = STEP / tau_ant
    for i in range(1, len(T)): a[i] = a[i - 1] + k * (d[i - 1] - a[i - 1])
    out["d"], out["a"], out["t"] = d, a, T
    return out


def levy(x, y):
    """Levy area of the path (x, y) from its start: 1/2 * sum (x - x0) dy - (y - y0) dx"""
    x = x - x[0]; y = y - y[0]
    dx, dy = np.diff(x), np.diff(y)
    xm, ym = (x[1:] + x[:-1]) / 2, (y[1:] + y[:-1]) / 2
    return 0.5 * float(np.sum(xm * dy - ym * dx))


def local(s, tau=1.0):
    """the fastest home: the chord sounding. d_loc(t) = -log P(melody pitch class | the chord), leaky with time
    constant tau beats, anticipation its leaky integral with the same tau. Chord tones carry 0.8 of the mass."""
    T, _ = _evidence(s); t0 = T[0]
    dl = np.zeros(len(T)); lam = np.exp(-STEP / tau); acc = 0.0
    har = sorted(s["har"])
    for i, t in enumerate(T):
        acc *= lam
        for o, d, m in s["mel"]:
            if abs(o - t) < 1e-9:
                ch = [c for c in har if c[0] <= t + 1e-9 < c[0] + c[1]]
                if ch:
                    o2, d2, r, q = ch[-1]; tones = {(r + x) % 12 for x in CHORD[q]}
                    p = 0.8 / len(tones) if m % 12 in tones else 0.2 / (12 - len(tones))
                    acc += d * -np.log(p * 12)
        dl[i] = max(acc, 0.0)
    a = np.zeros(len(T)); a[0] = dl[0]; k = STEP / tau
    for i in range(1, len(T)): a[i] = a[i - 1] + k * (dl[i - 1] - a[i - 1])
    return dl, a


SCALES = (2.0, 8.0, 32.0)


def paid(d, a):
    """JOURNEY = -integral a dd: at every step, anticipation times home regained (a return pays the expectation built;
    a departure made while anticipation is high is charged at it). For a path that comes home it equals the Levy area
    of (d, a); for a path that ends away it does not credit the return it never made."""
    am = (a[1:] + a[:-1]) / 2
    return -float(np.sum(am * np.diff(d)))


def read(s, h=None):
    st = state(s, h)
    return {"JOURNEY": round(levy(st["d"], st["a"]), 3), "END": round(float(st["d"][-1] - st["d"][0]), 3),
            "PULL mel-har": round(levy(st["mel"], st["har"]), 3),
            "PULL har-rhy": round(levy(st["har"], st["rhy"]), 3),
            "PULL mel-rhy": round(levy(st["mel"], st["rhy"]), 3),
            "LOCAL": round(levy(*local(s)), 3),
            "JOURNEY by scale": [round(levy(*(lambda z: (z["d"], z["a"]))(state(s, h, tau, tau))), 3) for tau in SCALES]}
