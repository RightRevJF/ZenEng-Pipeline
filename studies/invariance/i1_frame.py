"""I1, the tune must carry its own frame: the quantities, coded exactly (test songs, 13 Dec 2026).

The derivation is I1_the_tune_carries_its_own_frame.md beside this file. No song is read here:
`selftest` runs on made-up tunes only, and `exchange_check` checks step 6's numerical claim on
made-up openings.

A tune is a list of notes (midi, dur) with dur in beats (any unit; only ratios matter), and a
list of declared key regions [(first note index, tonic pitch class 0-11, mode 'major'|'minor')].

Per note i, inside its region:
  h_i    the duration-weighted pitch-class histogram of the region's notes up to i
         (MEMORY="cumulative", the primary reading), or with each note's weight decayed by
         2**(-(t_i - t_j)/HALF_LIFE_S) (MEMORY="leaky", a secondary reading; needs onsets in seconds)
  r_k(i) Pearson correlation of h_i with key k's Krumhansl-Kessler profile (24 keys)
  M_i    r_F(i) - max over k != F of r_k(i), F the declared key: the frame's margin
Per region:
  L      the first i with M_i > 0 at or after the region's N_MIN-th note (the lock); None if none
  FLIPS  runs of N_MIN or more consecutive notes after L with M_i <= 0 (the frame lost after it was
         held): losing a key is taken to need as many notes as gaining one (stated, not read)
  EARLY  identity bits spent before the lock over the region's identity bits, where a note's
         identity bits are d = -log2 q_F(pc), q_F the declared key's profile normalised to sum 1
"""
import itertools
import math
import random
import sys

KK_MAJOR = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
KK_MINOR = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
HALF_LIFE_S = 6.0          # stated, not read (see the page); the leaky reading only
N_MIN = 4                  # listeners often establish tonic and mode within the first four notes (Cohen 1991)
KEYS = [(t, m) for m in ("major", "minor") for t in range(12)]


def profile(tonic, mode):
    base = KK_MAJOR if mode == "major" else KK_MINOR
    return [base[(pc - tonic) % 12] for pc in range(12)]


def pearson(a, b):
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    va = sum((x - ma) ** 2 for x in a)
    vb = sum((y - mb) ** 2 for y in b)
    if va == 0 or vb == 0:
        return 0.0
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(va * vb)


PROFILES = {k: profile(*k) for k in KEYS}


def margins(notes, tonic, mode, memory="cumulative", onsets=None):
    """M_i for every note of one region."""
    F = (tonic, mode)
    out = []
    for i in range(len(notes)):
        h = [0.0] * 12
        for j in range(i + 1):
            w = notes[j][1]
            if memory == "leaky":
                w *= 2 ** (-(onsets[i] - onsets[j]) / HALF_LIFE_S)
            h[notes[j][0] % 12] += w
        r = {k: pearson(h, PROFILES[k]) for k in KEYS}
        out.append(r[F] - max(v for k, v in r.items() if k != F))
    return out


def identity_bits(pc, tonic, mode):
    p = profile(tonic, mode)
    return -math.log2(p[pc % 12] / sum(p))


def region_reading(notes, tonic, mode, memory="cumulative", onsets=None):
    M = margins(notes, tonic, mode, memory, onsets)
    L = next((i for i, m in enumerate(M) if i >= N_MIN - 1 and m > 0), None)
    flips = []
    if L is not None:
        run = []
        for i in range(L + 1, len(M) + 1):
            if i < len(M) and M[i] <= 0:
                run.append(i)
                continue
            if len(run) >= N_MIN:
                flips.append(run[0])
            run = []
    d = [identity_bits(n[0], tonic, mode) for n in notes]
    early = (sum(d[:L]) / sum(d)) if (L is not None and sum(d) > 0) else None
    return {"M": M, "L": L, "FLIPS": flips, "EARLY": early}


def tune_reading(notes, regions, memory="cumulative", onsets=None):
    """regions: [(first index, tonic, mode)], in order; each runs to the next's first index."""
    out = []
    for r, (start, tonic, mode) in enumerate(regions):
        end = regions[r + 1][0] if r + 1 < len(regions) else len(notes)
        ons = onsets[start:end] if onsets else None
        rd = region_reading(notes[start:end], tonic, mode, memory, ons)
        rd["start"] = start
        out.append(rd)
    return out


