# The bench's reading of PR09, a group fits the present; a line holds four (rule file; judging research, 13 Dec 2026, 10:17 pass)

**Mantra: engine checked** (PR09's page, `reports/research_vectors/principles/PR09_a_group_fits_the_present.md` on research-vectors at 5e8440dd; `principles/CONSTANTS.md`: P 3 s, the heard present 2 to 3 s, Pöppel 1997 through Wittmann 2009, secondary; C 4 chunks, 3 to 5, Cowan 2001, primary; a large leap 7 semitones, Schellenberg et al. 2002; test songs' probes P09_groups_fused and P09_ctrl, `studies/framework/probes/probes.py` and `MANIFEST.json` at the pin 803a4bb6; P1's INDEX.md kinds; songwriting's `studies/ears_to_notes/P1/ASSESS_PR01b_PR10.md` on PR09, song 45's rushed line); **goal** (know from the notes alone that the music works: a law that a group must fit the heard present and a line hold no more groups than working memory must see a line whose breaks are taken out and ignore the same line moved up a tone, before it is more than a print); **mathematics first** (the page's formula and prediction were written before any copy was read; this file fixes how the bench reads PR09 before `pr09.py`, `pr09_more.py` or `bench2.py` has read any record, place, probe or mark by it).

The checks are `../BENCH.md` with both amendments; the pin is **803a4bb6**, unchanged (`git diff 803a4bb6 origin/luthier-v8-stage1` is empty on the probes, PLACES.json, T1's manifest, the rated records and `oh_measures.py` at this writing). The harness is `../bench2.py`, unchanged. ORDER_songs_first.md and the maintainer's posts of 12 Dec 18:50 and 13 Dec 07:05 put PR09 next, after PR07.

## What this window knows before the run (said plainly)

No PR09 reading has been taken on any record, probe, place or mark, by this window or (as far as the coord files show) any other. Read so far: the probe manifest's notes and the probe code. **P09_groups_fused** takes the first line of 6 or more notes with a rest inside (else the first line of 6 or more notes) and spreads its onsets evenly over the line's span (first onset to last note's end), on a 3-tick grid, each note lasting to the next onset; pitches are kept. It is made on 7 of 7. The chosen line has a rest inside on 3 songs (52's chorus 1 line 4; verse 1 line 0 of V3 and the original) and none on 4 (54, 55, 70 and 76: verse 1 line 0). **P09_ctrl** moves the same line up a whole tone, rhythm kept, on 7 of 7. P1's INDEX.md names five pairs of the kind "a line that goes nowhere": 8, 17, 18, 19 and 20.

## The reading, exactly (the page's formula; every choice the page leaves open is fixed here)

**The voice.** The sung lead notes with duration above 0 (`oh_measures.Rec.notes`), in time order; where two or more start at one tick, the highest is the voice's note there and the rest are dropped. Time is in ticks (12 to a quarter); seconds = ticks × 60 / (12 × the record's quarter tempo), the tempo as `pr01.bpm_of` reads it (as PR07 did).

