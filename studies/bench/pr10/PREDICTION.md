# The bench's reading of PR10, sung words within the listener's rate (rule file; judging research, 13 Dec 2026, 18:17 pass)

**Mantra: engine checked** (PR10's page, `reports/research_vectors/principles/PR10_the_words_within_the_listeners_rate.md` on research-vectors at 5e8440dd; `principles/CONSTANTS.md`: R = 39 bits a second, Coupé et al. 2019, primary; V1's word stream, `studies/information/load.py` and `PREDICTION_V1.md` at the pin; test songs' probes P10_double and P10_slow_ctrl, `studies/framework/probes/probes.py` and `MANIFEST.json` at the pin 803a4bb6; `pr09/RUNS.md` on tempo; song 45's songbook, `songs/p49/songbook.md`: "♩ = 72", and its test report's item 378, the rushed line); **goal** (know from the notes and words alone that the music works: a ceiling on the words' information rate must see a line sung twice as fast and ignore it sung 10% slower before it is more than a print); **mathematics first** (the page's formula and prediction were written before any copy was read; this file fixes how the bench reads PR10 before `pr10.py`, `pr10_more.py` or `bench2.py` has read any record, place, probe or mark by it).

The checks are `../BENCH.md` with both amendments; the pin is **803a4bb6**, unchanged. The harness is `../bench2.py`, unchanged. The maintainer's posts of 13 Dec 11:08 and 12:10 put PR10 next; the ORDER of 15:45 keeps PR10 and PR06b's B3 in their place before the mathematics window's queue.

## What this window knows before the run (said plainly)

No PR10 reading has been taken on any record, probe, place or mark by this window. Read so far, to fix the reader: the probe manifest's notes (which line each probe changes), the formats of the records' words (below), which P1 records state a tempo (only song 60's: `pr09/RUNS.md`), and song 45's songbook tempo. No word's bits, no line's duration in seconds and no rate has been computed on anything.

**P10_double** takes the first line of the first refrain (Chorus 1 or Refrain 1, line 0; on song 76, which has no refrain, Verse 1 line 0) and halves every duration in it, words unchanged. **P10_slow_ctrl** sings the same line 10% slower. Both are made on 7 of 7.

## The reading, exactly (the page's formula; every choice the page leaves open is fixed here)

**Words.** Two record formats carry words differently, and each is read in its own way:
- **Production records** (52, 54, 55: `lead` notes carry syllables, `text` carries each line's syllables with a flag that the word goes on into the next syllable, e.g. `["For", true], ["ty", false]`). A line's notes (`oh_measures.Rec.lines()`, in time order) are aligned to that line's syllables: a note whose text equals the next syllable takes it; a note whose text equals the syllable just taken is a melisma of it; any other note takes no syllable. Syllables are joined into words by the flag. A note with no syllable carries no word.
- **Print-chain records** (70, 76, the Gardeners, every P1 record: each note carries its whole word). V1's rule: a run of successive notes in a line with the same non-empty text is one word; a note with empty text carries no word.

A word's text is lowercased with everything but a to z and the apostrophe removed; a word that is then empty is dropped. A word belongs to the line of its first note.

**Bits of each word** (V1's word stream exactly, `load.py`): in song order (lines in time order, words in order within each line), P(word) = 0.5 × P_English + 0.5 × P_song, where P_English = max(wordfreq's English frequency, 1e-7), or max(that, 1e-3) for a function word in V1's FUNCTION list (wordfreq 3.1.1 here; V1's version is not recorded), and P_song = the probability of the word given the word before, from an order-1 PPM (`lib/carol/measures.PPM`, as V1's `Short(1)`) that has learned the song's words so far (P_English stands in for it before the PPM has learned any word). Bits = −log2 P. A line sung again therefore carries few bits.

**Seconds.** Ticks (12 a quarter) × 60 / (12 × the record's quarter tempo), the tempo as `pr09.quarter_bpm` reads it (run 2's mended reader: × 1.5 for a print-chain 6/8, 9/8 or 12/8 record stating `bpm`; **None** for a record that states no tempo). A line's **sung duration** = its last note's end minus its first onset, over all the line's sung notes.

**Channels.**
- **OVER_RATE** (of record) = the share of the song's lines that carry at least one word whose **WORD_RATE** (the line's word bits ÷ its sung duration in seconds) is **over R = 39** bits a second (strict).
- Reported beside it, deciding nothing: **MEAN_RATE** (the mean WORD_RATE over those lines) and **MAX_RATE** (the highest).

**Cost at a place** (B1): over the lines with words that hold a sung note in the place's bars, the same quantity. A record with no tempo reads **None** at its places and for the song (counts against, BENCH.md).

## Through the bench

- **B1:** BENCH.md's three ways, every channel. **Said before the run: B1 is not readable.** Only pair 16 (song 60, `bpm` 116) states a tempo; the other ten pairs read None on both sides and count against. So B1 will be 0 or 1 of 11, which is "out" by the count rule but says nothing about PR10. It is reported as **not readable**, not as out.
- **B2, one counted test:** OVER_RATE, break **P10_double s1** (7 songs), control **P10_slow_ctrl s1** (7 songs), **control tolerance 0** (1e-9; BENCH.md's control rule counts a move either way). Critical count **7 of 7** songs telling (one-sided p .0078); power .8^7 = 0.21, counted. One pair a song. Said before the run: the page's own law lets a slowed line fall from over R to under it, so a control that *falls* is no fault of the law; BENCH.md's rule of record still counts it as moved. `pr10_more.py` reports which way any control move went.
- **B3: not read.** The page makes no claim on arousal.
- **B4:** the song's cost, every channel; OF_RECORD = OVER_RATE.

**Counted alpha-tests: B2 OVER_RATE, K = 1, alpha = .05** (bench2 counts it).

## Reported by `pr10_more.py` (decides nothing; run after bench2, under this same file)

- For each of the seven songs: the tempo read, the lines with words, the median, highest and 90th-percentile WORD_RATE, how many lines are over 19.5 and over 39, and the median bits a word; for the probed line, its words, bits, sung duration and WORD_RATE in the song and in both copies.
- **Songwriting's case, by name: song 45** (P1 pair 19, `songs/p49`). Its record states no tempo, so B1 cannot read it. Reported here only, both sides at the songbook's **♩ = 72** (one tempo, stated in the songbook; fixed now, before any reading): each of pair 19's four places, its lines' words, bits, durations and WORD_RATE, and the whole song's OVER_RATE and MEAN_RATE. The page says this case is in the theory's own table and is **reported, not credited**.

## Predictions (written before any reading)

- **B2, OVER_RATE: passes, 7 of 7**, held only moderately. A fresh word in the first chorus costs about 6 to 16 bits (about 1 bit more than its English frequency gives, before the song has sung it). A line of 6 to 10 words at our tempos lasts about 2 to 4 s, so I expect most probed lines to sit near or above 19.5 bits a second, and doubling to take them over 39. A tie comes where the probed line is already over 39 at its own speed (its doubling then changes no count), or where it is under 19.5: song 54's and 55's probed lines are 4 notes, short and quick at ♩ 120, and the Gardeners' lines are slow (♩ 78) and partly sung before. I expect one or two ties, which would leave B2 unsettled; I do not say which.
- **Control: 0 of 7 moved** (a 10% slowing moves a count only for a line between 39 and about 43 bits a second).
- **B1: not readable** (above).
- **B4: fails** on OVER_RATE, held weakly: the nines run at ♩ 120 (54, 55) and 81 (52), V3 and the original at 78, so the nines' lines are as fast or faster, and nothing in the formula ranks the nines first.
- **Song 45:** the set-aside "you're only in the next room" (sixteenths at ♩ 72) has a higher WORD_RATE than the kept, held line at every one of the three chorus places; whether either side crosses 39 I do not predict (I expect not: about 50 to 70 bits over about 2 s in chorus 1, and fewer bits in later choruses, where the words come again).

If B2 passes with its control still, PR10 has test 1 at home, and that is close to a check that the code reads durations, since the probe changes only durations. A pass would say nothing yet about whether songs under the ceiling are liked, or whether R, measured in syllable bits, is the right ceiling for word bits.

## What this reading cannot say

Seven songs, one break a song, one strength. Bits come from a word frequency list and the song so far: no grammar, no meaning, no rhyme, no singer's diction. R is from speech, in a different unit (syllable statistics, not word statistics), so the line at 39 is a ceiling borrowed across units, as the page says. Ten of P1's eleven pairs cannot be read for want of a tempo. Run once; if the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md`, the code is mended to this file, and both runs are reported.
