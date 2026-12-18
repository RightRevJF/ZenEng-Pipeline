"""CANDIDATE (VARIATION.md), not in the join: held.phi read on the head. Written and frozen 18 Dec 2026 ~05:50 ET,
before any reading; awaiting the formulas window's yes; if given, test songs read it first. Unchanged from held.py
except ONE thing: a returning unit's held share is its agreement with the held unit over its FIRST H_HEAD notes (the
head, where a return is recognised: Cowan's one pass, the same constant as GOOD_MATTER), not over the whole unit.
The unit still counts as the same matter only at 3/4 agreement over the whole (F3), as before.
Expected (VARIATION.md P1 to P3, and RULE_variation_candidate.md):
  P1 a step up on the highest note after the head, in every second hearing: Q rises on most solver songs (0.6 or more)
     under this candidate; under held.py it falls or stays.
  P2 the same step made inside the head: Q falls on most songs under both.
  P3 test songs' riff with one changing note: stays under the 20th percentile under both."""
import held
from held import units, _agree, FADE
H_HEAD = 4

def phi(song, ladders):
    notes, spans = units(song, ladders)
    out = [0.0] * len(notes); heard, counts = [], []
    for a, b in spans:
        u = [(notes[k]["pc"], notes[k]["d"], notes[k]["r"]) for k in range(a, b)]
        counts = [c * FADE for c in counts]
        j = next((m for m, h in enumerate(heard) if len(h) == len(u) and _agree(u, h) >= 0.75), None)
        if j is None: heard.append(u); counts.append(1.0); continue
        v = min(1.0, counts[j] / FADE) * _agree(u[:H_HEAD], heard[j][:H_HEAD])
        for k in range(a, b): out[k] = v
        counts[j] += 1.0
    return out
