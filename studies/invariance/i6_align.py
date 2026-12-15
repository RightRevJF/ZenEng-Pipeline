"""I6, the tune's own statistics mark its lines: the quantity, coded exactly (test songs, 14 Dec 2026).

The derivation is I6_the_tune_marks_its_own_lines.md beside this file. No song is read here:
`selftest` runs on made-up songs only.

A song is a list of sung notes in order, each a dict: midi, line (index). Key regions as in I1:
[(first note index, tonic pitch class, 'major'|'minor')].

  d_j     the note's scale degree: (midi - tonic of the key in force) mod 12
  TP      the song's own transitional probabilities between degrees, from its whole length:
          TP(x -> y) = count(x then y) / count(x followed by anything)   (no smoothing is needed:
          every transition read was observed)
  s_j     the surprisal of note j's arrival, -log2 TP(d_{j-1} -> d_j), for j >= 1
  BOUNDARY transitions: j is the first note of a line (not the song's first note)
  INSIDE transitions:   every other j >= 1
  ALIGN   the probability that a boundary transition is more surprising than an inside one,
          ties counted half (the Mann-Whitney AUC); None with fewer than MIN_STARTS boundaries
"""
import math

MIN_STARTS = 4   # stated, not read: fewer line starts give no reading


def degrees(notes, regions):
    out = []
    for i, n in enumerate(notes):
        tonic = regions[0][1]
        for r in regions:
            if r[0] <= i:
                tonic = r[1]
        out.append((n["midi"] - tonic) % 12)
    return out


def surprisals(notes, regions):
    d = degrees(notes, regions)
    pair, first = {}, {}
    for a, b in zip(d, d[1:]):
        pair[(a, b)] = pair.get((a, b), 0) + 1
        first[a] = first.get(a, 0) + 1
    return [None] + [-math.log2(pair[(a, b)] / first[a]) for a, b in zip(d, d[1:])]


def align(notes, regions):
    s = surprisals(notes, regions)
    bnd = [s[j] for j in range(1, len(notes)) if notes[j]["line"] != notes[j - 1]["line"]]
    ins = [s[j] for j in range(1, len(notes)) if notes[j]["line"] == notes[j - 1]["line"]]
    if len(bnd) < MIN_STARTS or not ins:
        return {"ALIGN": None, "boundaries": len(bnd)}
    wins = sum((b > i) + 0.5 * (b == i) for b in bnd for i in ins)
    return {"ALIGN": wins / (len(bnd) * len(ins)), "boundaries": len(bnd),
            "mean_boundary": sum(bnd) / len(bnd), "mean_inside": sum(ins) / len(ins)}


# ---------------------------------------------------------------------------------------------
def _song(lines):
    return [{"midi": p, "line": li} for li, ps in enumerate(lines) for p in ps]


def selftest():
    import random
    reg = [(0, 0, "major")]
    # three "tone words" (Saffran-like): each line is one word, sung in shuffled order
    W = {"a": [60, 62, 64], "b": [65, 67, 69], "c": [71, 61, 66]}   # disjoint degrees
    rng = random.Random(1)
    order = [rng.choice("abc") for _ in range(24)]
    song = _song([W[w] for w in order])
    r = align(song, reg)
    # 1. inside a word every transition is certain (TP 1); across words it is not: ALIGN 1
    assert r["ALIGN"] == 1.0, r
    # 2. the same notes, lines drawn across the words (each line ends one note into the next word): lower
    flat = [n["midi"] for n in song]
    shifted = [{"midi": p, "line": (k + 1) // 3} for k, p in enumerate(flat)]
    r2 = align(shifted, reg)
    assert r2["ALIGN"] < r["ALIGN"], (r2, r)
    # 3. transposition with its key: unchanged
    tr = [dict(n, midi=n["midi"] + 5) for n in song]
    assert align(tr, [(0, 5, "major")])["ALIGN"] == r["ALIGN"]
    # 4. too few line starts: no reading
    assert align(_song([W["a"], W["b"], W["c"]]), reg)["ALIGN"] is None
    # 5. ties count half: a song whose every transition is certain reads 0.5
    rep = _song([W["a"]] * 8)
    assert align(rep, reg)["ALIGN"] == 0.5, align(rep, reg)
    print("selftest: 5 of 5 passed (made-up songs only)")
    return r, r2


if __name__ == "__main__":
    print(selftest())
