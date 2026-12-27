"""Research vectors, 26 Dec (ORDER_one_listener step 3, my part): the one rule for line ends as a clean module, for
the one instrument. Touches no gated file. Features come from sound only: onsets, lengths and cents.
- the beat: TRACKED (the_beat_window.tracked_by_gaps: its level from the gaps between onsets, its speed from the last
  8 notes), not the rigid grid;
- pitch: classes as running means, one-way, a new class beyond half a semitone (the_return_revised);
- lengths and rests: read against the local beat as kinds; a note is "long" if its kind is above one beat, a rest is a
  "silence" if it is at least one beat;
- (with --open) the beat's level carried OPEN while the gaps do not settle it, signs read under both levels;
- the cut: the code length of the cut song under a lexicon of lines, with figure-level units (a new line named as a
  pointer to a known opening plus the rest), less the learned log-odds of the two signs, learned with half counts
  from the cuts, nothing told about them (n0 = 0); exact ties broken where the next note is least foretold (the tie
  rule; entropy_check's model, which never sees a cut).
cut(notes) -> (ends, weights). notes = [(length in beats at the nominal tempo or seconds/0.5, cents, rest after)]."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    from one_page_check import kinds
    from the_beat_window import tracked_by_gaps
    from the_return_revised import classes_at, resnap
    from entropy_check import entropies
    from the_one_rule2 import weights_prior
    import the_one_rule6 as R6
def features(notes):
    P = tracked_by_gaps(notes); rel = [d / p for (d, _, _), p in zip(notes, P)]; kl = kinds(rel)
    q = lambda x: min(kl, key=lambda c: abs(math.log2(x / c))); one = q(1.0)
    cl = sorted(classes_at(notes)); sn = resnap(notes, classes_at(notes))
    idx = lambda c: min(range(len(cl)), key=lambda k: min(abs(c % 1200 - cl[k]), 1200 - abs(c % 1200 - cl[k])))
    sym = [(idx(c), q(x)) for (d, c, r), x in zip(sn, rel)]
    sg = [{"long": q(x) > one, "silence": r > 0 and q(r / p) >= one} for (d, c, r), x, p in zip(notes, rel, P)]
    return sym, sg, len(cl), len(kl)
def features_open(notes):
    """as features, but the beat's level is carried OPEN while its lead is under what one more gap could undo
    (the_open_level.levels); while open, a note is long, or a rest a silence, only if it is so under both levels"""
    import statistics as st
    with contextlib.redirect_stdout(io.StringIO()):
        from the_open_level import levels
        from the_beat_window import N as WIN
    L = levels(notes); kl0 = kinds([d for d, _, _ in notes]); cen = lambda d: min(kl0, key=lambda c: abs(math.log2(d / c)))
    sc = [d / cen(d) for d, _, _ in notes]; speed = [st.median(sc[max(0, i - WIN + 1): i + 1]) for i in range(len(notes))]
    per = []
    for lv in L:
        P = [lv * v for v in speed]; rel = [d / p for (d, _, _), p in zip(notes, P)]; kl = kinds(rel)
        q = lambda x, kl=kl: min(kl, key=lambda c: abs(math.log2(x / c))); one = q(1.0)
        per.append(([{"long": q(x) > one, "silence": r > 0 and q(r / p) >= one} for (d, c, r), x, p in zip(notes, rel, P)], rel, q))
    sg = [{k: all(pp[0][i][k] for pp in per) for k in ("long", "silence")} for i in range(len(notes))]
    rel, q = per[0][1], per[0][2]
    cl = sorted(classes_at(notes)); sn = resnap(notes, classes_at(notes))
    idx = lambda c: min(range(len(cl)), key=lambda k: min(abs(c % 1200 - cl[k]), 1200 - abs(c % 1200 - cl[k])))
    sym = [(idx(c), q(x)) for (d, c, r), x in zip(sn, rel)]
    return sym, sg, len(cl), len(set(q(x) for x in rel))
FEATURES = features_open      # the open level is the default (18 of 18 under drift); features alone is the tracked beat without it
def cut(notes):
    n = len(notes); w = {"long": 0.0, "silence": 0.0}; R6.C_HOLD = float("inf"); R6.EPS = 1e-3
    for t in range(2, n + 1):
        s2, g2, c2, k2 = FEATURES(notes[:t]); out = R6.best_cut6(s2, g2, c2, k2, w, entropies(s2)); w = weights_prior(g2, out[1][:-1], t, 0)
    sym, sg, ncl, nk = FEATURES(notes); out = R6.best_cut6(sym, sg, ncl, nk, w, entropies(sym))
    return out[1], w
if __name__ == "__main__":
    with contextlib.redirect_stdout(io.StringIO()):
        from the_cut_after_tempo import DRIFTS, drifted
        from the_return_cents_noise import sing, flat
        from one_way_frame import song1, song2, song4, song5, song6, song7
    import sys
    if "--closed" in sys.argv: FEATURES = features
    print("(beat level carried open)" if FEATURES is features_open else "(tracked beat)")
    print("self-test: one_listener_cut against the_one_rule6 (rigid beat), clean; then the three drifts (same as its own clean ends?)")
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        base = flat(sing(s, 0, 1)); e, w = cut(base); e6, _ = R6.one_rule6(base, False)
        dr = ["ok" if cut(drifted(base, f))[0] == e else "X" for f in DRIFTS.values()]
        print(f"song {name}: {[x + 1 for x in e]} {'= the_one_rule6' if e == e6 else 'DIFFERS from the_one_rule6 ' + str([x + 1 for x in e6])}; "
              f"long {w['long']:+.1f}, silence {w['silence']:+.1f}; drifts {' '.join(dr)}")
