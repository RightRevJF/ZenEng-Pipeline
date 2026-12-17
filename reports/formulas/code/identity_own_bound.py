"""OWN AND BOUND: IDENTITY.md section 8's quantity as code that takes a record and a world (formulas window, 16 Dec 2026).
Step 0 of test songs' WHOLE_SONG_YARDSTICK.md. Higher means more itself. Nothing is fitted to a song.

    I(x | W) = the bits a song saves on itself beyond what the world saves on it,
               counted over its distinct lines, each bit of matter credited once however many lines carry it.

Inputs
  lines ... the song's sung lines, each a list of (onset_beats, duration_beats, midi)    [as identity_quantity.py takes]
  world ... a list of other songs, each a list of lines in the same form. REQUIRED: with no world this is a measure of
            the song alone, and by IDENTITY.md section 0 such a measure can be a recipe.

Each term
  token ......... a note as (move in semitones from the note before it in the line, its length in quarter beats).
                  The first note of a line is ("start", length). So a transposed line is the same line, onsets and
                  rests are not read, and tempo is not read (beats, not seconds).
  line type ..... a line's tokens. Each distinct type is taken once (a literal return adds nothing).
  w(t) .......... the length of the longest stretch through token t that is found anywhere in the world.
  a(t) .......... the same, found in a DIFFERENT line type of this song.
  m(t) .......... the carriers of the token's matter: this line, and each other line type of the song that explains the
                  token more cheaply than the world does.
  cost .......... a token in a stretch of length L found in a pool of N tokens costs log2(N) / L bits (one pointer shared
                  over L tokens), or PLAIN if that is less. PLAIN = log2(25 moves x 16 lengths) = 8.64 bits: the price of
                  a note with nothing known. It only caps a cost.
  credit(t) ..... max(0, cost in the world - cost in the song's other lines) / m(t)
  I ............. the sum of credits (bits).   SHARE = I / (PLAIN x tokens in the distinct lines).

Printed beside I (none ranks): SELF = mean a(t); WORLD = mean w(t). A song has identity where SELF outruns WORLD.

Constants: PLAIN (above). Nothing else. The count "credited once" is P taken strictly (a bit in two unlike lines is
recoverable, a bit in one is not); a smooth count needs FORMULAS' phi, which is not known.

What a record cannot supply: the world. Not read here: words, harmony, sound; near returns (exact stretches only);
turns other than transposition (a mirrored or backward return is a new thing here); repeats inside one line.
Known faults (IDENTITY.md 8.6): losing one of three carriers of an idea changes nothing; a small pool makes a cheap
pointer, so shuffled songs keep a small floor; a recipe put on every song can leak one pointer's difference a stretch.
It is not a ranking of songs. No judge has read any pair it orders.
"""
import math
import random

PLAIN = math.log2(25 * 16)
STREAM = "both"        # what of a note is read: "both" (move and length, the reading of record), "pitch" or "rhythm"
_PLAINS = {"both": math.log2(25 * 16), "pitch": math.log2(25), "rhythm": math.log2(16)}


def in_stream(stream, fn, *args, **kw):
    """run any reading of this file with one stream matched: in_stream("rhythm", whole_floor, lines, world).
    A line's rhythm returning under new pitches is binding that "both" cannot see (exact stretches only)."""
    global STREAM, PLAIN
    keep = (STREAM, PLAIN)
    STREAM, PLAIN = stream, _PLAINS[stream]
    try:
        return fn(*args, **kw)
    finally:
        STREAM, PLAIN = keep


def tokens(line):
    out = []
    for i, (_, dur, midi) in enumerate(line):
        q = int(round(dur * 4))
        mv = "start" if i == 0 else int(midi - line[i - 1][2])
        out.append((mv, q))
    return tuple(out)


def _proj(u):
    """what of a line is matched. Lines are always told apart by move AND length (so two lines with one rhythm and
    different pitches are unlike lines); on the "pitch" or "rhythm" stream only that part of them is matched."""
    return u if STREAM == "both" else tuple((mv,) for mv, _ in u) if STREAM == "pitch" else tuple((q,) for _, q in u)


def types_of(lines):
    return list(dict.fromkeys(tokens(ln) for ln in lines if len(ln)))


