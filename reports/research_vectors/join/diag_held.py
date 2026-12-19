"""Diagnostic only, no Q, no reading of any score (research vectors, 18 Dec 23:05 ET). For the maintainer to run on the
engine's songs, which we do not open: why are later verses unheld under the line-cut listener (held_lines)?
For each unit (a song's line) after the first section, it reports the earlier units, and the reason the line is unheld:
  LEN    no earlier unit with the same number of notes (the match needs the same count);
  CHORD  an earlier same-length unit agrees on pitch at 3/4 or more, but not on (pitch, chord root) together;
  PITCH  an earlier same-length unit agrees on chord root at 3/4 or more, but pitch fails;
  BOTH   neither agrees at 3/4;
  HELD   matched (strength shown).
It also flags notes whose chord lookup found no chord (root -1: the line runs past its chords' lengths).
Usage: python3 diag_held.py song.json [more.json ...]   (the song object as the join reads it)."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "equations"))
import held_lines
from held import _agree

def _pitch(a, b): return sum(1 for x, y in zip(a, b) if x[0] == y[0]) / max(len(a), 1)
def _root(a, b): return sum(1 for x, y in zip(a, b) if x[2] == y[2]) / max(len(a), 1)

def diagnose(song):
    notes, spans = held_lines.units(song)
    phi = held_lines.phi(song, None)
    sec_of, c = [], 0
    for si, sec in enumerate(song["sections"]):
        n = sum(1 for ln in sec["lines"] for d, m in ln if m is not None); sec_of += [si] * n
    rows, heard = [], []
    for a, b in spans:
        u = [(notes[k]["pc"], notes[k]["d"], notes[k]["r"]) for k in range(a, b)]
        nochord = sum(1 for x in u if x[2] == -1)
        same = [h for h in heard if len(h) == len(u)]
        if phi[a] > 0: why = f"HELD {phi[a]:.2f}"
        elif not heard: why = "first"
        elif not same: why = "LEN (lengths heard: " + ",".join(sorted({str(len(h)) for h in heard})) + f"; this {len(u)})"
        else:
            p = max(_pitch(u, h) for h in same); r = max(_root(u, h) for h in same); both = max(_agree(u, h) for h in same)
            why = ("CHORD" if p >= .75 else "PITCH" if r >= .75 else "BOTH") + f" (pitch {p:.2f}, root {r:.2f}, both {both:.2f})"
            if p < .75:   # added 23:25: is the pitch failure one constant shift (a key lift left unfolded)?
                best = max(same, key=lambda h: _root(u, h))
                offs = [(x[0] - y[0]) % 12 for x, y in zip(u, best)]
                o = max(set(offs), key=offs.count); f = offs.count(o) / len(offs)
                why += f" shift {o:+d} on {f:.2f}" + ("  <-- one shift" if o and f >= .75 else "")
        rows.append((sec_of[a], len(u), nochord, why)); heard.append(u)
    return rows

if __name__ == "__main__":
    for f in sys.argv[1:]:
        song = json.load(open(f)); rows = diagnose(song); print(f"== {os.path.basename(f)}")
        tally = {}
        for s, n, nc, why in rows:
            print(f"  section {s}  notes {n:2d}  no-chord {nc}  {why}")
            if s > 0: tally[why.split()[0]] = tally.get(why.split()[0], 0) + 1
        print("  after section 0:", tally)
