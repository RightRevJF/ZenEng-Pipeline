"""Research vectors, Job B, 25 Dec (OPEN_QUESTIONS 10): the return compared by INTERVALS IN CENTS, within the ear's
20 cents, not by steps on a frame. Then the return needs no frame and is one-way: an interval already heard does not
move when a new pitch class arrives. Lengths are compared as kinds, as before; long notes and silences as before.
Compared, on songs 1, 2, 4, 5, 6 and 7 sung in a major frame (within +-12 cents), with the ends the whole-tune frame
finds (the_return.cut_with_return on steps) and the ends the one-way frame finds. Touches no wrapper."""
import io, contextlib, math, statistics as st
with contextlib.redirect_stdout(io.StringIO()):
    from one_page_check import kinds
    from the_return import cut_with_return, K
    from the_frame_check import in_cents, to_steps, MAJOR
    from one_way_frame import song1, song2, song4, song5, song6, song7, one_way_steps
TOL = 20.0
def cut_with_return_cents(notes):
    """notes: [(length, cents, rest after)]; as cut_with_return, but a figure is its intervals in cents (equal within
    2 x 20 cents, since each of its two notes may sit 20 cents off) and its lengths as kinds"""
    kl = kinds([d for d, _, _ in notes]); q = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    med = st.median([q(d) for d, _, _ in notes])
    ivs = lambda i: [notes[i + j + 1][1] - notes[i + j][1] for j in range(K - 1)]
    lens = lambda i: tuple(q(notes[i + j][0]) for j in range(K))
    same = lambda a, b: lens(a) == lens(b) and all(abs(x - y) <= 2 * TOL for x, y in zip(ivs(a), ivs(b)))
    ends, why, s, i = [], [], 0, 0
    while i < len(notes):
        d, c, r = notes[i]
        if q(d) > med or r >= med:
            ends.append(i); why.append("long" if q(d) > med else "silence"); s = i + 1
        elif i + 1 > s + K - 1 and s + K <= len(notes) and i + 1 + K <= len(notes) and same(i + 1, s):
            ends.append(i); why.append("return"); s = i + 1
        i += 1
    if not ends or ends[-1] != len(notes) - 1: ends.append(len(notes) - 1); why.append("the end")
    return ends, why
def ends_of(lines): return [sum(len(l) for l, r in lines[:j + 1]) - 1 for j in range(len(lines))]
for name, s in (("song 1", song1), ("song 2", song2), ("song 4", song4), ("song 5", song5), ("song 6", song6), ("song 7", song7)):
    sc = in_cents(s, MAJOR)
    whole, _ = to_steps(sc); w = [(d, p, r if j == len(ln) - 1 else 0.0) for ln, r in whole for j, (d, p) in enumerate(ln)]
    cents = [(d, c, r if j == len(ln) - 1 else 0.0) for ln, r in sc for j, (d, c) in enumerate(ln)]
    e_whole = ends_of(cut_with_return(w)[0]); e_one = ends_of(cut_with_return(one_way_steps(sc))[0]); e_c, why = cut_with_return_cents(cents)
    tag = "the same as the whole-tune frame" if e_c == e_whole else "DIFFERS from the whole-tune frame"
    print(f"{name}: whole-tune frame {len(e_whole)} lines; one-way frame {len(e_one)}; intervals in cents {len(e_c)} ({', '.join(sorted(set(why)))}), {tag}")
