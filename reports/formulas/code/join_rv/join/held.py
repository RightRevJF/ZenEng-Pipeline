"""The listener's held matter, supplied for the join (research vectors, 18 Dec 2026 ~01:15 ET). No quantity here.
phi(song) -> one number per sounding note, in [0, 1]: how much of the unit that note stands in the listener holds
when it is sung (0 for matter never heard).

Units (the join's places, join/RULE_closes_returns.md): a unit ends at OUR close (JJ_module._units: a line end, or a
lengthened home-triad note at a strong place) ONLY WHERE THAT CLOSE ALSO ENDS A FALL in the streams' sum (motion_path.
ladders: X lower than the note before and not higher than the note after). Elsewhere the unit runs on, except that a section's end always ends a unit (added 01:50, 18 Dec, before any
reading of the joined quantity: the formulas window's toy showed units running across a section's end, so a returning
section was not held; a section is the formulas window's own scale and the words' stanza).
Held (F3, partial matching; JJ2_module's rule): a unit is the same matter as the first unit heard before it of the same
length that agrees at 3/4 or more of its places (pitch above home and chord root). Its strength when it begins is the
faded count of earlier hearings of that matter (each hearing 1, fading by exp(-1/16) a unit), capped at 1, times the
agreement. Every note of the unit carries that number. Matter never heard: 0.
Code read and unchanged: JJ_module._tokens, _units; motion_path.ladders (formulas branch)."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "equations"))
from JJ_module import _tokens, _units
FADE = math.exp(-1 / 16)

def _agree(a, b): return sum(1 for x, y in zip(a, b) if x[0] == y[0] and x[2] == y[2]) / max(len(a), 1)

def units(song, ladders):
    notes, beats = _tokens(song)
    X = [sum(r[2:6]) for r in ladders(song)]
    ours = _units(notes, beats); ends, i = set(), -1
    for u in ours: i += len(u); ends.add(i)
    n = len(notes); keep = {k for k in ends if k > 0 and X[k] < X[k - 1] and (k + 1 >= n or X[k] <= X[k + 1])}
    # a section's end always ends a unit (18 Dec, 01:50: the formulas window's toy showed units running across a
    # section's end, so a returning section's units did not line up with its first hearing and were not held)
    c = -1
    for sec in song["sections"]:
        c += sum(1 for ln in sec["lines"] for d, m in ln if m is not None)
        if 0 <= c < n - 1: keep.add(c)
    keep = sorted(keep)
    spans, a = [], 0
    for k in keep: spans.append((a, k + 1)); a = k + 1
    if a < n: spans.append((a, n))
    return notes, spans

def phi(song, ladders):
    notes, spans = units(song, ladders)
    out = [0.0] * len(notes); held, counts = [], []
    for a, b in spans:
        u = [(notes[k]["pc"], notes[k]["d"], notes[k]["r"]) for k in range(a, b)]
        counts = [c * FADE for c in counts]
        j = next((m for m, h in enumerate(held) if len(h) == len(u) and _agree(u, h) >= 0.75), None)
        if j is None: held.append(u); counts.append(1.0); continue
        v = min(1.0, counts[j] / FADE) * _agree(u, held[j])   # strength before this hearing
        for k in range(a, b): out[k] = v
        counts[j] += 1.0
    return out
