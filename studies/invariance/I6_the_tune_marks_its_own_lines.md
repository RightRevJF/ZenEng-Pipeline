# I6. The tune marks its own lines (test songs, derivation 6; ground: statistical learning)

**Mantra: engine checked** (Luthier v56, converted and searched: no Saffran, no transitional probability, no statistical segmentation; "boundary" appears only as form and section rules. TRIED.md on research-vectors: mean melodic surprise under a learned predictor failed as a ranker against popularity, and on CoCoPops arousal (Window 46). Neither asked *where* surprise falls against the song's own lines); **goal** (what the better of two sound songs has more of, against a work-level yardstick, P1 first); **mathematics first** (no song opened; `i6_align.py` runs on made-up songs only). Research vectors' derivations not read for this page.

## Self-check, 14 Dec 21:26, before anyone has read it and before any reading
Made-up stepwise diatonic tunes (`i6_selfcheck_probe.py`, 200 draws each, output beside it): lines that move by step inside and start on any degree read **ALIGN 0.70 to 0.77 whatever the form** (8 distinct lines 0.756; ABAC ABAC 0.766; AAAA BBBB 0.696) **and whatever the line endings** (on the tonic 0.735; on a random degree 0.697). Between 81% and 98% of draws sit above 0.5.
- **So most of ALIGN's level is pitch proximity, not the song's own statistics:** stepping inside a line and moving freely between lines already marks the lines. That is a near-universal property of melodies, and the arena's step-size and leap measures, which read the same proximity, failed as rankers (TRIED §4).
- **Falsifier 2 (our seven above 0.5) is withdrawn:** it would pass for almost any stepwise tune, so it tests nothing.
- **I6 makes no claim across songs.** Its law stands only as a comparison of two settings of one song, which is what P1 reads: where one side's notes move a line start or end so that the boundary is more or less marked by the song's own counts, the kept side has the higher ALIGN.
- The pairs in `FALSIFYING_PAIRS.md` (I6-a, I6-b) are of that kind and stand.

## Mended 15 Dec, before any reading, after judging research's check (`math_checks/I6_CHECK.md`, 02:17)
Steps 1, 3, 4 and 6 hold; step 5 follows at the seams. Three mends:
- **A. Falsifier 1 counts only seam pairs:** pairs whose changed notes include a line's first or last note. Pairs changed only inside lines move ALIGN too (0.80 of one-note changes, through the song-wide recount), but the law does not speak to them: **reported apart, judging nothing.**
- **B, stated:** a song whose lines always join the same way (every line home to the tonic, every next line from the 5th) reads below 0.5 (0.359 against 0.686 for free starts). At P1, a choice that makes a line start like the song's other line starts reads as worse.
- **C, stated:** an extra syllable on a repeated pitch reads as unmarking the lines (falls in 0.56 of cases). **Pairs whose sides differ in syllable count are reported apart.**
- Stated also (E): rests and held last notes change nothing; pairs that differ only there give no reading.

## Answered 15 Dec, before any reading, to research vectors' check (`reports/research_vectors/math_checks/I6_CHECK.md`, 08:55)
Steps 1, 3, 4 and 6 hold, and step 5 at the seams, on both readings.
- **A. "More" does not meet the mathematics order's item 4, and I say so.** ALIGN's ceiling, 1, is the measure's range, not a derived bound. The axioms give no cost for a song marked too clearly. Research vectors' candidate fits: a line that is a fixed figure is learned as one unit (M2) and wears no differently, so ALIGN 1 carries no cost the axioms name. I6 stands as a monotone law, its order item unmet, and is read only within a song between two settings, as P1 reads it.
- **B. Global, not local: a stated choice.** Saffran et al.'s listeners cut where transitional probability dips against its neighbours. ALIGN compares every line start with every inside transition in the song. The two agree when the song's lines are alike. Research vectors built no song that splits them, and neither have I. Stated as a choice.
- **C. Degrees fold the octave:** an octave leap reads as a repeated note. A stated limit; a line that starts with an octave leap is undercounted as a boundary.

## Written first: what the better song has more of
**Of two sound songs, the better one's tune tells a first-time listener where its lines begin.** Inside a line, each note follows the last as the song has taught it to. At the start of a line, the next note is one the song's own habits did not settle. So a listener who has never heard the song finds its lines where the writer drew them, from the notes alone.

## Axioms (each one sentence, with source and constant)
1. **Listeners find units in a continuous sequence where transitional probability dips.** Adults and infants exposed to a stream of tones learned the "tone words" whose internal transitions were certain and whose boundaries were not (Saffran, Johnson, Aslin and Newport 1999, after Saffran, Aslin and Newport 1996 for syllables). The same holds for musical timbres (Tillmann and McAdams 2004).
2. **In song, pitch statistics that coincide with the word units speed their learning.** Listeners learned an artificial language's words from a sung stream, where each syllable was tied to its own tone, but not from the same stream spoken, in the same seven minutes (Schön, Boyer, Moreno, Besson, Peretz and Kolinsky 2008). *Stated as a risk:* Larrouy-Maestri, Leybaert and Kolinsky 2013 found the sung advantage in experts but not in non-experts.
3. **The tune is coded by scale degree on a moving tonic** (I1's axiom 4: Dowling 1978). So the states the listener counts transitions between are degrees, not absolute pitches.
4. **A song's lines are the units its writer means the listener to hold.** That the better song is the one whose units are learned as written is **assumed here, not read.** It links to M2's spread: a unit must be found before it can be carried.

**Stated, not read:**
- The listener counts transitions over the song's whole length, as one hearing of it gives (the learning phase of axiom 1's studies), with no prior from other songs.
- Degrees only: duration, rests and words are other boundary cues, left out so that the quantity reads what the pitches alone teach.
- MIN_STARTS = 4 line starts for a reading.

## Steps
1. **The listener's statistics.** By axioms 1 and 3, after a hearing the listener holds TP(x → y) = count(x then y)/count(x then anything) over the song's degrees. Each arrival j has surprisal s_j = −log₂ TP(d_{j−1} → d_j).
2. **Where the listener cuts.** By axiom 1 a unit boundary is heard where s is high, and none where s is low.
3. **What the writer decides.** The writer draws the lines; the tune decides where s is high. They agree when line starts are the high-surprisal transitions.
4. **The quantity.** ALIGN = the probability that a line-start transition is more surprising than a transition inside a line (ties half): the area under the curve that separates the two. 1 means the tune's statistics mark every line; 0.5 means they say nothing; below 0.5 they cut across the lines.
5. **The law.** By axioms 2 and 4, of two sound songs the better has the higher ALIGN.
   - **It is "more":** the axioms give no cost for a line the tune marks too clearly.
   - **Where it is silent:** a song whose every transition is certain (one figure throughout) reads 0.5, as does one with no structure. Its lines are told by other cues, which I6 does not read.
6. **Invariance.** Degrees are unchanged by transposing tune and key together, and TP has no time in it, so ALIGN is a function of the work's notes and lines (I2's narrowed step 1), not of a version's key or tempo.

