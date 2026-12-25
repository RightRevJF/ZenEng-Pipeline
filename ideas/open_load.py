"""Research vectors, Job B (24 Dec): the load of open groups, in slots and seconds, from the notes.
Told: notes (onset, length in beats, pitch in scale steps), the song's line ends, and the tempo.
Found: when each line's end becomes certain, the stanzas, the open load s(t). Nothing fitted; no constant but the
song's own median note length. Made-up song only."""
import statistics
def lines_of(spec):
    """spec: list of lines, each (notes, rest_after) with notes = [(len, pitch)]; returns lines of (onset, len, pitch)"""
    out, t = [], 0.0
    for notes, rest in spec:
        ln = []
        for d, p in notes: ln.append((t, d, p)); t += d
        out.append((ln, rest)); t += rest
    return out, t
def reverse(spec):
    """the true reverse: lines last to first, each line's notes last to first. The silence between two lines stays
    between the same two lines; the silence after the last line becomes a silence before the first, and is dropped."""
    n = len(spec); r = [rest for _, rest in spec]
    return [(list(reversed(spec[n - 1 - i][0])), r[n - 2 - i] if i < n - 1 else 0.0) for i in range(n)], r[-1]
def commits(spec, lead=0.0):
    L, T = lines_of(spec)
    dmed = statistics.median(d for ln, r in L for (_, d, _) in ln)
    peaks = [max(p for _, _, p in ln) for ln, r in L]
    out = []                                  # per line: (start, last-note end, commit time, cue, stanza-closing?)
    for i, (ln, rest) in enumerate(L):
        start, end = ln[0][0], ln[-1][0] + ln[-1][1]
        c, cue, stanza = None, None, False
        o, d, p = ln[-1]
        if d > dmed: c, cue = o + dmed, "long"                                 # (a) outlasted the usual note
        if rest >= dmed and (c is None or end + dmed < c): c, cue, stanza = end + dmed, "silence", True   # (b)
        if c is None and i + 1 < len(L):
            nxt = [n for n in L[i + 1][0] if n[2] > peaks[i]]                     # (c) the first note over this line's peak
            if nxt: c, cue, stanza = nxt[0][0], "reset", True
            nl = L[i + 1][0]; K = 3                                                # (e) the return: the next line begins with this one's
            fig = lambda l: (tuple(b[2] - a[2] for a, b in zip(l[:K], l[1:K])), tuple(x[1] for x in l[:K]))
            if len(ln) >= K and len(nl) >= K and fig(nl) == fig(ln):              #     opening figure; certain once it has sounded
                cr = nl[K - 1][0] + nl[K - 1][1]
                if c is None or cr < c: c, cue, stanza = cr, "return", False
        if rest >= dmed: stanza = True                                         # a silence closes a stanza, whichever cue decided the line
        out.append([start, end, c, cue, stanza])
    for i in range(len(out) - 1, -1, -1):                                       # (d) uncommitted: held until the next commit
        if out[i][2] is None: out[i][2] = out[i + 1][2] if i + 1 < len(out) else T; out[i][3] = "held on"
    return out, T
def load(spec, tempo=120.0):
    out, T = commits(spec); sec = 60.0 / tempo
    # stanzas: open at a line's start after a stanza-closing commit (or at the first line), close at the next one
    st, a = [], out[0][0]
    for s, e, c, cue, closes in out:
        if closes: st.append((a, c)); a = None
        if a is None: a = None
    starts = [out[0][0]] + [out[i + 1][0] for i in range(len(out) - 1) if out[i][4]]
    ends = [o[2] for o in out if o[4]]
    if len(ends) < len(starts): ends.append(T)
    stanzas = list(zip(starts, ends))
    groups = [(s, c) for s, e, c, cue, cl in out] + stanzas
    held = sum(c - s for s, c in groups) * sec
    grid = [k * 0.25 for k in range(int(T * 4) + 1)]
    peak = max(sum(1 for s, c in groups if s <= t < c) for t in grid)
    lag = sum(max(0.0, o[2] - o[1]) for o in out) * sec
    return out, stanzas, held, held / (T * sec), peak, lag, T * sec
def show(name, spec):
    out, st, held, omega, peak, lag, Ts = load(spec)
    print(f"== {name}: length {Ts:.1f} s")
    for i, (s, e, c, cue, cl) in enumerate(out):
        print(f"  line {i+1}: starts {s:4.1f}  last note ends {e:4.1f}  certain at {c:4.1f} by {cue:8s} open {c-s:3.1f} beats{'  (closes a stanza)' if cl else ''}")
    print(f"  stanzas found: {[(a, b) for a, b in st]}")
    print(f"  held {held:.2f} slot-seconds; mean load {omega:.2f} slots; peak {peak}; uncertain-end time {lag:.2f} s")
    return held
ln = lambda p: ([(1, p - 1), (1, p), (2, p - 2)], 0.0)
short = lambda p: ([(1, p), (1, p - 1)], 2.0)
song = [ln(7), ln(6), ln(5), short(4), ln(8), ln(6), ln(5), short(3)]
if __name__ == "__main__":
    f = show("forward", song)
    rspec, lead = reverse(song)
    b = show("true reverse (the silence before the song's first line is dropped)", rspec)
    print(f"arrow: held backwards / held forwards = {b / f:.2f}")
