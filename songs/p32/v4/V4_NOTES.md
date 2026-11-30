# "I Took Him for the Gardener V4": how it was made (step 1 of `coord/PLAN_breakthrough.md`)

Songwriting session, 29 Nov 2026. Words and music: Jason Bryant. The method is the original's, as `studies/production/song32/HOW_SONG_32_WAS_MADE.md` describes it: a design, key lines written note by note, the free lines filled by the original's own search and chosen by its composite, a read-through with fixes chosen among passing variants, and parts with a job for each player.

## The chain (all in `songs/p32/v4/`)

| Step | File | What it does |
|---|---|---|
| Melody | `melody_v4.py 1000` | The original's search (`songs/p32/melody_p32.py`: its rhythm walk, cell grammar, deaths, design checks and composite), with V4's designed lines. Seed 20261129 + 32, written before the run. 1,000 built from 2,023 attempts; 759 survivors; order frozen a71145b460df; the composite's pick 7234cb6b8c42 (0.886). |
| Read-through | `finalize_v4.py` | Six rules (R1 to R6), each with its reason, read every searched line; 12 lines replaced by variants from the pool that still pass `evaluate`, and 3 line endings moved onto the beat (the original's edit 2). Result 9d52ed7a6952, composite 0.895. |
| Parts | `build_v4.py` | Piano, cello and strings with a job each (below). Writes `song_record_v4.pkl`, not committed. |
| Print record | `to_song_json_v4.py` | `i_took_him_for_the_gardener_v4.song.json` in the print chain's form. The form, chords, tempo and dynamics are the song's (taken from the fourteenth reading's record); the notes and parts are V4's. |
| Design for the print | `design_v4.json` | `songs/p32/design.json`, with only the words at MARY changed to match V4's parts. |
| Lyric for the print | `lyric_locked_v4.md` | The song's own lines, from `lyric.py`. |
| Look | `look_v4.py` | Prints every line: syllable, pitch, onset, length, span and moves. |

## The designed lines, and why

These are kept from the original as its design decisions:
- the title cell (F A G A C D, the D held over "-den-er");
- the verse seed (F A G A, then turning down);
- verse 4's climb;
- the summit line, with A5 on EARTH;
- the last line (the cell, a bar's silence, "and he WAS" on D5 over D).

These are new in V4:
- **Refrain line 4:** just G4, TELL A4, me C5, WHERE D5, he's A4, GONE A4. This is the original's own edit 1, now designed from the start. The question word takes the refrain's peak, and GONE stops on A over A, the half cadence.
- **The Name line 3:** and F4, then G4, he A4, ON-ly C5 C5, SAID B♭4, my G4, NAME A4. It climbs to "only" and falls into the silent bar, so the room empties while she is still falling. The search's line sat on G4 and B♭4.
- **"Mary" is a call (finding 105):** MA on F♯5, then "-ry" a third down on D5, like a name spoken across a garden. The anchor line is exempt from 21.7a, and no other line is.
- **"and I said" is free (finding 100):** A4, B4, then SAID on D5. Then rab A4, BO E5 over A, and "-ni" falls to C♯5, the leading note, so the song is not yet over.
- **Refrain 3 line 4:** COME E5, BACK D5, to B4, TEND E5, his D5, OWN C♯5 over A. It comes down from the summit with one turn, where the original's walked line sat on E5.

The refrain's lines 2 and 3 are searched, as the original's were. A first try designed them too. The original's composite read that refrain at 0.18 for realness, against the search's 0.50. The session's two lines stayed in the read-through as candidates, and it did not choose them. Recorded as a miss of my own judgement against the scorer that chose the original's lines.

## The read-through: what it changed

These rules were written before the read:
- R1: a line spans at least a fourth.
- R2: no see-saw.
- R3: no pitch three times running.
- R4: the peak falls on a stress.
- R5: in a refrain, only GAR and WHERE reach the title's D5.
- R6: a line's last stress lands on a beat.

Twelve searched lines broke R1 to R3. Each was replaced by the highest-composite variant from the pool that broke none and kept the song passing `evaluate`. The worst before the read:
- verse 1 line 3 was a see-saw, E F D F D F D F;
- refrain line 2 was A B♭ A B♭ A A, a span of one semitone.

Three line endings moved onto the beat. `finalize_v4.py` prints every change, before and after.

Measures, against the original's own scorer and calibration:

| Measure | V4 | V3 (the automatic reading) | The original |
|---|---|---|---|
| Composite | 0.895 | 0.896 | 0.880 |
| Memory horizon | 0.72 | 0.54 | 0.76 |
| Offbeat line endings | 0 | not given | not given |

## The parts, against the rater's words on V3

- **Piano, "almost non-stop":** the left hand moves only where the voice holds.
  - In a bar where she sings three or more notes, it plays root and fifth in dotted quarters.
  - It is bare in verse 1, in the interlude (where the cello sings) and wherever the cello answers.
  - It rocks in eighths in 27 bars of 82.
  - The right hand's chords are voice-led and voiced under her lowest note in the bar.
- **Strings, "block triads":** the strings are voice-led, three notes moved as little as the chords allow. A note is held across the bar line when the next chord keeps it, so there are 103 notes averaging about 8 eighths, not a block chord re-struck every bar. In verse 4 and the last refrain the top voice moves against her line.
- **Cello, "generic":** the cello is her second voice.
  - It answers 4 lines in verses 2 and 3 (fix 90), with two notes where three have no room (finding 101).
  - In the interlude it sings the refrain an octave below, with DAWN raised to C♯ over A (fix 91).
  - In verse 4 it walks: root, then a step toward the next root.
  - It waits through MARY and enters on RABBONI's bar.
- **The turn at "Mary", "a mechanical gear change":** the band no longer all comes back at once. The piano's D major chord is soft, the strings come in pp and swell over the bars, and the cello waits.

**Checks.** The accompaniment sounds above the voice for 0.0% of her sung time (the original's piano sat above her when she sang F4 or G4, which was never measured). There are 3 eighths with a low interval against Module 9.14, out of about 490: 52/53 at eighth 215, 57/58 at 230, and 52/55 at 363. A test engraving with `songs/engrave_song.py` reads back the same for every part.