def _subs(types):
    out = set()
    for u in types:
        for i in range(len(u)):
            for j in range(i + 1, len(u) + 1):
                out.add(u[i:j])
    return out


def _match(u, pool):
    """for each token of u, the length of the longest stretch through it that is found in the pool"""
    L = len(u)
    best = [0] * L
    for i in range(L):
        for j in range(L, i, -1):                          # longest first
            if u[i:j] in pool:
                for t in range(i, j):
                    if j - i > best[t]:
                        best[t] = j - i
                break
    return best


def own_and_bound(lines, world):
    types = [_proj(u) for u in types_of(lines)]
    wtypes = [_proj(u) for s in world for u in types_of(s)]
    wpool = _subs(wtypes)
    pools = [_subs([u]) for u in types]
    NW = max(sum(len(u) for u in wtypes), 2)
    NS = max(sum(len(u) for u in types), 2)
    lw, ls = math.log2(NW), math.log2(NS)
    I = 0.0
    a_sum = w_sum = n = 0
    for p, u in enumerate(types):
        L = len(u)
        w = _match(u, wpool)
        per = [_match(u, pools[q]) for q in range(len(types)) if q != p]
        for t in range(L):
            cw = min(PLAIN, lw / w[t]) if w[t] else PLAIN
            a = max((x[t] for x in per), default=0)
            cs = min(PLAIN, ls / a) if a else PLAIN
            # the carriers of this token's matter: the song's lines that explain it more cheaply than the world does
            m = 1 + sum(1 for x in per if x[t] and ls / x[t] < cw)
            I += max(0.0, cw - cs) / m
            a_sum += a
        w_sum += sum(w); n += L
    matter = PLAIN * n
    return {"I": I, "SHARE": I / matter if matter else 0.0, "SELF": a_sum / max(n, 1), "WORLD": w_sum / max(n, 1),
            "tokens": n, "types": len(types)}


def belonging(lines, world):
    """For each line type: the bits by which the song's OTHER lines explain it beyond the world (not shared out among
    carriers). It is the transplant test's reading (IDENTITY.md R3): a song's own line belongs; a foreign line put in
    its place does not. Returns {line type (its full tokens): bits}, whatever stream is matched."""
    full = types_of(lines)
    types = [_proj(u) for u in full]
    wtypes = [_proj(u) for s in world for u in types_of(s)]
    wpool = _subs(wtypes)
    pools = [_subs([u]) for u in types]
    lw = math.log2(max(sum(len(u) for u in wtypes), 2))
    ls = math.log2(max(sum(len(u) for u in types), 2))
    out = {}
    for p, u in enumerate(types):
        w = _match(u, wpool)
        per = [_match(u, pools[q]) for q in range(len(types)) if q != p]
        tot = 0.0
        for t in range(len(u)):
            cw = min(PLAIN, lw / w[t]) if w[t] else PLAIN
            a_ = max((x[t] for x in per), default=0)
            cs = min(PLAIN, ls / a_) if a_ else PLAIN
            tot += max(0.0, cw - cs)
        out[full[p]] = tot
    return out


def exposure(lines, world, n=3):
    """A give-back constraint the push can move under (asked by test songs, 16 Dec 16:15), at the scale of the figure.
    The exposure of a token = the hearings of its own line type, plus the hearings of every other line type of the song
    that carries its matter (explains it more cheaply than the world does). ASSUMED, not derived: a hearing in an
    unlike line protects a figure as a literal return does (IDENTITY.md 8.8; research vectors call it F3 at the figure
    scale). Returns G = the share of the song's distinct matter whose exposure is at least n (n = 3, the low end of
    FORMULAS L7's 2.5 to 4.5 hearings), with the mean exposure beside it."""
    toks = [tokens(ln) for ln in lines if len(ln)]
    full = list(dict.fromkeys(toks))
    hear = [toks.count(u) for u in full]
    types = [_proj(u) for u in full]
    wtypes = [_proj(u) for s in world for u in types_of(s)]
    wpool = _subs(wtypes)
    pools = [_subs([u]) for u in types]
    lw = math.log2(max(sum(len(u) for u in wtypes), 2))
    ls = math.log2(max(sum(len(u) for u in types), 2))
    kept = tot = 0
    esum = 0.0
    for p, u in enumerate(types):
        w = _match(u, wpool)
        per = [(q, _match(u, pools[q])) for q in range(len(types)) if q != p]
        for t in range(len(u)):
            cw = min(PLAIN, lw / w[t]) if w[t] else PLAIN
            e = hear[p] + sum(hear[q] for q, x in per if x[t] and ls / x[t] < cw)
            kept += e >= n
            esum += e
            tot += 1
    return {"G": kept / tot if tot else 0.0, "MEAN": esum / tot if tot else 0.0}