def exchange_check(trials=200, seed=7, length=6):
    """Step 6: on made-up diatonic openings in C major, does putting the most stable notes first
    reach the least identity spent before the lock (the best over every order)?"""
    rng = random.Random(seed)
    dia = [0, 2, 4, 5, 7, 9, 11]

    def spent(order):
        notes = [(60 + pc, 1.0) for pc in order]
        rd = region_reading(notes, 0, "major")
        if rd["L"] is None:
            return None
        return sum(identity_bits(pc, 0, "major") for pc in order[:rd["L"]])

    can, hit, never = 0, 0, 0
    for _ in range(trials):
        ms = [rng.choice(dia) for _ in range(length)]
        vals = [s for s in (spent(p) for p in set(itertools.permutations(ms))) if s is not None]
        if not vals:
            never += 1
            continue
        can += 1
        srt = sorted(ms, key=lambda pc: identity_bits(pc, 0, "major"))
        s = spent(srt)
        hit += s is not None and abs(s - min(vals)) < 1e-9
    return {"openings": trials, "can_lock": can, "never_lock": never, "stable_first_is_best": hit}


def selftest():
    C = [(60, 1), (64, 1), (67, 1), (60, 2), (62, 1), (64, 1), (65, 1), (67, 2), (69, 1), (67, 1), (65, 1), (64, 1), (62, 1), (60, 2)]
    reg = [(0, 0, "major")]
    a = tune_reading(C, reg)[0]
    assert a["L"] is not None and a["L"] <= 3 and a["FLIPS"] == [], a
    # 1. transposition: the tune and its declared key moved together leave every margin unchanged
    T = [(m + 5, d) for m, d in C]
    b = tune_reading(T, [(0, 5, "major")])[0]
    assert all(abs(x - y) < 1e-12 for x, y in zip(a["M"], b["M"])), "transposition"
    # 2. tempo: every duration scaled leaves the cumulative margins unchanged
    S = [(m, d * 1.7) for m, d in C]
    c = tune_reading(S, reg)[0]
    assert all(abs(x - y) < 1e-12 for x, y in zip(a["M"], c["M"])), "tempo"
    # 3. the leaky reading is not tempo-invariant: slower, the early notes fade before the lock
    on = [0.0]
    for _, d in C[:-1]:
        on.append(on[-1] + d * 0.5)
    slow = [t * 4 for t in on]
    f = region_reading(C, 0, "major", "leaky", on)["M"]
    s = region_reading(C, 0, "major", "leaky", slow)["M"]
    assert any(abs(x - y) > 1e-6 for x, y in zip(f, s)), "leaky reading should depend on tempo"
    # 4. the same departure (F#, against C major's frame) before the lock and after it
    early = [(66, 1), (60, 1), (64, 1), (67, 1)] + C[3:]
    late = C[:10] + [(66, 1)] + C[10:]
    e = tune_reading(early, reg)[0]
    l = tune_reading(late, reg)[0]
    assert e["L"] is not None and e["L"] > a["L"], (e["L"], a["L"])
    assert l["FLIPS"] == [] and l["L"] == a["L"], l["FLIPS"]
    # 5. a C major frame never held: the notes of G major with F# throughout
    G = [(67, 1), (71, 1), (74, 1), (66, 1), (67, 2), (69, 1), (71, 1), (74, 2)]
    g = tune_reading(G, reg)[0]
    assert g["L"] is None, g["L"]
    # 6. identity bits: the tonic carries the fewest, a chromatic tone more
    assert identity_bits(0, 0, "major") < identity_bits(4, 0, "major") < identity_bits(6, 0, "major")
    # 7. no lock on fewer than N_MIN notes: a lone tonic (M +0.0003) does not lock
    one = region_reading([(60, 1), (60, 1), (60, 1)], 0, "major")
    assert one["L"] is None, one["L"]
    # 8. the tonic then the fourth, sixth or leading note is not a flip
    for pc in (5, 9, 11):
        t = [(60, 1), (60 + pc, 1)] + C[2:]
        assert tune_reading(t, reg)[0]["FLIPS"] == [], pc
    print("selftest: 8 of 8 passed (made-up tunes only)")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "exchange":
        print(exchange_check())
    else:
        selftest()
