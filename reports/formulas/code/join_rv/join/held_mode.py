"""CANDIDATE, not in the join: held_head.phi with the close cue on the song's own home triad (18 Dec ~13:35 ET).
Frozen before any reading; awaiting the formulas window's yes; read by others first.
ONE change from held_head.py: a lengthened note counts as stable (a close) on the home triad OF THE SONG'S MODE:
{0, 4, 7} as before, or {0, 3, 7} where the song says "mode": "minor" (the object's mode, formulas 12:39).
Everything else, held_head.py's and held.py's, unchanged.
Expected: on any song with no mode or a major mode, phi is identical to held_head.phi to the last place. On research
vectors' minor cells (lines end on the tonic) nothing changes. On the engine's minor songs, the closes inside lines on
a held minor third are now seen: more units, cut where the music rests; whether 72 and 77 turn is not called.
False if a major song's reading changes at all."""
import numpy as np
import held, held_head
from held import _agree, FADE
from JJ_module import _tokens

def _units_mode(notes, beats, triad):
    if not notes: return []
    med = float(np.median([n["d"] for n in notes])); us, cur = [], []
    for n in notes:
        cur.append(n)
        strong = min(n["on"] % beats, beats - n["on"] % beats) < 1e-6 or abs(n["on"] % beats - beats / 2) < 1e-6
        if n.get("line_end") or ((n["d"] >= 1.5 * med or n["rest_after"]) and n["pc"] in triad and strong):
            us.append(cur); cur = []
    return us

def units(song, ladders):
    triad = {0, 3, 7} if song.get("mode") == "minor" else {0, 4, 7}
    notes, beats = _tokens(song)
    X = [sum(r[2:6]) for r in ladders(song)]
    ends, i = set(), -1
    for u in _units_mode(notes, beats, triad): i += len(u); ends.add(i)
    n = len(notes); keep = {k for k in ends if k > 0 and X[k] < X[k - 1] and (k + 1 >= n or X[k] <= X[k + 1])}
    c = -1
    for sec in song["sections"]:
        c += sum(1 for ln in sec["lines"] for d, m in ln if m is not None)
        if 0 <= c < n - 1: keep.add(c)
    spans, a = [], 0
    for k in sorted(keep): spans.append((a, k + 1)); a = k + 1
    if a < n: spans.append((a, n))
    return notes, spans

def phi(song, ladders):
    notes, spans = units(song, ladders)
    out = [0.0] * len(notes); heard, counts = [], []
    for a, b in spans:
        u = [(notes[k]["pc"], notes[k]["d"], notes[k]["r"]) for k in range(a, b)]
        counts = [c * FADE for c in counts]
        j = next((m for m, h in enumerate(heard) if len(h) == len(u) and _agree(u, h) >= 0.75), None)
        if j is None: heard.append(u); counts.append(1.0); continue
        v = min(1.0, counts[j] / FADE) * _agree(u[:held_head.H_HEAD], heard[j][:held_head.H_HEAD])
        for k in range(a, b): out[k] = v
        counts[j] += 1.0
    return out
