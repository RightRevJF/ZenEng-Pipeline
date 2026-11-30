# Round 2: the Geometer (run 18)

I agree with the Skeptic: these families go into the grammar only. None of them should be a counted test this pass.

**Enters: near misses (nm_).** It has the lowest overlap with plain features (R² 0.40), and it is the only one of the three that bears on simpler pitch. Card 1 supports it. In the singing chains, intervals settle into a few categories rather than shrinking toward unison. A near miss is a figure that comes back with one note nudged, and that is exactly the kind of variant transmission would sort into "same" or "new". The engine makes 60% more of them than hits do (0.267 against 0.167).
- `nm_near`: the share of 4-note figures whose nearest earlier figure is 1 or 2 semitones away (city block).
- `nm_near4`: the same for 5-note figures (real 0.079, engine 0.179; stability 0.15).

**Held back:** tp_h0 is range against repeats (R² 0.57), and go_xform is shuttling (0.39) with stability 0.12.

Code: /home/claude/scratch_geo/geo18_final.py. Like geo17.feats, it takes the grammar's window. It matches the round 1 probe on 1,000 clips.