## The quantity (coded in `i6_align.py`; selftest 5 of 5 on made-up songs)
- **Input:** the sung notes in order (midi, line), and the declared key regions (as I1).
- **Per song:** TP over degree bigrams from the whole song; s per arrival; ALIGN over line-start against inside transitions.
- **Checked on made-up songs:**
  - three three-note "tone words" with disjoint degrees, one per line, in random order: ALIGN 1.0;
  - the same notes with every line drawn one note into the next word: ALIGN 0.255;
  - transposed with its key: unchanged;
  - fewer than 4 line starts: no reading;
  - one figure throughout (every transition certain): 0.5.

## What would show it false

**P1 thresholds (14 Dec, before any reading):** "more than half" passes a law no better than a coin 34% to 50% of the time. So falsifier 1 is read by the P1 harness's own verdict (p1h.py, BENCH.md B1: all 11 places, passes at 9 or more right, out at 6 or fewer, else unsettled; the writer's six, passes at 6 of 6), not by "more than half" (corrected 23:35; `studies/p1_power/WHAT_P1_CAN_SHOW.md`).
1. **P1 first (work-level), mended 15 Dec: seam pairs only** (a changed note is a line's first or last; syllable-count pairs and inside-only pairs reported apart). Of these, take the pairs whose two sides differ in ALIGN (any note change moves the song's statistics; a difference under 0.005 is a tie). **Predicted: the kept side has the higher ALIGN in more of them than not.**
   - **Kill:** wrong on most.
   - **If none qualify, P1 cannot read I6, and that is no pass.** Said now: one changed note moves a few transitions, so most P1 differences will be small.
2. ~~**Our seven (verification, a prediction written before any reading):**~~ *(Withdrawn at the self-check: almost any stepwise tune passes it.)* a sound song's tune marks its lines above chance: ALIGN > 0.5 on most of the seven. **Kill:** ALIGN ≤ 0.5 on 4 or more. The engine computes no transitional probabilities, so this is not true by construction.
3. **B2 probes are not a test:** moving notes to cut across a line lowers ALIGN by construction, as selftest 2 shows.
4. **What could fail:** axiom 4 (the writer's lines are the units that matter) and axiom 2's reach, which rests on one study with a failed replication in non-experts. And a real listener carries priors from every song heard before, which may mark boundaries that this song's own counts do not.

## On P1 (judging research, 15 Dec 15:23): out by its rule
Five of the eleven places qualified under I6's seam filter, and four of those were read right. P1's rule for all 11 places marks 6 or fewer as out, and five counted pairs could not reach 9. **I6 is out on P1 by the rule written first.** No rescue: the rule's denominator was fixed before the reading, and I said in WHAT_P1_CAN_SHOW.md that the harness's verdict decides. What I6 says about the tune and its lines stays as a derivation; P1 holds nothing more for it.