def whole_floor(lines, world, n=20, seed=0):
    """The join as a FLOOR, not a scale (IDENTITY.md 8.12): is the song itself enough?
    Passes when its unlike lines share more own matter than any of n copies of itself whose pitches are shuffled inside
    each line (the same shuffle wherever a line returns, so the form is kept). No threshold constant: the song is set
    against its own scrambled self. A clone fails because its matter is in the world; a medley, a loop and noise fail
    because nothing own is shared between unlike lines."""
    rng = random.Random(seed)
    I0 = own_and_bound(lines, world)["I"]
    top = tot = 0.0
    for _ in range(n):
        memo, y = {}, []
        for ln in lines:
            key = tokens(ln)
            if key not in memo:
                ps = list(range(len(ln)))
                rng.shuffle(ps)
                memo[key] = ps
            if STREAM == "rhythm":                         # scramble what the stream reads: lengths, or pitches
                y.append([(o, ln[j][1], m) for (o, _, m), j in zip(ln, memo[key])])
            else:
                y.append([(o, d, ln[j][2]) for (o, d, _), j in zip(ln, memo[key])])
        v = own_and_bound(y, world)["I"]
        top = max(top, v)
        tot += v
    # EXCESS: I above the mean of its own scrambled copies. Raw I has a chance floor that is higher for wilder notes,
    # so two different songs (or a song and its damage) are compared by EXCESS, never by raw I (found 16 Dec 18:4x).
    return {"PASS": I0 > top, "I": I0, "TOP_SHUFFLED": top, "EXCESS": I0 - tot / n}


def whole_any(lines, world, n=60, seed=0):
    """The floor of record for a real record (IDENTITY.md 8.13): the song is whole if it passes whole_floor with both
    matched, or with pitch alone matched, or with rhythm alone matched. n = 60 shuffles, so that the chance of a pass
    by luck on any of the three stays near one in twenty."""
    out = {st: in_stream(st, whole_floor, lines, world, n=n, seed=seed) for st in ("both", "pitch", "rhythm")}
    return {"PASS": any(v["PASS"] for v in out.values()), "streams": out}


def apart(lines_x, lines_y):
    """How far apart two songs are, from their records alone and with no chosen features (IDENTITY.md 8.15):
    the share of x's matter that y does not explain, and of y's that x does not, the larger of the two.
    A token of x lying in a stretch of length L that is found in y costs log2(tokens of y) / L bits, or PLAIN if less.
    Near 0 = one is made of the other (a transposed copy reads about 0.05, the pointer's cost); near 1 = strangers. Read with both matched, or in_stream()."""
    def one(a, b):
        ta, tb = [_proj(u) for u in types_of(a)], [_proj(u) for u in types_of(b)]
        pool = _subs(tb)
        lb = math.log2(max(sum(len(u) for u in tb), 2))
        tot = n = 0.0
        for u in ta:
            m = _match(u, pool)
            tot += sum(min(PLAIN, lb / k) if k else PLAIN for k in m)
            n += len(u)
        return tot / (PLAIN * n) if n else 0.0
    return max(one(lines_x, lines_y), one(lines_y, lines_x))


def form_of(lines):
    """the hearings of each line type, most heard first (the form, with the tunes forgotten)"""
    toks = [tokens(ln) for ln in lines if len(ln)]
    return tuple(sorted((toks.count(u) for u in dict.fromkeys(toks)), reverse=True))


