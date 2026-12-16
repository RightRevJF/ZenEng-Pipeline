"""GIVEN_BACK: FORMULAS section 8's value as one quantity computable from a record (formulas window, 16 Dec 2026).

With every cue sound, P's value is the identity a song gets given back, V = sum over line types of I_u x phi(E_u / I_u).
phi's form and its knee x* are not known, so V is read here under P taken strictly (a part is given back or it is not):

    GIVEN_BACK = sum of I_u over the line types heard at least n times          (bits)
    RATE       = GIVEN_BACK / all sung notes                                    (bits a sung note: what P maximises)

read at n = 3 and n = 5 (L7: a line needs at least 2.5 to 4.5 hearings, for one hearing keeping it with chance 0.6 to 0.4
and a tolerance of 0.1), and under two prices for a step (below), four readings in all, reported apart.
A pair of versions is read only where all four agree in sign.

Inputs: lines = a list of sung lines, each a list of (onset_beats, duration_beats, midi). Optional: groups = one label
for each line ("chorus" or anything else), from the record's own section labels.

Each term:
  line type ....... the line's moves in semitones with its note lengths (to a quarter beat). A transposed return is the
                    same type. Exact types only.
  h_u ............. the number of lines of that type (hearings).
  L_u ............. its notes.   E_u = L_u x h_u (protection, in note-hearings).
  s(k) ............ the surprise of a move of k semitones, in bits, under one of two prices:
                      SELF: -log2 of the move's share among the moves inside the song's DISTINCT line types (each type
                            counted once, so a much-returned line does not make its own moves look common), add-half smoothed.
                      SIZE: the most varied walk whose cost is the move's size (L4's general form with c = |k|):
                            s(k) = log2((1+q)/(1-q)) + |k| log2(1/q), q set by the song's own mean move over distinct types.
                            (L4's plainest form failed on the share of steps, so SIZE is an ordinal price, not a measured one.)
                    The move into a line's first note is not counted (L9's limit).
  I_u ............. the sum of s over the type's inner moves (bits). Counted once, however often the type returns (Q9).
  r_u ............. E_u / I_u, note-hearings for each bit. PRINTED, NOT JUDGED: the knee x* is not known.

Printed beside GIVEN_BACK (none of them ranks):
  HOOK_BITS ....... I of the most-heard type (the longest, on a tie), against L8's need log2 M for M = 1e3, 1e5, 1e7.
  DOSE ............ Spearman's rho between h_u and bits a note over the distinct types (section 8.4: boldness should follow
                    hearings). With groups given, over the types that never sit in a chorus, as HOOK_DOSE_RULE.md reads it.
  ONCE ............ the share of the song's identity that sits in types heard once.
  SPREAD .......... the spread (sd) of log2 r_u over types heard twice or more (L9: one ratio among what is kept).
  BAND ............ the least and most hearings among types, and their ratio (section 8.4: a band about s_max / s_min wide).

Constants and their sources: n = 3 and 5 (L7, from r 0.6 and 0.4 at delta 0.1); M = 1e3, 1e5, 1e7 (L8; only log2 M enters).
Nothing is fitted to a song.

What a record cannot yet supply (said, not filled):
  - phi and its knee x* (so r_u and SPREAD are printed, and GIVEN_BACK uses a step at n hearings);
  - the price of a step, c(k) (so two prices, apart);
  - the identity of the words, of the rhythm and of the harmony (only the tune's moves are priced);
  - near returns (a varied return counts as a new type here; FRAMEWORK's partial-matching constant is not fixed either);
  - soundness. GIVEN_BACK means nothing for a song that fails a cue, and is to be printed only once the floors pass.
A known leak: both prices are set from the song's own moves, so a change anywhere shifts every price a little. On the
self-test a bold change in a once-heard line moves GIVEN_BACK by 0.1% (SIZE) to 1.1% (SELF), against 4% to 7% for the same
change in the hook. A control is therefore "within 1.5%", not "unchanged". A price fixed outside the song would close the
leak, and needs c(k), which is not known.
It is not a ranking of songs. No judge has read any pair it orders.
"""
import math
import sys
from collections import Counter

N_HEARINGS = (3, 5)
M_SONGS = (1e3, 1e5, 1e7)


def line_type(line):
    moves = tuple(int(round(b[2] - a[2])) for a, b in zip(line, line[1:]))
    lens = tuple(round(n[1] * 4) / 4 for n in line)
    return (moves, lens)


def _types(lines):
    order, count = [], Counter()
    for ln in lines:
        t = line_type(ln)
        if t not in count:
            order.append(t)
        count[t] += 1
    return order, count


