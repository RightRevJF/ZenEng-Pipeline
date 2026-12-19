"""CANDIDATE, not in the join (18 Dec ~20:20 ET): held_head.phi with units cut at the song's own LINE ENDS ONLY.
Frozen before any reading of Q; the formulas window composes it; test songs read it first, then the maintainer.
WHY (the maintainer's eighth reading): the engine's verses keep their pitches note for note and change their rhythm.
held.py cuts a unit where a close ends a fall, and a close is a LENGTHENED note at a strong place; re-set rhythm moves
which notes are long, so verse 2 is cut where verse 1 was not and nothing lines up. Cut instead where the words close:
the line, which the object already carries as a unit. The plainest form (the formulas window's 20:02 advice, taken):
no cadence cue, since a cadence's place can move with the rhythm too.
THE ONE CHANGE: units = the song's lines (each line's sounding notes, a section's end being a line's end).
Matching as held_head: a unit is the same matter as the first held unit of the same number of notes that agrees with
it, note by note in pitch above home and chord root, at 3/4 or more; its strength is read on its first 4 notes.
Expected at the reading of Q (test songs first): damage 0.85 or more; F2 0.9 or more; A1 0.60 or more (the join's
line; at risk, as it sits at 0.60 now); on the engine's verse-only songs (the maintainer's), held share by verse from
the second verse on, 0.5 or more. False if damage falls under 0.85 or A1 under 0.60."""
import held_head
from held import FADE, _agree
from JJ_module import _tokens

def units(song, ladders=None):
    notes, _ = _tokens(song)
    spans, a = [], 0
    for k, n in enumerate(notes):
        if n.get("line_end"): spans.append((a, k + 1)); a = k + 1
    if a < len(notes): spans.append((a, len(notes)))
    return notes, spans

def phi(song, ladders):
    notes, spans = units(song)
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
