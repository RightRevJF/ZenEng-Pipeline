"""Q1 and Q2 from hearing.

Q1: slot weights in 3/4 and 6/8 from pulse salience (log-Gaussian in pulse
    period, the form of Parncutt 1994), summed over the metrical levels a slot
    belongs to. Two peak periods are run: M = 0.6 s (preferred period in the
    tapping literature) and M = 2.0 s with S = 1.65 (the values a 2019 paper
    states for Parncutt's model). Then a stress-placement share
    P(beat j) ∝ w_j^kappa for kappa = 1, 2, 4.

Q2: how often may a bar's downbeat note arrive one division (an eighth) early
    before the metre stops being the best clock? Povel & Essens (1985) clock
    model: accents on isolated tones, on the 2nd tone of a 2-tone cluster, on
    the 1st and last of 3+ clusters; counterevidence per tick 4 on silence,
    1 on an unaccented tone, 0 on an accented tone. A metre hypothesis is scored
    by mean counterevidence per tick at its beat level plus its bar level.
    Rhythms are generated without any song table: each eighth slot sounds with
    probability proportional to its Q1 weight, scaled to a target notes-a-bar.

Run:  python3 -I q1_q2_metre.py
"""
import numpy as np

RNG = np.random.default_rng(749)


def sal(P, M, S):
    return np.exp(-0.5 * (np.log(P / M) / np.log(S)) ** 2)


def slot_weights(metre, beat_s, M, S):
    """Per-eighth-slot weights over one bar. beat_s: quarter (3/4) or dotted quarter (6/8) in s."""
    if metre == "3/4":
        e = beat_s / 2
        levels = [(1, e), (2, beat_s), (6, 3 * beat_s)]  # (period in eighths, seconds)
    else:
        e = beat_s / 3
        levels = [(1, e), (3, beat_s), (6, 2 * beat_s)]
    w = np.zeros(6)
    for per, sec in levels:
        for j in range(0, 6, per):
            w[j] += sal(sec, M, S)
    return w


def q1():
    print("=" * 78 + "\nQ1. Slot weights from pulse salience (sum over levels a slot belongs to)")
    for M, S in ((0.6, 1.65), (2.0, 1.65)):
        print(f"\n  peak period M = {M} s, spread S = {S}")
        print("  3/4: quarter(s)  w(beat1)/w(beat2)  beat-1 share of stresses (kappa=1, 2, 4)   [beats 2 and 3 tie]")
        for b in (0.30, 0.40, 0.50, 0.60, 0.80):
            w = slot_weights("3/4", b, M, S)
            beats = w[[0, 2, 4]]
            shares = [beats[0] ** k / np.sum(beats ** k) for k in (1, 2, 4)]
            print(f"       {b:.2f}         {beats[0]/beats[1]:.2f}              " + "  ".join(f"{x:.3f}" for x in shares))
        print("  6/8: dotted q(s)  w1 : w4 : w(2,3,5,6)   share of stresses on slot 1 / slot 4 / each other (kappa=1)")
        for D in (0.45, 0.60, 0.75, 0.90, 1.10):
            w = slot_weights("6/8", D, M, S)
            sh = w / w.sum()
            print(f"       {D:.2f}         {w[0]/w[1]:.2f} : {w[3]/w[1]:.2f} : 1      {sh[0]:.3f} / {sh[3]:.3f} / {sh[1]:.3f}")


# ---------------------------------------------------------------- Q2
def accents(on):
    """Povel & Essens accent rules on a cyclic 0/1 onset grid (unit = one eighth)."""
    n = len(on)
    acc = np.zeros(n, bool)
    idx = np.flatnonzero(on)
    if len(idx) == 0:
        return acc
    if len(idx) == n:
        acc[0] = True
        return acc
    # rotate so the grid starts right after a silence
    start = (int(np.flatnonzero(~on)[0]) + 1) % n
    run = []
    for k in range(n + 1):
        s = (start + k) % n
        if k < n and on[s]:
            run.append(s)
        else:
            if len(run) == 1:
                acc[run[0]] = True
            elif len(run) == 2:
                acc[run[1]] = True
            elif len(run) >= 3:
                acc[run[0]] = acc[run[-1]] = True
            run = []
    return acc


def counterev(on, acc, period, phase):
    ticks = np.arange(phase, len(on), period)
    c = np.where(~on[ticks], 4, np.where(acc[ticks], 0, 1))
    return c.mean()


HYPS = {  # name: (beat period, bar period) in eighths
    "3/4": (2, 6), "6/8": (3, 6), "2/4": (2, 4), "4/4": (2, 8),
}


def best(on):
    acc = accents(on)
    scores = {}
    for name, (bp, Bp) in HYPS.items():
        for ph in range(Bp):
            scores[(name, ph)] = counterev(on, acc, bp, ph % bp) + counterev(on, acc, Bp, ph)
    m = min(scores.values())
    winners = [k for k, v in scores.items() if abs(v - m) < 1e-9]
    return winners


def gen_phrase(metre, bars, notes_per_bar, beat_s=0.5, M=0.6, S=1.65):
    w = slot_weights(metre, beat_s, M, S)
    p = w[1:] / w[1:].sum() * (notes_per_bar - 1)  # slot 0 always sounds before the shift
    p = np.clip(p, 0, 0.95)
    on = np.zeros(6 * bars, bool)
    for b in range(bars):
        on[6 * b] = True
        on[6 * b + 1: 6 * b + 6] = RNG.random(5) < p
    return on


def early(on, metre, rate):
    """Move each strong-beat onset one eighth early with probability `rate`
    (3/4: downbeats; 6/8: slots 1 and 4). The vacated slot is left silent
    (tied over), the slot before gets an onset."""
    on = on.copy()
    n = len(on)
    strong = [s for s in range(n) if s % 6 == 0 or (metre == "6/8" and s % 6 == 3)]
    for s in strong:
        if on[s] and RNG.random() < rate:
            on[s] = False
            on[(s - 1) % n] = True
    return on


def q2(draws=3000):
    print("\n" + "=" * 78 + "\nQ2. Povel-Essens clock: share of 8-bar phrases whose best clock is the written")
    print("    metre at phase 0 (ties split), when each strong-beat note arrives one eighth early")
    print("    with probability e. Rhythm generator: slot probability ∝ Q1 weight (M=0.6 s).")
    for metre, beat_s in (("3/4", 0.5), ("6/8", 0.75)):
        for npb in (2.1, 3.0, 3.9):
            if metre == "3/4" and npb > 3.5:
                continue
            row = []
            for e in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
                ok = 0.0
                for _ in range(draws):
                    on = early(gen_phrase(metre, 8, npb, beat_s), metre, e)
                    W = best(on)
                    ok += sum(1 for k in W if k == (metre, 0)) / len(W)
                row.append(ok / draws)
            print(f"  {metre} at {npb} notes/bar: " + "  ".join(f"e={e:.1f}:{x:.2f}" for e, x in zip((0, .1, .2, .3, .4, .5, .6), row)))


if __name__ == "__main__":
    q1()
    q2()