# ---------------------------------------------------------------- the moves a writer may make (yardstick step 0.3)
def moves(lines, rng):
    """one edit x -> x': the definition's own principle allows any of these (six kinds; "tails" added after the first
    clone test, said in coord/formulas.md, because without it no single move puts one figure in two unlike lines whole)"""
    x = [list(ln) for ln in lines]
    kind = rng.choice(("pitch", "lengths", "repeat", "vary", "swap", "tails"))
    i = rng.randrange(len(x))
    if kind == "pitch":                                    # one pitch moved by a step or two
        t = rng.randrange(len(x[i]))
        o, d, mi = x[i][t]
        x[i][t] = (o, d, mi + rng.choice((-2, -1, 1, 2)))
    elif kind == "lengths" and len(x[i]) > 1:              # two neighbours' lengths traded
        t = rng.randrange(len(x[i]) - 1)
        (o1, d1, m1), (o2, d2, m2) = x[i][t], x[i][t + 1]
        x[i][t], x[i][t + 1] = (o1, d2, m1), (o1 + d2, d1, m2)
    elif kind == "repeat" and len(x) > 1:                  # a line replaced by another line of the song
        j = rng.randrange(len(x))
        x[i] = [(x[i][0][0] + (o - x[j][0][0]), d, mi) for (o, d, mi) in x[j]]
    elif kind == "vary" and len(x) > 1:                    # a line replaced by another line, one note changed
        j = rng.randrange(len(x))
        x[i] = [(x[i][0][0] + (o - x[j][0][0]), d, mi) for (o, d, mi) in x[j]]
        t = rng.randrange(len(x[i]))
        o, d, mi = x[i][t]
        x[i][t] = (o, d, mi + rng.choice((-2, -1, 1, 2)))
    elif kind == "swap" and len(x) > 1:                    # two lines change places
        j = rng.randrange(len(x))
        x[i], x[j] = x[j], x[i]
    elif kind == "tails" and len(x) > 1:                   # two lines exchange their endings (added 16 Dec 16:5x: the
        j = rng.randrange(len(x))                          # definition's own way of putting one figure in two unlike lines)
        if j != i and len(x[i]) > 3 and len(x[j]) > 3:
            ci, cj = rng.randrange(2, len(x[i]) - 1), rng.randrange(2, len(x[j]) - 1)

            def rebuild(head, tail_src, cut_src):
                out = list(head)
                t = head[-1][0] + head[-1][1]
                p = head[-1][2]
                for k in range(cut_src, len(tail_src)):
                    p += tail_src[k][2] - tail_src[k - 1][2]
                    out.append((t, tail_src[k][1], p))
                    t += tail_src[k][1]
                return out
            a, b = x[i], x[j]
            x[i], x[j] = rebuild(a[:ci], b, cj), rebuild(b[:cj], a, ci)
    return x


# ---------------------------------------------------------------- self-test on made-up records only
def _line(rng, n, start=0.0):
    out, t, p = [], start, 60 + rng.randrange(-3, 4)
    for _ in range(n):
        d = rng.choice((0.5, 0.5, 1.0, 1.0, 1.5, 2.0))
        out.append((t, d, p))
        t += d
        p += rng.choice((-1, 1)) * rng.choice((0, 1, 1, 2, 2, 2, 3, 4, 5))
    return out


def _moves_of(line):
    return [(line[i][2] - line[i - 1][2], line[i][1]) for i in range(1, len(line))]


def _from(first, mv, start=0.0):
    out, t, p = [(start, first[1], first[2])], start + first[1], first[2]
    for k, d in mv:
        p += k
        out.append((t, d, p))
        t += d
    return out


def _organism(rng, n=6):
    s = [_line(rng, n + 1) for _ in range(3)]
    mv = [_moves_of(x) for x in s]
    f = [x[0] for x in s]
    v1 = _from(f[0], mv[0] + [(2, 1.0)] + mv[1])
    v2 = _from(f[1], mv[1] + [(-1, 1.0)] + mv[0])
    c1 = _from(f[2], mv[2] + [(3, 0.5)] + mv[1])
    c2 = _from(f[0], mv[0] + [(-2, 2.0)] + mv[2])
    br = _from(f[1], mv[2] + [(1, 1.0)] + mv[0][::-1])
    return [v1, v2, c1, c2, v1, v2, c1, c2, br, c1, c2]


