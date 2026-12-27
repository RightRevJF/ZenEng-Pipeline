"""one_state_nest_changes.py: units made of units WITH the changes at both levels (made-up tunes only).
The reference count for the joined price research vectors asked for on 27 Dec 08:11 (step 3).

A FIGURE is made of notes.  Its chance is that of one_state_changes2.py:
    new: 1/(F+1), each note 1/K, a half a note for goes on / ends;
    met before: count/(F+1) times given(u | s): by places or by steps (half each); as it was 1/2, backwards, turned over,
    both 1/8 each; one note changed 1/8 (three notes or more).  The figure it came from takes the count.
A LINE is made of figures.
    new: 1/(L+1), then each figure as above, a half a figure for goes on / ends.  Its figures enter the figure store.
    met before: count/(L+1) times given_line(u | s).  Its figures are not paid again and their counts do not rise.
    given_line: the line's notes are met as a figure's would be (places or steps; as it was, backwards, turned over, both),
        with its cuts between figures in the same places (mirrored when backwards);
        or with ONE FIGURE CHANGED, 1/8: which figure, evenly, then that figure's own chance as above.
        A change must keep more than it changes: one figure changed needs a line of three figures or more.
Every reading is counted: each gap is no cut, a figure's end, or a line's end.  No signs, no bound.
K and the chances are those of THE_ONE_STATE section 7.  No song is opened.
"""
import itertools, math
import one_state_changes2 as C2

K = C2.K


def fig_chance(u, fig, F):
    """Chance of the next figure being u; returns (chance, the stored figure it most likely came from or None)."""
    new = (1.0 / (F + 1)) * K ** -len(u) * 0.5 ** len(u)
    p, best, best_p = new, None, 0.0
    for s, c in fig.items():
        ps = (c / (F + 1)) * C2.given(u, s)
        p += ps
        if ps > best_p:
            best, best_p = s, ps
    return p, (best if best_p > new else None)


def given_line(line, s, fig, F):
    """Chance of hearing `line` (a tuple of figures) when the stored line s is met again."""
    lens, slens = tuple(len(f) for f in line), tuple(len(f) for f in s)
    u, v = sum(line, ()), sum(s, ())
    p = 0.0
    if len(u) == len(v) and len(v) < C2.MIN_REL:
        p += 1.0 if (u == v and lens == slens) else 0.0
    elif len(u) == len(v):
        for way, pw in C2.WAYS:
            want = slens[::-1] if way in ("backwards", "both") else slens
            if lens != want:
                continue
            f = C2.form(v, way)
            if all(0 <= x < K for x in f) and u == f:
                p += 0.5 * pw
            n = C2.starts(C2.steps(f))
            if n and C2.steps(u) == C2.steps(f):
                p += 0.5 * pw / n
    if len(s) >= 3 and len(line) == len(s):
        diff = [i for i in range(len(s)) if line[i] != s[i]]
        if len(diff) == 1:
            p += (C2.P_ONE / len(s)) * fig_chance(line[diff[0]], fig, F)[0]
    return p


def chance(lines):
    fig, F, lin, L, p = {}, 0, {}, 0, 1.0
    for line in lines:
        f2, F2, p_new = dict(fig), F, 1.0 / (L + 1)
        for f in line:
            pf, src = fig_chance(f, f2, F2)
            p_new *= pf * 0.5
            key = src if src is not None else f
            f2[key] = f2.get(key, 0) + 1; F2 += 1
        p_old, best, best_p = 0.0, None, 0.0
        for s, c in lin.items():
            ps = (c / (L + 1)) * given_line(line, s, fig, F)
            p_old += ps
            if ps > best_p:
                best, best_p = s, ps
        p *= p_old + p_new
        if best is not None and best_p > p_new:
            lin[best] += 1                    # met again: the line it came from takes the count
        else:
            fig, F = f2, F2                   # heard as new: its figures enter the store
            lin[line] = lin.get(line, 0) + 1
        L += 1
    return p


def readings(tune):
    for gaps in itertools.product((0, 1, 2), repeat=len(tune) - 1):
        lines, line, start = [], [], 0
        for i, g in enumerate(gaps):
            if g:
                line.append(tuple(tune[start:i + 1])); start = i + 1
            if g == 2:
                lines.append(tuple(line)); line = []
        line.append(tuple(tune[start:])); lines.append(tuple(line))
        yield gaps, lines


def text(lines):
    return "  ||  ".join(" | ".join(" ".join(map(str, f)) for f in line) for line in lines)


def show(name, tune, top=2):
    rows = sorted(((chance(lines), gaps, lines) for gaps, lines in readings(tune)), reverse=True)
    z = sum(r[0] for r in rows)
    H = -sum((r[0] / z) * math.log2(r[0] / z) for r in rows if r[0] > 0)
    n = len(tune)
    any_cut = [sum(r[0] for r in rows if r[1][i]) / z for i in range(n - 1)]
    line_cut = [sum(r[0] for r in rows if r[1][i] == 2) / z for i in range(n - 1)]
    print("\n%s   tune %s" % (name, " ".join(map(str, tune))))
    print("   all readings %.6f bits; pending %.6f" % (-math.log2(z), H))
    for c, gaps, lines in rows[:top]:
        print("   %10.6f bits  chance %.4f   %s" % (-math.log2(c), c / z, text(lines)))
    print("   any cut:     " + " ".join("%.4f" % x for x in any_cut))
    print("   line's end:  " + " ".join("%.4f" % x for x in line_cut))


if __name__ == "__main__":
    show("1  a line of two figures, back as it was", [0, 1, 3, 2, 0, 1, 3, 2])
    show("2  the same, back moved a step up", [0, 1, 3, 2, 1, 2, 4, 3])
    show("3  the same, back backwards", [0, 1, 3, 2, 2, 3, 1, 0])
    show("4  a figure twice in a line, the line back", [0, 1, 0, 1, 3, 0, 1, 0, 1, 3])
    show("5  an opening figure back, moved, in a new line", [0, 1, 3, 2, 4, 1, 2, 4, 0, 0])
    show("6  three figures of two; the line back with its middle figure changed", [0, 1, 3, 2, 4, 4, 0, 1, 2, 0, 4, 4])
    show("7  nothing comes back", [0, 1, 4, 2, 1, 3, 3, 0])
    C2.MIN_REL = 3
    print("\n==== the stricter reading: by steps, backwards and turned over need three notes ====")
    show("1  a line of two figures, back as it was", [0, 1, 3, 2, 0, 1, 3, 2])
    show("5  an opening figure back, moved, in a new line", [0, 1, 3, 2, 4, 1, 2, 4, 0, 0])
    show("6  three figures of two; the line back with its middle figure changed", [0, 1, 3, 2, 4, 4, 0, 1, 2, 0, 4, 4])
    show("7  nothing comes back", [0, 1, 4, 2, 1, 3, 3, 0])
