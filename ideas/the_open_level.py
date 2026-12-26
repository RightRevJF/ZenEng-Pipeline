"""Research vectors, 26 Dec (OPEN_QUESTIONS 11, song 2): the beat's level carried OPEN while the notes do not settle
it. The level is scored as in the_beat_window.level_by_gaps. If the best level leads the next by less than one more
gap could undo (1/n of the fit, times the home weight), the level is open, and a note is long, or a rest a silence,
only if it is so under both levels. The speed is tracked as before (8 notes). Read on songs 1-7 under the four tempi.
Touches no wrapper, runs on no instrument."""
import io, contextlib, math, statistics as st
with contextlib.redirect_stdout(io.StringIO()):
    import the_beat_window as B
    from the_beat_check import w
    from one_page_check import kinds
    from the_cut_after import cut_after
    from the_cut_after_tempo import DRIFTS, drifted
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
OPEN_COUNT = [0, 0]
def levels(notes):
    on, t = [], 0.0
    for d, c, r in notes: on.append(t); t += (d + r) * B.SEC
    gaps = [b - a for a, b in zip(on, on[1:]) if b - a > 1e-6]
    if len(gaps) < 2: return [1.0]
    tat = min(kinds(gaps)); sc = []
    for k in (1, 2, 3, 4, 6, 8):
        P = k * tat
        fit = sum(1 for g in gaps if g >= 0.95 * P and abs(g / P - round(g / P)) <= 0.05 * max(1, round(g / P))) / len(gaps)
        sc.append((fit * w(P), P, w(P)))
    sc.sort(reverse=True); (s1, P1, w1), (s2, P2, w2) = sc[0], sc[1]
    open_ = s1 - s2 < w1 / len(gaps)
    return [P1 / B.SEC, P2 / B.SEC] if open_ else [P1 / B.SEC]
def cut_once_open(notes):
    L = levels(notes); kl = kinds([d for d, _, _ in notes]); cen = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    sc = [d / cen(d) for d, _, _ in notes]; speed = [st.median(sc[max(0, i - B.N + 1): i + 1]) for i in range(len(notes))]
    OPEN_COUNT[0] += len(L) > 1; OPEN_COUNT[1] += 1
    per = []
    for lv in L:
        B.BEATS = lambda ns, lv=lv: [lv * s for s in speed]
        per.append(B.cut_once(notes))
    if len(per) == 1: return per[0]
    agree = [(e, y) for e, y in zip(*per[0]) if e in set(per[1][0]) or y == "the end"]
    return [e for e, _ in agree], [y for _, y in agree]
def cut_open(notes):
    prev, rev = set(), 0
    for t in range(1, len(notes) + 1):
        part = notes[:t]; e, _ = cut_once_open(B.resnap(part, B.classes_at(part)))
        a = {x for x in e if x < t - 1}; rev += len((a ^ prev) - ((a - prev) & {t - 2})); prev = a
    e, why = cut_once_open(B.resnap(notes, B.classes_at(notes)))
    return e, why, rev
if __name__ == "__main__":
    print("same ends as the steady-tempo cut? and ends revised: tracked beat, level from gaps / the same with an open level read both ways")
    tot = [0, 0]
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        base = flat(sing(s, 0, 1)); e0, _, _ = cut_after(base); out = []
        for k, f in [("steady", lambda x: 1.0)] + list(DRIFTS.items()):
            n = drifted(base, f); eg, _, rg = B.cut_window(n, B.tracked_by_gaps); OPEN_COUNT[:] = [0, 0]; eo, _, ro = cut_open(n)
            tot[0] += eg == e0; tot[1] += eo == e0
            out.append(f"{k.split()[0]}: {'ok' if eg == e0 else 'X '}{rg:>2} / {'ok' if eo == e0 else 'X '}{ro:>2} (open {OPEN_COUNT[0]}/{OPEN_COUNT[1]})")
        print(f"song {name}: " + "; ".join(out))
    print(f"right of 24: tracked {tot[0]}, with the open level {tot[1]}")
