# The bench's reading of PR07, the beat must stay entrained (rule file; judging research, 12 Dec 2026, 10:25 ET)

**Mantra: engine checked** (Windows 25, 47; 27.43's groove figures; PR03, which already places syllables in a known metre; PR07's page, `reports/research_vectors/principles/PR07_the_beat_must_stay_entrained.md` on research-vectors at 5e8440dd; `principles/CONSTANTS.md`: α 0.85 from Hove, Balasubramaniam and Keller 2014, β 0.1 stated and not read, the tactus band 500 to 1500 ms from London 2011; test songs' probes P07_line_late, P05_tempo_ctrl and P07_synco_ctrl, `studies/framework/probes/MANIFEST.json` at the pin 803a4bb6; songwriting's ASSESS_PR01b_PR10.md warning on song 60's verses); **goal** (know from the notes alone that the music works: a law that the listener keeps the beat must see a line pushed off the grid and ignore a change of tempo the listener follows, before it is more than a print); **mathematics first** (the page's formula and prediction were written before any copy was read; this file fixes how the bench reads PR07 before `pr07.py`, `pr07_more.py` or `bench2.py` has read any record, place, probe or mark by it).

The checks are `../BENCH.md` with both amendments (pin 803a4bb6, unchanged: `git diff 803a4bb6 origin/luthier-v8-stage1` is empty on the probes, PLACES.json, T1's manifest and `oh_measures.py` at this writing); the harness is `../bench2.py`, unchanged. ORDER_songs_first.md and the maintainer's 19:16 post put PR07 next, after PR01b.

## What this window knows before the run (said plainly)

No PR07 reading has been taken on any record, probe, place or mark, by this window or (as far as the coord files show) any other. Only the probe manifest's notes have been read: P07_line_late is made on 7 of 7 (the first line of the first refrain, or song 76's first sung line, every onset 3 ticks late); P05_tempo_ctrl on 7 of 7 (the tempo raised 10%, ticks unchanged); P07_synco_ctrl on 3 of 7 (55, 70, 76; 52, 54 and both Gardeners had no stressed on-beat note with room to anticipate).

## The reading, exactly (the page's formula; every choice the page leaves open is fixed here)

**Time** is in ticks (12 to a quarter on every record we hold). **The record's beat** at tick t is `oh_measures.Rec.beat(t)`: 12 ticks in simple metres, 18 (a dotted quarter) in 6/8, 9/8, 12/8. **The record's true beats** are each bar's start plus whole beats of that bar.

**The streams.** *Voice and parts* (channel SLIPS): the distinct onset ticks of every sung lead note with duration above 0, of every event with duration above 0 in every part the record holds (drums, bass, chords, harmony voices, solos: all of them, since the page says "voice and parts" and the beat is carried most by the drums), and of a print-chain record's own `bass` line. *Voice alone* (channel SLIPS_V): the distinct onset ticks of the sung lead notes only. Several events at one tick are one onset.

