"""Research vectors, 25 Dec (OPEN_QUESTIONS 11): a beat that follows the tempo. Two changes to the_cut_after's use of
the beat, and nothing else.
- The beat at each note is found (the_beat_check.find_beat) over a window of the recent notes only, the last N = 8
  heard, not over the whole song. N = 8 is a reading, not sourced: about two bars of the made-up songs.
- Lengths and rests are read against that local beat and then as kinds. A note is long if its local-beat length is a
  kind above one beat. A rest is a silence if it is at least the one-beat kind. So rests are read as kinds, as lengths
  already are.
The return and the pitch classes are as in the_cut_after. Read on the drifts of the_cut_after_tempo.
A third reading, after the window failed: the beat TRACKED, its level from all the notes heard and only its speed
from the window (tracked_beats).
Touches no wrapper, runs on no instrument."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    from one_page_check import kinds
    from the_beat_check import find_beat
    from the_return import K
    from the_return_cents import TOL
    from the_return_revised import classes_at, resnap
    from the_cut_after import SEC, cut_after
    from the_cut_after_tempo import DRIFTS, drifted
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
N = 8
def local_beats(notes):
    out = []
    for i in range(len(notes)):
        win = notes[max(0, i - N + 1): i + 1]
        if len(win) < 3: out.append(None); continue
        lines, cur = [], []
        for d, c, r in win:
            cur.append((d * SEC, c))
            if r > 0: lines.append((cur, r * SEC)); cur = []
        if cur: lines.append((cur, 0.0))
        (_, P, _, _), _ = find_beat(lines); out.append(P / SEC)
    first = next((p for p in out if p), 1.0)
    return [p if p else first for p in out]
def tracked_beats(notes):
    """the beat's LEVEL is found from all the notes heard (as in the_cut_after); only its SPEED follows the recent
    notes: the local scale is the median, over the last N notes, of each length against its kind's centre."""
    import statistics as st
    with contextlib.redirect_stdout(io.StringIO()):
        from the_cut_after import beat_of
    P0 = beat_of(notes) or 1.0; kl = kinds([d for d, _, _ in notes])
    cen = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    sc = [d / cen(d) for d, _, _ in notes]
    return [P0 * st.median(sc[max(0, i - N + 1): i + 1]) for i in range(len(notes))]
def level_by_gaps(notes):
    """the beat's level from the GAPS between onsets, not from a grid: for each candidate P = k x the shortest gap kind,
    the share of gaps within 5% of a whole number of P, times the home weight w(P) at 0.6 s, as in find_beat. A gap is
    local, so a drifting tempo does not pile up against it."""
    with contextlib.redirect_stdout(io.StringIO()):
        from the_beat_check import w
    on, t = [], 0.0
    for d, c, r in notes: on.append(t); t += (d + r) * SEC
    gaps = [b - a for a, b in zip(on, on[1:]) if b - a > 1e-6]
    if len(gaps) < 2: return 1.0
    kl = kinds(gaps); tat = min(kl); best = None
    for k in (1, 2, 3, 4, 6, 8):
        P = k * tat
        fit = sum(1 for g in gaps if g >= 0.95 * P and abs(g / P - round(g / P)) <= 0.05 * max(1, round(g / P))) / len(gaps)
        sc = fit * w(P)
        if best is None or sc > best[0]: best = (sc, P)
    return best[1] / SEC
def tracked_by_gaps(notes):
    import statistics as st
    P0 = level_by_gaps(notes); kl = kinds([d for d, _, _ in notes])
    cen = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    sc = [d / cen(d) for d, _, _ in notes]
    return [P0 * st.median(sc[max(0, i - N + 1): i + 1]) for i in range(len(notes))]
BEATS = local_beats
def cut_once(notes):
    P = BEATS(notes)
    rel = [d / p for (d, _, _), p in zip(notes, P)]; kl = kinds(rel)
    q = lambda x: min(kl, key=lambda c: abs(math.log2(x / c)))
    one = q(1.0)                                         # the kind the local beat falls in
    ivs = lambda i: [notes[i + j + 1][1] - notes[i + j][1] for j in range(K - 1)]
    lens = lambda i: tuple(q(rel[i + j]) for j in range(K))
    same = lambda a, b: lens(a) == lens(b) and all(abs(x - y) <= 2 * TOL for x, y in zip(ivs(a), ivs(b)))
    ends, why, s = [], [], 0
    for i, (d, c, r) in enumerate(notes):
        lng = q(rel[i]) > one; sil = r > 0 and q(r / P[i]) >= one
        if lng or sil:
            ends.append(i); why.append("long" if lng else "silence"); s = i + 1
        elif i + 1 > s + K - 1 and s + K <= len(notes) and i + 1 + K <= len(notes) and same(i + 1, s):
            ends.append(i); why.append("return"); s = i + 1
    if not ends or ends[-1] != len(notes) - 1: ends.append(len(notes) - 1); why.append("the end")
    return ends, why
def cut_window(notes, beats=None):
    global BEATS
    if beats: BEATS = beats
    prev, rev = set(), 0
    for t in range(1, len(notes) + 1):
        part = notes[:t]; e, _ = cut_once(resnap(part, classes_at(part)))
        a = {x for x in e if x < t - 1}; rev += len((a ^ prev) - ((a - prev) & {t - 2})); prev = a
    e, why = cut_once(resnap(notes, classes_at(notes)))
    return e, why, rev
if __name__ == "__main__":
    print("same ends as the_cut_after at a steady tempo? and ends revised: whole-song beat / beat found in a window / beat tracked (level from all, speed from the window) / tracked, its level from the gaps")
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        base = flat(sing(s, 0, 1)); e0, _, _ = cut_after(base); out = []
        for k, f in [("steady", lambda x: 1.0)] + list(DRIFTS.items()):
            n = drifted(base, f); ea, _, ra = cut_after(n); ew, _, rw = cut_window(n, local_beats); et, _, rt = cut_window(n, tracked_beats); eg, _, rg = cut_window(n, tracked_by_gaps)
            out.append(f"{k}: {'ok' if ea == e0 else 'X '}{ra:>2} / {'ok' if ew == e0 else 'X '}{rw:>2} / {'ok' if et == e0 else 'X '}{rt:>2} / {'ok' if eg == e0 else 'X '}{rg:>2}")
        print(f"song {name} ({len(e0)} lines): " + "; ".join(out))
