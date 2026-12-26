"""one_state_nest.py: units made of units, in the one listener (made-up tunes only).

Two levels.  A FIGURE is made of notes; a LINE is made of figures.  Every reading is counted:
each gap between notes is no cut, a figure's end, or a line's end (3 ** (n - 1) readings).

  a figure met before   count / (F + 1)                      F = figures met so far
  a new figure          1 / (F + 1), then each note log2 K, then one bit a note for goes on / ends
  a line met before     count / (L + 1)                      L = lines met so far; its figures are not paid again
  a new line            1 / (L + 1), then each of its figures, then one bit a figure for goes on / ends

No changes and no signs here: this asks only what the nest does by cost alone.
K and the prices are stated for the worked example, not fitted.  No song is opened.
"""
import itertools, math

K = 4
BOUND = None      # the present's bound, in bits: a new figure dearer than this cannot be held open
                  # (None = no bound).  Stated for the example; C_hold is test songs' and is not measured.


def chance(lines):
    """lines: a list of lines, each a tuple of figures, each a tuple of notes."""
    fig, F, lin, L, p = {}, 0, {}, 0, 1.0
    for line in lines:
        p_old = lin.get(line, 0) / (L + 1)
        # as a new line: its figures in turn
        f2, F2, p_new = dict(fig), F, 1.0 / (L + 1)
        for f in line:
            new_bits = len(f) * (math.log2(K) + 1)
            pf = f2.get(f, 0) / (F2 + 1)
            if BOUND is None or new_bits <= BOUND:
                pf += (1.0 / (F2 + 1)) * K ** -len(f) * 0.5 ** len(f)
            p_new *= pf * 0.5
            f2[f] = f2.get(f, 0) + 1; F2 += 1
        p *= p_old + p_new
        if p_new >= p_old:
            fig, F = f2, F2           # heard as new: its figures enter the store
        lin[line] = lin.get(line, 0) + 1; L += 1
    return p


def readings(tune):
    n = len(tune)
    for gaps in itertools.product((0, 1, 2), repeat=n - 1):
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


def show(name, tune, top=3):
    rows = [(chance(lines), gaps, lines) for gaps, lines in readings(tune)]
    z = sum(r[0] for r in rows)
    rows.sort(reverse=True)
    H = -sum((r[0] / z) * math.log2(r[0] / z) for r in rows if r[0] > 0)
    n = len(tune)
    any_cut = [sum(r[0] for r in rows if r[1][i]) / z for i in range(n - 1)]
    line_cut = [sum(r[0] for r in rows if r[1][i] == 2) / z for i in range(n - 1)]
    print("\n%s   tune %s   (| a figure's end, || a line's end)" % (name, " ".join(map(str, tune))))
    print("   all readings: %.3f bits; pending %.3f" % (-math.log2(z), H))
    for c, gaps, lines in rows[:top]:
        print("   %7.3f bits  chance %.2f   %s" % (-math.log2(c), c / z, text(lines)))
    print("   chance of any cut at each gap:    " + " ".join("%.2f" % x for x in any_cut))
    print("   chance of a line's end at each gap: " + " ".join("%.2f" % x for x in line_cut))
    return -math.log2(z)


if __name__ == "__main__":
    # by hand (THE_ONE_STATE.md): 0 1 2 3 0 1 2 3 read two ways
    one = [((0, 1, 2, 3),), ((0, 1, 2, 3),)]
    two = [((0, 1), (2, 3)), ((0, 1), (2, 3))]
    print("by hand: a line of one figure, twice: %.3f bits; a line of two figures, twice: %.3f bits"
          % (-math.log2(chance(one)), -math.log2(chance(two))))
    show("1  a half that comes back whole (A B A B)", [0, 1, 2, 3, 0, 1, 2, 3])
    show("2  an opening that comes back (A B A C)", [0, 1, 2, 3, 0, 1, 3, 2])
    show("3  a figure twice, then the line again (A A B, A A B)", [0, 1, 0, 1, 2, 0, 1, 0, 1, 2])
    show("4  a line back, then its opening alone (A B, A B, A C)", [0, 1, 2, 3, 0, 1, 2, 3, 0, 1, 3])
    show("5  nothing comes back", [0, 2, 1, 3, 2, 0, 3, 1])
    BOUND = 9.0
    print("\n--- the same, when a new figure of more than 9 bits (three notes) cannot be held open ---")
    show("1  a half that comes back whole (A B A B)", [0, 1, 2, 3, 0, 1, 2, 3], top=4)
    show("5  nothing comes back", [0, 2, 1, 3, 2, 0, 3, 1], top=4)
