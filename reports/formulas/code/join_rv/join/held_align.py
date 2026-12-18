"""CANDIDATE, not in the join (18 Dec ~18:20 ET): held_head.phi with F3's partial matching done by ALIGNMENT, so a
returning verse is held when its words have more or fewer syllables. Frozen before any reading of Q; read by others first.
WHY (the maintainer's EXPLAIN.txt, 17:08): on the engine's verse-only songs the listener holds almost nothing
(75: every verse 0.00; 76 and 79: 0.00 to 0.31), though their verses sing one tune. held.py holds a unit only
against a held unit of the SAME NUMBER OF NOTES, agreeing note by note. A new verse's words split or merge notes, so
nothing is the same length. The reading says how melodies change when re-sung: insertions and deletions are commoner
than substitutions (Savage et al. 2022; READING_expectation 1b). So agreement is read by aligning.
THE ONE CHANGE: agreement(u, h) = (number of aligned matches of (pitch above home, chord root)) / max(len u, len h),
by a global alignment that allows notes to be inserted or deleted (match 1; mismatch, insertion, deletion 0; the
longest common subsequence). A unit is the same matter as the first held unit whose agreement is 3/4 or more (any
length). The head (first 4 notes) is read the same way, on the first 4 of each. Everything else as held_head.py.
CODING CHECK, run before freezing (held_align_check.py; no Q read): on 20 made-up strophic songs whose later verses
split or merge one note a line, the held share by verse is 0, 0.01, 0.15, 0.06 under held_head and 0, 0.69, 0.68,
0.76 under this candidate; with exact repeats, 0, 0.75, 0.99, 1.00 against 0, 0.88, 0.95, 0.95.
NOT IDENTICAL to held_head on other songs: on 40 made-up songs a note's share differs by up to 1.0, because a unit may
now be held against a unit of another length. I had first written that it would be identical; the check said not.
Expected at the reading of Q (test songs first): F2 and A1 within 0.05 of the module of record; damage 0.85 or more;
on the engine's verse-only songs (the maintainer's), held share by verse well above 0.3.
False if damage falls under 0.85 or A1 under 0.6 (the join's line), whatever it does for verses."""
import held_head
from held import units, FADE

def _lcs(a, b):
    n, m = len(a), len(b); D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n):
        for j in range(m):
            D[i + 1][j + 1] = D[i][j] + 1 if (a[i][0] == b[j][0] and a[i][2] == b[j][2]) else max(D[i][j + 1], D[i + 1][j])
    return D[n][m]

def agree(a, b): return _lcs(a, b) / max(len(a), len(b), 1)

def phi(song, ladders):
    notes, spans = units(song, ladders)
    out = [0.0] * len(notes); heard, counts = [], []
    for a, b in spans:
        u = [(notes[k]["pc"], notes[k]["d"], notes[k]["r"]) for k in range(a, b)]
        counts = [c * FADE for c in counts]
        j = next((m for m, h in enumerate(heard) if agree(u, h) >= 0.75), None)
        if j is None: heard.append(u); counts.append(1.0); continue
        v = min(1.0, counts[j] / FADE) * agree(u[:held_head.H_HEAD], heard[j][:held_head.H_HEAD])
        for k in range(a, b): out[k] = v
        counts[j] += 1.0
    return out