**The oscillator** (the page's linear phase and period correction). Start: anchor φ = the first bar's start (the first downbeat, phase 0), period T = the record's beat there. At each onset t in order:
- the nearest expected beat b = φ + k·T with k = ceil((t − φ)/T − ½), so that the phase error **e = (t − b)/T lies in (−½, ½]** as the page writes it;
- correct: **φ ← b + α·e·T; T ← T·(1 + β·e)**, with **α = 0.85** (CONSTANTS.md, the value of record; research vectors' 06:35 post: "PR07 runs with α 0.85") and **β = 0.1** (stated, not read). No clamp on T.
- after the correction, the oscillator's beat φ against the record: **d** = the distance from φ to the nearest true beat of the bar holding φ, in that bar's beats, in (−½, ½].

**A slipped onset** (the page's two conditions, made exact):
1. it lies in a run of **three or more successive onsets with |e| > ¼** (strict: an onset exactly a sixteenth off a quarter beat, e = 0.25, does not count);
2. or it lies in a bar (of the record, by the onset's tick) in which **every** onset of the stream has |d| > ¼ after its correction ("the oscillator's beat falls on the record's off-beat for a whole bar"; a bar with no onset is not read).

**A slip** is a maximal run of successive slipped onsets (in the stream's order). **Sung time** is the union, over the sections holding sung notes, of the span from the section's first sung onset to the end of its last sung note (sections by the lead notes' `sec`, as `Rec.sections()`). A slip counts in sung time when its first slipped onset lies in sung time.

**Song cost (channels SLIPS, SLIPS_V) = the number of slips in sung time** (the page's forbid 1: a slip in any sung section). The page states SLIPS as a count a minute of sung time; **the bench's cost is the count**, because a rate a minute moves under the page's own tempo control whenever a song slips at all (the same slips in 10% less time), so the control could not be read as the page intends. The rate a minute (sung time in seconds from the record's quarter tempo as `pr01.bpm_of` reads it, 12 ticks a quarter) is printed by `pr07_more.py` only. **Cost at a place** (B1) = the number of slips whose first slipped onset lies in the place's bars; a place where the stream has no onset reads None (counts against).

**DRIFT** (the largest |d| over onsets in sung time, in beats; at most ½ by construction) and **TACTUS** (the starting period in seconds) are printed by `pr07_more.py`; neither is a bench channel. α = 0.3 (the page's first stated value) is printed by `pr07_more.py` on the same pairs, reported only.

## Through the bench

- **B1:** cost at the place, BENCH.md's three ways, both channels. **The page makes no prediction on P1** ("no named place is about metre lost"); read because the bench reads every reading the same way.
- **B2, two counted tests:** SLIPS and SLIPS_V, each with break **P07_line_late s1** (7 songs) and control **P05_tempo_ctrl s1** (7 songs). **Control tolerance 0** (the count must not change; written as 1e-9). Critical count 7 of 7 songs telling (one-sided p .0078 against .025; 6 of 7 is .0625); power .8^7 = 0.21, counted. One pair a song, so a song tells only when its one pair is right (the copy slips more).
- **B3: not read.** The page makes no claim on arousal.
- **B4:** the song's cost, both channels; OF_RECORD = SLIPS (voice and parts), as the page lists it first.

**Counted alpha-tests: B2 SLIPS and B2 SLIPS_V, K = 2, alpha = .025** (bench2 counts them).

## Reported by `pr07_more.py` (decides nothing; run after bench2, under this same file)

- **P07_synco_ctrl** on the 3 songs made (55, 70, 76): SLIPS and SLIPS_V on the original and the copy. The probe file predicts SLIPS (voice and parts) unchanged (the band holds the beat); over the voice alone the page allows either and the bench says which it reads.
- **DRIFT** on every original, line-late copy and tempo copy, both streams; **SLIPS a minute** of sung time; **TACTUS** (the record's beat in seconds) against the band 0.5 to 1.5 s; the same B2 pairs at **α = 0.3**.
- **Songwriting's warned case, by name: song 60's verses** (`songs/p70/lyric60.song.json`, the kept side of P1's pair 16, through the same `analyse`): slips in the verses' sung time and in the rest of its sung time, both streams, and the rate a minute in each, beside the seven songs' rates.

## Predictions (written before any reading)

The oscillator at α = 0.85 corrects 85% of each error at every onset. Two things follow from the formula itself, before any record is read, and I state them as my prediction:
- **A constant sixteenth shift is followed, not slipped.** The first late onset is e = 0.25 against a locked oscillator, which is not above ¼; the oscillator then sits about 0.21 beats late and reads the rest of the line nearly on time. Only the line's entry and its exit (the next onset back on the grid) differ from the original, and those by under ¼ against a locked oscillator. So I expect the late line to change the count on few songs, in either direction.
- **Off-beat eighths throw it.** An onset on an off-beat eighth reads e = +½ and pulls the oscillator 0.425 beats late; the next on-beat onset then reads about −0.4; a run of straight eighths gives three successive |e| > ¼. So I expect the originals to slip already, most where the parts run in eighths, and the count to rise with density, not with lost metre.

Therefore:
- **B2, SLIPS (voice and parts): out** (share right below 0.60, or half or fewer songs tell). **SLIPS_V: out.** Ties will be common.
- **Control: 0 of 7 moved on both channels, exactly**, and by construction: the oscillator runs in ticks from the record's own beat, and the tempo copy changes no tick. Said plainly, the page's control cannot fail in this reading; it checks only that the code reads tempo nowhere.
- **Synco control (reported):** SLIPS moves on at least one of the 3 (an anticipated stressed note is an off-beat onset, e = +½).
- **B1: out** (the page predicts nothing there; slips at the places will mostly tie).
- **B4: fails** (the busiest arrangements, 54 and 55 with drums and eighth-note guitar, slip most).
- **Song 60's verses:** slip on both streams, at a rate a minute no lower than the seven songs' median; so PR07 as written would mark the kept verses, as songwriting warned. I hold this weakly: the verses are syncopated in sixteenths and eighths, but I have not read how often their onsets fall on off-beats.

If these hold, PR07's formula as the page writes it is out on the bench: not because the beat does not matter, but because a linear oscillator correcting at every onset, subdivisions included, is both too quick to be lost by a shifted line and too easily pulled by eighths. The page would need the oscillator to correct only at onsets near its expected beats (or to weight onsets by metric strength), with the gains read from listeners for that case. That is research vectors' to restate, not the bench's to change.

## What this reading cannot say

Seven songs, one break a song, one strength. The beat is read from the notes' onsets only (no loudness, accent or timbre: a drum's kick and a hi-hat count the same). β is stated, not read; α is read from tapping to an isochronous metronome, not from listening to songs with subdivisions. A pass would say PR07 sees a shifted line at home; it would say nothing about whether songs that keep the beat are liked. Run once; if the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md`, the code is mended to this file, and both runs are reported.
