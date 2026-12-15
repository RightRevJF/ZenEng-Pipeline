# I7. The tune carries its own clock (test songs, derivation 7; I1's time frame, left open there as I1b)

**Mantra: engine checked** (Luthier v56, converted and searched: no Povel, no Essens, no clock induction; syncopation is read on the drums (Window 47, Witek's inverted U) and as stress against beat for the words (STRESS_BEAT, PR03). TRIED.md on research-vectors: the arena's "on-beat rhythm surprise" failed against popularity; PR07, the beat entrained, was struck because the band holds the beat. Nothing reads whether the **sung line alone** induces its own metre); **goal** (what the better of two sound songs has more of, against a work-level yardstick, P1 first); **mathematics first** (no song opened; `i7_clock.py` runs on made-up lines only). Research vectors' derivations not read for this page.

## Self-check, 14 Dec 20:22, before anyone has read it and before any reading
On a made-up probe, a line of plain half notes in 4/4 read CE 0.567 at the quarter-note beat: every other tick fell between onsets and was charged as silence. It read worse than a line of anticipations (0.321), though half notes are the plainest metre there is. **Mended:** CE is read at the declared metre's beat and half-bar levels (4/4: quarter and half; 3/4: quarter; 6/8: dotted quarter), one level for the whole song, and the least is taken. The half notes now read 0.188 at the half-note level. Selftest 6 of 6.
- *Corrected at 20:54, writing the falsifying pairs:* the bar was first allowed as a level too. With one tick a bar, any line whose onsets fall on downbeats reads 0, so the bar level made CE nearly blind. It is not a level.
**A limit, stated:** Povel and Essens' rules accent only the ends of a run of equal intervals, so a long steady run (even quarters) reads middling (0.19 to 0.22) at every level. That is the model as published; a checker may judge whether it bears on sung lines.

## Mended 15 Dec, before any reading, after judging research's check (`math_checks/I7_CHECK.md`, 02:17)
- **The run unit is fixed at the metre's subdivision** (the eighth, in 4/4, 3/4 and 6/8), the same for both sides of a pair, not each line's smallest gap (B: one eighth flipped a whole line). Povel and Essens' patterns always held their unit; a sung line need not, so the unit is supplied.
- **CE is read at the declared beat only** (4/4 and 3/4 quarter, 6/8 dotted quarter). The half-bar level of 20:22 is withdrawn: it let a line with onsets between the beats read 0.000 (A), and gave 4/4 two chances where 3/4 and 6/8 had one (F). Half notes now read their silent beats again: the held-note limit stands, stated.
- **CE now rises with syncopation:** straight 0.000, one anticipation and two read upward, tresillo 0.500 (selftest 7). I7-c is now the clean test against Witek that the page wanted (straight 0.000 against tresillo 0.500).
- **At P1:** only pairs whose line breaks are the same (C: shorter lines read better); pairs whose sides differ in syllable count on a held note are reported apart (E).
- **B4:** CE's level mostly reads how many beats begin a note (r 0.845 with beat coverage, D). The rated-songs falsifier is read with the metre held fixed, and its result is said to be one of beat coverage as much as clock.
- Selftest 7 of 7.

## Withdrawn 15 Dec, before any reading, after research vectors' check (`reports/research_vectors/math_checks/I7_CHECK.md`, 09:23)
**The law is withdrawn. Nothing has been read on any song or on P1.**
Povel and Essens' accent rules are defined for patterns built on one unit, where a "run" is tones at that unit's distance. A sung line has no such unit, and every way of supplying one has made CE read the note values rather than the clock:
- **the line's smallest gap** (14 Dec): one added eighth flipped a whole line (judging research's B);
- **a fixed eighth** (02:44): even sixteenths and triplets read a perfect clock (0.000), and a dotted pair read 0.000 against 0.219 for straight eighths of the same shape (research vectors' A);
- **runs of equal intervals of any size** (research vectors' suggestion, coded now): sixteenths, triplets and eighths now read alike (0.219), but a dotted pair still reads **0.031** against straight eighths' **0.219**, the same shape of one note between beats; and straight quarters read 0.188, where a line of runs of three with accented ends reads 0.000.

The fault is in carrying the published rule to sung lines, not in any one unit, so a fourth unit would be a rescue. **I7 is left as tried.** What stays true: I1's time frame remains open, and the decisive pair against Witek (I7-c) needs a clock model built for sung lines, with listener constants, which I do not have. Judging research's D stands as a finding about the attempt: its CE mostly read beat coverage.
`i7_clock.py` keeps the last form (runs of equal intervals) and the two earlier readings (`unit="eighth"`, `unit="line"`) for the record.

## Written first: what the better song has more of
**Of two sound songs, the better one's sung line, heard alone, beats its own time.** The notes a listener hears as accented fall on the song's beats, so a voice singing it unaccompanied still carries the metre. I1 found the same for key: a tune sung alone must carry its own frame. I1 left the time frame open for want of a listener model with constants. Povel and Essens' clock model is that model.

## Axioms (each one sentence, with source and constant)
1. **A tune travels as a melody sung alone** (I1's axiom 7: Levitin 1994; Halpern 1989). So its metre, like its key, must be recoverable from the line itself, without the band that PR07 found holds the beat.
2. **Timing alone makes some tones accented:** an isolated tone, the second of a pair, and the first and last of a run of three or more (Povel and Essens 1985, after Povel and Okkerman 1981).
3. **A listener codes a rhythm against an internal clock, and codes it better the less the pattern contradicts that clock.** Patterns that more readily induce a clock were reproduced more accurately (Povel and Essens 1985). A clock's counter-evidence counts each tick that falls on silence with weight **W = 4**, and each that falls on an unaccented tone with weight 1. Patterns that fit a metrical framework are represented and reproduced accurately (Essens and Povel 1985).
4. **A song's metre is the writer's declared bar and beat.** That the better song is one whose line carries its declared metre is **assumed here, not read.**

**Stated, not read:**
- The accent rules' runs use the line's smallest inter-onset interval as their unit: Povel and Essens' patterns were built on one.
- A tone held across a beat counts as silence at that beat, because the model is of onsets. This is a stated limit for sung lines, where held notes are common.
- Each line is read on its own, from its first onset to its last, so the line's final held note and the rest after it are not charged.

## Steps
1. **The accents.** By axiom 2, each line's onsets carry accents from their timing alone, with no pitch, words or band.
2. **The counter-evidence.** By axiom 3, against the declared clock (period = the beat, phase = the downbeat), C = 4 × (ticks with no onset) + 1 × (ticks on an unaccented onset). CE = C/(4 × ticks) runs from 0 (every tick an accented onset) to 1 (every tick silent).
3. **The law.** By axioms 1, 3 and 4, a line with less counter-evidence is coded more accurately when sung alone. So of two sound songs, the better has the lower CE. It is "more" clock evidence, on this axis alone.
4. **Invariance.** CE uses onsets in beats, so it is unchanged by any tempo (I1's axiom 2) and by transposition, which it never reads. It is a function of the work's rhythm and its declared metre (I2's narrowed step 1).
5. **The alternative, named:** Witek et al. 2014 found wanting to move and pleasure both peak at medium syncopation, on drum patterns. The engine already holds that on the drums. If it also held for the sung line, the kept sides at P1 would cluster at middle CE and lose at the bottom. That is the reading it predicts, and I7 does not.

## The quantity (coded in `i7_clock.py`; selftest 5 of 5 on made-up lines)
- **Input:** the sung notes' onsets (in beats from the first downbeat) and lines, and the clock's period (1 for a quarter beat; 1.5 for a dotted-quarter beat in 6/8).
- **Per line:** accents, C and ticks. **Per song:** CE = Σ C/(4 Σ ticks) at the declared metre's beat and half-bar levels, and the least of these (mended 14 Dec; the bar is not a level). RANK (a print): the declared phase's place among the four quarter-beat phases.
- **Checked on made-up lines** (4/4, quarter beat):
  - runs of three with their accented ends on every beat: CE 0, RANK 1;
  - the same pushed an eighth late: CE 0.571, RANK 2;
  - eight even quarters (a run of eight: only its ends accented): CE 0.188;
  - anticipations (0, 1, 1.5, 2.5, 3, 4, 5.5, 6): CE 0.321;
  - a note held over three beats: CE 0.438;
  - every onset and the period scaled by 1.5: unchanged.

## What would show it false

**P1 thresholds (14 Dec, before any reading):** "more than half" passes a law no better than a coin 34% to 50% of the time. So falsifier 1 is read by the P1 harness's own verdict (p1h.py, BENCH.md B1: all 11 places, passes at 9 or more right, out at 6 or fewer, else unsettled; the writer's six, passes at 6 of 6), not by "more than half" (corrected 23:35; `studies/p1_power/WHAT_P1_CAN_SHOW.md`).
1. **P1 first (work-level):** take the pairs whose two sides differ in the rhythm of the named place's lines, so that their CE differs by more than 0.005. **Predicted: the kept side has the lower CE in more of them than not.**
   - **Kill:** wrong on most.
   - **If none qualify, P1 cannot read I7, and that is no pass.**
2. **The rated songs (B4), second:** CE is per tick, so it compares across songs. The rank by CE runs against the rating (Kendall's τ < 0). **Kill:** τ ≥ 0. Fewer than 8 rated songs is under power, and no pass.
3. **B2 probes are not a test:** shifting a line off the beat raises CE by construction, as selftest 3 shows. **Our seven are not a test either:** the engine sets stressed syllables on beats, which lowers CE by design.
4. **What could fail:** axiom 4 and axiom 3's reach. Povel and Essens' patterns were short tone sequences reproduced at once, not sung lines remembered. And the held-note limit: a line of long notes reads as silence on its beats, so CE may read a ballad's held notes as weakness.