**Boundaries** (the page's three rules, in their simplest exact form). Between successive voice notes i and i+1 there is a boundary when any of these holds:
1. **Rest:** note i ends before note i+1 starts (on_i + dur_i < on_{i+1}, any gap of one tick or more).
2. **Long note:** dur_i ≥ 2 × the mean duration of i's neighbours (i−1 and i+1; the one neighbour where i is first).
3. **Leap after a step:** |midi_{i+1} − midi_i| ≥ 7 and the interval into i is a step, 1 ≤ |midi_i − midi_{i−1}| ≤ 2 (a repeated note is not a step; the first note has no interval into it).

Lines and sections are **not** boundaries in themselves: the page groups the voice, and lines are then counted in groups. A **group** is a maximal run of voice notes with no boundary inside. Its **span** is from its first onset to the end of its last note, in seconds.

**Channels.**
- **GROUP_SPAN** (of record) = the share of the song's groups whose span is **over P = 3 s** (strict).
- **OVERFULL** = the share of the song's lines (by `Rec.lines()`, (section, line)) whose **LINE_GROUPS**, the number of distinct groups holding at least one of the line's notes, is **over C = 4**.
- Reported beside them, deciding nothing: **GROUP_SPAN_P2** (P = 2 s, the source's lower bound), **OVERFULL_C3** and **OVERFULL_C5** (C = 3 and 5, as the page asks).

**Cost at a place** (B1): over the groups (for GROUP_SPAN) or lines (for OVERFULL) that hold a voice note whose onset lies in the place's bars, the same share; none there reads **None** (counts against, BENCH.md).

## Through the bench

- **B1:** cost at the place, BENCH.md's three ways, every channel. Also reported (count only, by `pr09_more.py` from the result): **the page's own B1, the five "goes nowhere" pairs (8, 17, 18, 19, 20)**, on OVERFULL and GROUP_SPAN. Read as the page wrote it: **met at 4 or more of 5 right on OVERFULL; not met at 2 or fewer**; else unsettled. Not counted in K.
- **B2, one counted test:** GROUP_SPAN, break **P09_groups_fused s1** (7 songs), control **P09_ctrl s1** (7 songs), **control tolerance 0** (the share must not change; 1e-9). Critical count **7 of 7** songs telling (one-sided p .0078 against .05; 6 of 7 is .0625); power .8^7 = 0.21, counted. One pair a song. OVERFULL is not read on B2: the fused probe takes groups away, so it cannot raise OVERFULL; the page claims nothing for it there. `pr09_more.py` prints OVERFULL's moves on both probes, reported only.
- **B3: not read.** The page makes no claim on arousal.
- **B4:** the song's cost, every channel; OF_RECORD = GROUP_SPAN.

**Counted alpha-tests: B2 GROUP_SPAN, K = 1, alpha = .05** (bench2 counts it).

## Reported by `pr09_more.py` (decides nothing; run after bench2, under this same file)

- For each of the seven songs and both probe copies: the number of groups, how many run over 2 s and 3 s, the median and longest span, the line-group counts, the tempo read; for the chosen line, its groups before and after.
- **Songwriting's case, by name: song 45** (P1 pair 19, `songs/p49`): on both sides, the groups and spans in "you're only in the next room" in each chorus and in verse 2's opening line (the two hand edits; the bars are pair 19's in PLACES.json), and the whole song's GROUP_SPAN and OVERFULL.
- The five "goes nowhere" pairs' costs on each channel.

## Predictions (written before any reading)

- **B2, GROUP_SPAN: passes, 7 of 7** — held only moderately. The fused line loses its rest and long-note boundaries by construction and keeps only leaps after steps. A line of 6 to 9 notes at our tempos runs about 3 to 5 s; fused, it should form one group over 3 s, or at least fewer groups, which raises the share wherever the song has any group over 3 s. A tie comes where the chosen line was already one group (54, 55, 70 or 76, whose lines have no rest inside and may have no long note either), or where the fused line stays under 3 s in a song with no long group. I expect at most one such tie, and one tie is enough to keep it from passing (it would then be unsettled).
- **Control: 0 of 7 moved.** A whole tone changes no duration and no interval inside the line. It changes only the interval into the line's first note and out of its last; a boundary can move only where the line joins its neighbour with no rest, through rule 3 at that join or at the line's first inner interval. I expect rests at every chosen line's two edges.
- **B1, all 11: out** on every channel (most places are not about grouping; ties at 0 will be common).
- **The page's own B1 (the five "goes nowhere" pairs) on OVERFULL: not met (2 or fewer of 5).** Those lines are chants and flat lines: they have fewer leaps and more even notes, so they break into fewer groups, not more. Lines of more than four groups will be rare on either side. So the page's sign is wrong for this kind. On GROUP_SPAN the chant may run as one long group, so a few of those pairs may come out right; I do not predict a count.
- **Song 45:** PR09 cannot see the rushed line. Sixteenths followed by a rest make one short group, well under 3 s. Holding "room" adds a long-note boundary, so the kept side has more and shorter groups. Pair 19 is **not right on OVERFULL** (I expect a tie). On GROUP_SPAN I expect it right only if verse 2's nine E3s run past 3 s as one group; I hold that weakly. The crowding is PR10's to see, not PR09's.
- **B4: fails** on GROUP_SPAN (seven songs, and nothing in the formula ranks the nines first). I hold this weakly.

If B2 passes with its control still, PR09's GROUP_SPAN has test 1 at home. That is close to a check that the code reads its own cues, because the probe removes exactly the cues the formula reads. Away from home on CoCoPops would come next, under its own rule file. OVERFULL would stand on B1 and B4 alone.

## What this reading cannot say

Seven songs, one break a song, one strength. The grouping rules are three of Lerdahl and Jackendoff's cues in a fixed exact form, with no weights, no metre, no harmony, no words and no breath. P is read through a secondary source; C is Cowan's general chunk limit, not one measured for melodic groups. A pass would say only that GROUP_SPAN sees a line's breaks removed. It would say nothing about whether songs whose groups fit the present are liked. Run once; if the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md`, the code is mended to this file, and both runs are reported.