def _selftest():
    ok = 0
    rng = random.Random(20261216)
    world = [[_line(rng, 13) for _ in range(8)] for _ in range(40)]
    x = _organism(rng)
    r = own_and_bound(x, world)
    I0 = r["I"]
    print(f"made-up organism in a world of 40 made-up songs: I {I0:.1f} bits, share {r['SHARE']:.3f}, SELF {r['SELF']:.1f}, WORLD {r['WORLD']:.1f}")

    def check(name, cond, detail=""):
        nonlocal ok
        ok += bool(cond)
        print(("  pass  " if cond else "  FAIL  ") + name + (": " + detail if detail else ""))
    up = [[(o, d, m + 2) for (o, d, m) in ln] for ln in x]
    check("transposed a whole tone: exact", own_and_bound(up, world)["I"] == I0)
    pad = [[(o + 4.0, d, m) for (o, d, m) in ln] for ln in x]
    check("a bar of silence first: exact", own_and_bound(pad, world)["I"] == I0)
    check("the whole played twice: exact", own_and_bound(x + x, world)["I"] == I0)
    sh = x[:]
    rng.shuffle(sh)
    check("lines in another order: exact", abs(own_and_bound(sh, world)["I"] - I0) < 1e-9)
    check("a verse and chorus cut: exact", abs(own_and_bound(x[4:], world)["I"] - I0) < 1e-9)
    lower = 0
    for _ in range(20):
        y = []
        for ln in x:
            ps = [m for (_, _, m) in ln]
            rng.shuffle(ps)
            y.append([(o, d, p) for (o, d, _), p in zip(ln, ps)])
        lower += own_and_bound(y, world)["I"] < I0
    check("pitches shuffled inside every line: lower", lower == 20, f"{lower} of 20")
    check("its clone in the world: near nothing", own_and_bound(x, world + [x])["I"] < 0.05 * I0, f"{own_and_bound(x, world + [x])['I']:.2f}")
    med = [_line(rng, 13) for _ in range(8)]
    check("eight unrelated lines: far below the organism", own_and_bound(med, world)["I"] < 0.4 * I0, f"{own_and_bound(med, world)['I']:.1f}")
    one = _line(rng, 13)
    check("one line eight times: zero", own_and_bound([one] * 8, world)["I"] == 0.0)
    four = [_line(rng, 13) for _ in range(4)]
    check("four unrelated lines each twice (Case A): far below the organism", own_and_bound([l for l in four for _ in (0, 1)], world)["I"] < 0.4 * I0,
          f"{own_and_bound([l for l in four for _ in (0, 1)], world)['I']:.1f}")
    thru = _organism(rng)
    thru = list({tokens(l): l for l in thru}.values())
    check("no literal return, every line a turn of three ideas (Case B): high", own_and_bound(thru, world)["I"] > 0.6 * I0, f"{own_and_bound(thru, world)['I']:.1f}")
    y = x
    for _ in range(200):
        y = moves(y, rng)
    r = own_and_bound(y, world)
    check("200 random moves leave a readable record", r["I"] >= 0.0, f"I {r['I']:.1f}, line types {r['types']}")
    print(f"{ok} of 12 checks pass (made-up records only; nothing here is evidence about music)")
    print("\nPrinted, not judged: where an uphill push with no give-back constraint takes six made-up songs (120 steps, best of 12 moves)")
    for s in range(6):
        r2 = random.Random(500 + s)
        z = [_line(r2, 13) for _ in range(8)]
        z = z[:4] + z[:2] + z[4:]
        b = own_and_bound(z, world)
        v = b["I"]
        for _ in range(120):
            cands = [moves(z, r2) for _ in range(12)]
            vals = [own_and_bound(c, world)["I"] for c in cands]
            k = max(range(12), key=lambda i: vals[i])
            if vals[k] > v:
                z, v = cands[k], vals[k]
        e = own_and_bound(z, world)
        print(f"  song {s}: I {b['I']:6.1f} -> {e['I']:6.1f};  line types {b['types']} -> {e['types']} of {len(z)} lines;  SELF {b['SELF']:.1f} -> {e['SELF']:.1f};  WORLD {b['WORLD']:.1f} -> {e['WORLD']:.1f}")


if __name__ == "__main__":
    _selftest()
