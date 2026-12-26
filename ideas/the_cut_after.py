"""Research vectors, 25 Dec: the Job B cut as it would stand after the reading. It joins two pieces.
- The revised return: running-mean pitch classes, a new class only beyond R = 50 cents, re-snapped and re-read at
  every note. Figures are compared by snapped intervals (within 2 x 20 cents) and length kinds.
- "Long" and "silence" against the beat found from seconds (the_beat_check.find_beat) on the notes heard so far, in
  place of a median. A note is long if its kind is longer than the beat; a silence is a rest of at least one beat.
Read one-way; the ends heard are the last reading. Songs 1-7 clean and sung +-0..50 cents.
Touches no wrapper, runs on no instrument."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    from one_page_check import kinds
    from the_beat_check import find_beat
    from the_return import K
    from the_return_cents import TOL
    from the_return_revised import classes_at, resnap, R
    from the_return_cents_noise import sing, flat, steps_ends, W
    from one_way_frame import song1, song2, song4, song5, song6, song7
SEC = 0.5
def beat_of(notes):
    if len(notes) < 3: return None
    lines, cur = [], []
    for d, c, r in notes:
        cur.append((d * SEC, c))
        if r > 0: lines.append((cur, r * SEC)); cur = []
    if cur: lines.append((cur, 0.0))
    (_, P, _, _), _ = find_beat(lines); return P / SEC              # in beats
def cut_once(notes):
    P = beat_of(notes); kl = kinds([d for d, _, _ in notes]); q = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    ivs = lambda i: [notes[i + j + 1][1] - notes[i + j][1] for j in range(K - 1)]
    lens = lambda i: tuple(q(notes[i + j][0]) for j in range(K))
    same = lambda a, b: lens(a) == lens(b) and all(abs(x - y) <= 2 * TOL for x, y in zip(ivs(a), ivs(b)))
    ends, why, s = [], [], 0
    for i, (d, c, r) in enumerate(notes):
        if P and (q(d) > P * 1.05 or r >= P * 0.95):
            ends.append(i); why.append("long" if q(d) > P * 1.05 else "silence"); s = i + 1
        elif i + 1 > s + K - 1 and s + K <= len(notes) and i + 1 + K <= len(notes) and same(i + 1, s):
            ends.append(i); why.append("return"); s = i + 1
    if not ends or ends[-1] != len(notes) - 1: ends.append(len(notes) - 1); why.append("the end")
    return ends, why
def cut_after(notes):
    prev, rev = set(), 0
    for t in range(1, len(notes) + 1):
        part = notes[:t]; e, _ = cut_once(resnap(part, classes_at(part)))
        a = {x for x in e if x < t - 1}; rev += len((a ^ prev) - ((a - prev) & {t - 2})); prev = a
    e, why = cut_once(resnap(notes, classes_at(notes)))
    return e, why, rev
if __name__ == "__main__":
    songs = (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7))
    print("clean: lines found - steps (whole tune) / after; signs used; ends revised in the hearing")
    base = {}
    for name, s in songs:
        e, why, rev = cut_after(flat(sing(s, 0, 1))); base[name] = e
        print(f"song {name}: {len(steps_ends(sing(s, 0, 1)))} / {len(e)}; {', '.join(sorted(set(why)))}; {rev} revised")
    print("\nsingings agreeing with the clean ends, of 10: steps / after [mean ends revised a singing]")
    print("song   " + "  ".join(f"  +-{w:>2}c     " for w in W))
    for name, s in songs:
        bs = steps_ends(sing(s, 0, 1)); row = []
        for w in W:
            ks = ka = rv = 0
            for seed in range(1, 11):
                sc = sing(s, w, seed); e, _, n = cut_after(flat(sc)); ka += e == base[name]; rv += n
                try: ks += steps_ends(sc) == bs
                except Exception: pass
            row.append(f"{ks:>2}/{ka:<2}[{rv / 10:.1f}]")
        print(f"{name:6s} " + "  ".join(row))