def _price_self(types):
    c = Counter(k for moves, _ in types for k in moves)
    tot = sum(c.values())
    kinds = len(c)
    return lambda k: -math.log2((c.get(k, 0) + 0.5) / (tot + 0.5 * (kinds + 1)))


def _price_size(types):
    sizes = [abs(k) for moves, _ in types for k in moves]
    m = sum(sizes) / max(len(sizes), 1)
    if m <= 0:
        return lambda k: 0.0
    q = (-1 + math.sqrt(1 + m * m)) / m  # mean |k| = 2q/(1-q^2)
    base = math.log2((1 + q) / (1 - q))
    return lambda k: base + abs(k) * math.log2(1 / q)


def _spearman(x, y):
    def rank(v):
        idx = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and v[idx[j + 1]] == v[idx[i]]:
                j += 1
            for k in range(i, j + 1):
                r[idx[k]] = (i + j) / 2 + 1
            i = j + 1
        return r
    if len(x) < 4 or len(set(x)) < 2 or len(set(y)) < 2:
        return None
    rx, ry = rank(x), rank(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den else None


def given_back(lines, groups=None):
    lines = [ln for ln in lines if len(ln) >= 2]
    order, count = _types(lines)
    sung = sum(len(ln) for ln in lines)
    in_chorus = set()
    if groups is not None:
        for ln, g in zip(lines, groups):
            if str(g).lower() in ("chorus", "refrain"):
                in_chorus.add(line_type(ln))
    out = {"sung_notes": sung, "types": len(order)}
    for name, maker in (("SELF", _price_self), ("SIZE", _price_size)):
        s = maker(order)
        rows = []
        for t in order:
            moves, lens = t
            I = sum(s(k) for k in moves)
            L, h = len(lens), count[t]
            rows.append({"I": I, "L": L, "h": h, "bits_a_note": I / max(len(moves), 1), "r": (L * h) / I if I > 0 else float("inf"),
                         "chorus": t in in_chorus})
        total = sum(r["I"] for r in rows) or 1.0
        res = {}
        for n in N_HEARINGS:
            gb = sum(r["I"] for r in rows if r["h"] >= n)
            res[f"GIVEN_BACK_n{n}"] = gb
            res[f"RATE_n{n}"] = gb / sung if sung else 0.0
        hook = max(rows, key=lambda r: (r["h"], r["L"]))
        res["HOOK_BITS"] = hook["I"]
        res["HOOK_clears_log2M"] = [hook["I"] >= math.log2(M) for M in M_SONGS]
        pool = [r for r in rows if not r["chorus"]] if groups is not None else rows
        res["DOSE"] = _spearman([r["h"] for r in pool], [r["bits_a_note"] for r in pool])
        res["ONCE"] = sum(r["I"] for r in rows if r["h"] == 1) / total
        kept = [math.log2(r["r"]) for r in rows if r["h"] >= 2 and math.isfinite(r["r"]) and r["r"] > 0]
        res["SPREAD"] = (math.sqrt(sum((v - sum(kept) / len(kept)) ** 2 for v in kept) / len(kept)) if len(kept) >= 2 else None)
        hs = [r["h"] for r in rows]
        res["BAND"] = (min(hs), max(hs), max(hs) / min(hs))
        res["rows"] = rows
        out[name] = res
    return out


def agree(a, b):
    """the sign of version a minus version b on RATE, only where all four readings agree; else None"""
    signs = set()
    for name in ("SELF", "SIZE"):
        for n in N_HEARINGS:
            d = a[name][f"RATE_n{n}"] - b[name][f"RATE_n{n}"]
            signs.add(0 if abs(d) < 1e-12 else (1 if d > 0 else -1))
    return signs.pop() if len(signs) == 1 else None


# ---------------------------------------------------------------------------------------------- self-test (made-up only)
def _line(moves, start=60, lens=None):
    lens = lens or [1.0] * (len(moves) + 1)
    out, t, p = [], 0.0, start
    out.append((t, lens[0], p))
    for k, d in zip(moves, lens[1:]):
        t += d
        p += k
        out.append((t, d, p))
    return out


_V = [[2, 2, -2, 1, -1, -2, 2], [-2, -1, 1, 2, 2, -2, -2], [1, 2, 2, -1, -2, -2, 1], [2, -2, 2, -2, 1, 1, -2]]   # verse lines
_C = [[2, 2, 1, -1, -2, 2, -2], [-1, -2, 2, 1, 2, -2, -1], [2, 1, 2, -2, -1, -2, 1], [1, -1, 2, 2, -2, -2, -1]]  # chorus lines
_BOLD = [2, 9, -2, -1, -2, 2, -2]                                                                             # _C[0] with a step made a leap
_BR = [[1, 1, -2, 2, -1, 1, -2], [-2, 2, 2, -1, -1, 2, -2]]                                                  # bridge lines


def _song(form, chorus=None, verses=None, hook=None, once=None):
    chorus = chorus or _C
    lines, groups, v = [], [], 0
    for sec in form:
        if sec == "C":
            for i, m in enumerate(chorus):
                lines.append(_line(hook if (hook and i == 0) else m))
                groups.append("chorus")
        elif sec == "V":
            for i, m in enumerate(verses or _V):
                mm = [k + (1 if (j == v % 7 and i == 3) else 0) for j, k in enumerate(m)] if verses is None and i == 3 else m
                lines.append(_line(mm, start=57))
                groups.append("verse")
            v += 1
        else:
            for i, m in enumerate(_BR):
                lines.append(_line(once if (once and i == 0) else m, start=62))
                groups.append("bridge")
    return lines, groups


def selftest():
    ok = 0
    form = "VCVCVCBCCC"   # the chorus is heard 6 times
    plain = given_back(*_song(form))
    bold = given_back(*_song(form, hook=_BOLD))
    t1 = agree(bold, plain) == 1
    ok += t1
    print("1 the hook made bold (a step made a leap), heard 6 times: RATE up in all four readings:", t1,
          {k: (round(bold[k]["RATE_n3"], 3), round(plain[k]["RATE_n3"], 3)) for k in ("SELF", "SIZE")})
    once = given_back(*_song(form, once=[1, 8, -2, 2, -1, 1, -2]))
    leak = max(abs(once[k][f"GIVEN_BACK_n{n}"] / plain[k][f"GIVEN_BACK_n{n}"] - 1) for k in ("SELF", "SIZE") for n in N_HEARINGS)
    gain = min(bold[k][f"GIVEN_BACK_n{n}"] / plain[k][f"GIVEN_BACK_n{n}"] - 1 for k in ("SELF", "SIZE") for n in N_HEARINGS)
    t2 = leak < 0.015 and gain > 2 * leak and all(once[k]["ONCE"] > plain[k]["ONCE"] for k in ("SELF", "SIZE"))
    ok += t2
    print("2 the same change in a line heard once (the control): GIVEN_BACK stays within 1.5%, and ONCE rises:", t2,
          f"largest move {100 * leak:4.2f}% (through the price table) against the hook's least {100 * gain:4.2f}%")
    abcd = given_back(*_song(form))
    aaba = given_back(*_song(form, chorus=[_C[0], _C[0], _C[1], _C[0]]))
    t3 = agree(abcd, aaba) == 1
    ok += t3
    print("3 a chorus of A B C D against A A B A (the same tunes), heard 6 times: RATE up in all four:", t3)
    aaba_bold = given_back(*_song(form, chorus=[_BOLD, _BOLD, _C[1], _BOLD]))
    t4 = agree(aaba_bold, aaba) == 1
    ok += t4
    print("4 A A B A with its A made bold, against A A B A plain: RATE up in all four:", t4)
    up = _song(form)
    lines = [(_line(_C[0], start=65) if i == 4 else ln) for i, ln in enumerate(up[0])]   # one chorus line sung a fourth up
    tr = given_back(lines, up[1])
    t5 = all(abs(tr[k][f"GIVEN_BACK_n{n}"] - plain[k][f"GIVEN_BACK_n{n}"]) < 1e-9 for k in ("SELF", "SIZE") for n in N_HEARINGS)
    ok += t5
    print("5 a return sung a fourth higher is the same type: unchanged:", t5)
    # 6. DOSE has the right sign on two made-up songs: boldness following hearings, and against them
    bold_lines = [[2, 7, -2, -1, 8, -2, -5], [1, 5, -2, 4, -2, -1, -2], [2, 2, 3, -2, -1, 2, -2], [2, 1, 2, -2, -1, -2, 1], [1, 1, -1, 2, -2, -1, 1]]
    with_ = sum(([_line(m)] * h for m, h in zip(bold_lines, (6, 5, 3, 2, 1))), [])
    against = sum(([_line(m)] * h for m, h in zip(bold_lines, (1, 2, 3, 5, 6))), [])
    d1, d2 = given_back(with_), given_back(against)
    t6 = all(d1[k]["DOSE"] is not None and d1[k]["DOSE"] > 0 > d2[k]["DOSE"] for k in ("SELF", "SIZE"))
    ok += t6
    print("6 DOSE is positive where bold lines are heard most and negative where they are heard least:", t6,
          {k: (round(d1[k]["DOSE"], 2), round(d2[k]["DOSE"], 2)) for k in ("SELF", "SIZE")})
    print(f"selftest {ok} of 6")
    return ok == 6


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1)
