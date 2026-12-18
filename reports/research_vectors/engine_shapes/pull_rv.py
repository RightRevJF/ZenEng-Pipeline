"""The pull of the approach, for the formulas window's hook equations.PULL (research vectors, PULL.md). Written and
frozen 18 Dec 2026 ~09:55 ET, before any reading; its author does not read it first; test songs read it first.

pull(song, ladders) -> one value in [0, 1] per sounding note: how strongly that note was PULLED TOWARD by what came
just before, counted only where the promise is kept (the note is home in that part):
  harmony: if the chord under the note is the home chord (root degree 0) and the last different chord before it was
           X, the value is FUNC[X] (PATH's directed.py, stated 17 Dec before any reading: V 0.80, vii 0.70, IV 0.25,
           ii 0.10, iii 0.10, vi 0.10, I 0.15 (no change: 0)); otherwise 0.
  melody:  if the note is the home pitch and the sounding note before it was degree D, the value is DEG_PULL[D]
           (directed.py: leading tone 0.80, supertonic 0.45, ...); otherwise 0.
  the note's pull = the greater of the two (as the hook joins pace, known and pull: the greater counts; no new weight).
THE TWO ASKS OF THE FORMULAS WINDOW, answered before the run:
  (a) the table's numbers (FUNC, DEG_PULL) are counted among the set's constants, as ASSUMED (a stated reading of
      common-practice root motion and degree tendencies, 17 Dec; never fitted).
  (b) a pull carried by an eighth note counts IN FULL. Chosen, not left: a pull is a property of the succession of
      events (a leading tone that resolves pulls whatever its length), where pace and known are properties of a
      stretch of time. If test songs' reading shows short pulls over-paid, that is a finding against this choice.
EXPECTED (PULL.md), for test songs' first reading and then ours:
  research vectors' cells, "backwards higher": 3/4 held falls under half (join 18 of 24); 6/8 held stays low;
  6/8 plain not mended (Property 1). Probes: the nursery above its reverse by more than in the join; F2, A1 and
  damage within a few points of the join (damage under 0.85 would be false). The engine's 13 (the maintainer's):
  backwards higher on fewer than 9.
FALSE IF 3/4 held stays above half, or damage falls under 0.85."""
SCALE = [0, 2, 4, 5, 7, 9, 11]
FUNC = {0: 0.15, 9: 0.10, 4: 0.10, 5: 0.25, 2: 0.10, 7: 0.80, 11: 0.70}       # by the root's semitones above home
DEG_PULL = {11: 0.80, 2: 0.45, 0: 0.20, 4: 0.20, 7: 0.15, 5: 0.10, 9: 0.10}

def pull(song, ladders=None):
    key = song["key"]; out = []
    prev_pc, prev_root, last_other_root = None, None, None
    for sec in song["sections"]:
        for ln, chs in zip(sec["lines"], sec.get("chords", [[]] * len(sec["lines"]))):
            bounds, a = [], 0.0
            for d, r in chs: bounds.append((a, a + d, r)); a += d
            u = 0.0
            for d, m in ln:
                if m is not None:
                    r = next((rr for (a0, a1, rr) in bounds if a0 - 1e-9 <= u < a1 - 1e-9), None)
                    pc = (m - 60 - key) % 12
                    if r is not None and prev_root is not None and r != prev_root: last_other_root = prev_root
                    h = FUNC.get(SCALE[last_other_root], 0.05) if (r == 0 and last_other_root is not None and prev_root != 0) else 0.0
                    mel = DEG_PULL.get(prev_pc, 0.05) if (pc == 0 and prev_pc is not None and prev_pc != 0) else 0.0
                    out.append(max(h, mel))
                    prev_pc = pc
                    if r is not None: prev_root = r
                u += d
    return out
