# 749.290: harmony voices written as lines, in any key and metre, from the design (rule file, before code)

Songwriting session, 29 Nov 2026. 749.9 (song 52's harmony as lines, `songs/p62/harm68.py`) made general. The number follows the maintainer's 749.289. (749.288 is two things now: mine on main and its 749.288b on the branch, as its 749.289 file says.)

**No existing file changes.** One new file on main, `lib/luthier/harmony.py`. `parts.py` is not touched: a design's harmony goes in its own key, `harmony[]`, and not in `players[]`, so `parts.write` never sees it. Nothing in the engine calls `harmony.py` until the maintainer wires it in.

## The form

**The design's `harmony[]`** (added to `songs/DESIGN_FORM.md`):
- `{"voice": "high", "job": "line", "sections": [...] | "lines": [...] | "at": ..., "options": {"low", "high"}, "note"}`: sings the words with the lead, a third to a sixth above, one line chosen over the whole span.
- `{"voice": "low", "job": "ooh", ...}`: long "ooh" notes under the lead, one a beat at most, held while they fit.

**`harmony.write(rec, design) -> (harm, honoured)`** returns {"harmony high": [...], "harmony low": [...]} in the record's ticks, each note `{on, dur, midi, sec, line, text}`, plus where each entry was honoured.

**What changes from harm68:**
- The bar and the beats are read from the record (`bar`, `beats`), not 6/8's 36 and 18. So 3/4, 4/4 and 6/8 alike.
- The scale at each note is the design's key at that point (`key.start`, `key.turns[]`, by `design.where`), not D major fixed.
- Chord tones come from the record's chord of the bar or half-bar.
- The ranges come from options, with harm68's as defaults.

The costs and rules are harm68's unchanged: thirds the home interval, then sixths, then fourths and fifths; no tritone; parallel fifths or octaves with the lead costed out; contrary and oblique motion cheaper than similar; and for the low part, chord tones only, never a second, seventh or tritone against a lead note an eighth or longer.

## Marks

1. **Song 52 reproduced:** on song 52's record (rebuilt today by `songs/p62/build_p62.py` from the committed `melody_shaped.json`), with song 52's spans (the hook in every chorus, every line of the last chorus) and D major, `harmony.write` gives `harm_hi` and `harm_lo` exactly as `build_p62.py`'s harm68 does (onset, length, pitch), 70 notes.
2. **Other metres and keys:** on lyric 70's again_own record (3/4, B♭ major) and lyric 76's (6/8, C major), with a test design (high on the last section, low on its last four lines), by `harm68.readings` against the lead:
   - no parallel fifths or octaves;
   - neither part moving with the lead more than half the time;
   - the high part a third to a sixth above on every syllable;
   - the low part under the lead;
   - every note of both parts in the key's scale or a chord tone.
3. **A key turn:** a test design that turns the key mid-span puts the high part's notes in the new scale after the turn and the old before it (scale tones only, each side).
4. **Unset:** the commit adds one new file and touches no existing file (`git show --stat`).

A miss is recorded as a miss.
