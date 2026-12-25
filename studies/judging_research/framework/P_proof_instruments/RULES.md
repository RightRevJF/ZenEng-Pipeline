# The proof instruments for 27 Dec: the inward half (judging research, 24 Dec 2026)

**Built at the maintainer's word of 24 Dec 11:07: "prepare the inward half so it can run on the morning of the 27th ... all made-up material, expectations blank until a candidate system is chosen. Build the instruments; run nothing."** Nothing here has been read on any window's system or quantity. The only code run is the builder and a self-test on two toy measures that are no one's system (`selftest_output.txt`).

The plan is `ideas/JOB_B_what_counts_as_proof.md`, now section 7 of the maintainer's MAP_of_causes. Its rule is that a law is proved by what it forbids, on stimuli built to test it. These are the stimuli for four of its six tests, the four that need no listener.

## Files
- `build_instruments.py` builds every song from stated rules and seeds. `instruments.json` is its output (404,565 bytes). Its sha256 is in `INSTRUMENTS_SHA256`, and the reader refuses a file that differs.
- `ceiling.py` is the exact ideal listener for P3.
- `read_instruments.py` reads one system on all four instruments. It has a guard and a `--selftest`.
- `EXPECTATIONS_TEMPLATE.md` must be copied, filled and pushed for each system before it is read.

## The songs
Every song is eight lines of seven notes. Each line is two bars of 4/4 at 90 beats a minute, so 5.33 s a line, in C, with two chords a line. The record shape is the one studies/yardstick uses, plus `tempo_bpm`. A song's `meta` says how it was built. **A system must not read `meta`.** The tunes are bounded stepwise walks to stated line endings. They are not meant to be good music. The instruments test what a system forbids. They do not test whether a song is good.

| Instrument | Songs | What is built |
|---|---|---|
| **P2, cancellation** | 16 | 4 tunes × 4 rhythm plans, fully crossed. The maintainer's 3 × 3 is A1 to A3 × R1 to R3. A1 is JOB_B's worked song, with endings 5 2 5 1 6 4 2 1. Each tune keeps its chords under every rhythm. Each rhythm is the same under every tune. Both facts are asserted in the build. |
| **P1, matches** | 144 | 12 beginnings (4 lines) × 12 endings (4 lines), for the Hankel table V(beginning, ending). The beginnings form 7 built pairs plus an identical control. The build prints which plain note facts each pair holds equal (line-ending degrees, JOB_B's open count, last ending, pitch multiset, intervals within lines, rhythm). |
| **P3, ceiling** | 240 | Drawn from a stated generator G. Phrases are 2, 3 or 4 lines long, and a song may start mid-phrase. A phrase's last line ends on the home degree with probability .85, any other line with .05. Interiors carry nothing about the phrase length. The question: having heard t lines, is line t+1 the end of a phrase? There are 1,680 questions, and 599 of the answers are yes. |
| **P6, reversal** | 56 | The 16 crossed songs and the 12 beginnings joined to E01, each with its line order reversed and each played backwards. |

**The ceiling (a property of the stimuli, not of any system).** The ideal listener knows G, holds its last M line-endings and knows how many lines it has heard. Its d′ for M = 1 to 8 is 0.81, 0.94, 0.93, 1.39, 1.48, 1.57, 1.59 and 1.59. No listener with memory M can beat d′(M). The small dip from M = 2 to M = 3 is sampling in pooled AUC; the ideal cannot lose in expectation.

## What a system supplies
- `V(song)`, its one verdict on a whole song.
- Optionally `STATE(lines)`, its declared state after some lines.
- Optionally `CLOSE(song, t)`, its expectation that line t ends a phrase.
- Optionally `MEMORY_LINES`.

All of these are computed from notes alone.

## The verdict rules (forbidden outcomes; fixed now, before any system exists to read)
**P1, matches.**
- If the system declares STATE, any two beginnings with equal declared state whose rows differ by more than τ are a **forbidden outcome**. A row difference is the largest difference of V over the 12 endings, divided by the median difference between all pairs of rows. Such a pair means the declared state is not the whole state, so the system must name more.
- Without STATE, the number of singular values of the centred table above τ × the largest is reported. That is the number of independent quantities the verdict carries on this table. It is a description, not a verdict. (For a nonlinear verdict it is an upper reading, not the state's size.)
- τ = 0.05 unless the system's EXPECTATIONS file sets another before reading.

**P2, cancellation.**
- Single cancellation: the order of two tunes must not reverse across rhythms, nor two rhythms across tunes. That gives 6 tests in the 3 × 3 and 12 in the 4 × 4.
- Double cancellation (Luce and Tukey 1964): every ordered choice of three tunes and three rhythms whose two antecedents hold.
- Differences within 0.01 SD of the table count as ties.
- If the system claims its verdict is a sum of a tune part and a time part, any failure is a **forbidden outcome** for that claim.
- If the system makes no such claim, 0 failures means a sum may exist, and 1 or more means no sum of the two parts can give its order, whatever the weights. That is a fact about the system, and it goes on its page.

**P3, ceiling.**
- d′ is computed from the system's CLOSE scores; only their order is read.
- d′ above d′_ideal(M declared) + z·SE is a **forbidden outcome**. SE is from a bootstrap over songs (200 resamples), and z is the one-sided normal for α = .05/K.
- That outcome means the system holds more than it declares, or reads something G does not carry (with G built as it is, that would be a fault in the code).
- Efficiency η = (d′/d′_ideal)² is reported at M declared and at M = 8.
- Constancy of η needs a second generator, so it is not claimed from this one.

**P6, reversal.** If the system claims a one-way quantity (the map's "one-way"), either of two outcomes is **forbidden**:
- its verdict moves by more than 0.01 SD on fewer than 90% of the line-reversed or the backwards copies;
- it moves against the direction its EXPECTATIONS file declares on more than half of them.

A system that claims nothing one-way is reported only.

**K and α.** K is the number of the four verdicts above that the system's EXPECTATIONS file counts. P1, P2 and P6 are exact on fixed songs, so they have no sampling error and no α. Only P3 uses α = .05/K. Run 15's power rule is for correlations with uptake and does not apply to these exact checks. It does not apply to P3's ceiling either, whose N is fixed at 1,680 questions.

## How a reading is done (27 Dec or later, never before)
1. Copy the template to `EXPECTATIONS_<system>.md`. Fill every BLANK: which verdicts are counted, the claims (sum or not, one-way or not, and the direction), τ if it is not the default, and the system's declared memory span. Commit and push it.
2. Commit and push the system's module.
3. Run `python3 read_instruments.py <module> <system>`. The guard refuses unless the expectations file, the module, the reader, `ceiling.py` and `instruments.json` are committed and unmodified, HEAD is on origin/judging-research, and the instruments' sha256 matches.
4. Each system is read once. If the code is found not to do what this file says, the first run stays of record. The fault is declared in a committed file, the code is fixed to this file, the reading is run again, and both are reported.

## What these instruments cannot say
- They are made-up songs built by this window. A system's behaviour on them says nothing about listeners: that is the outward half, which waits on the writer.
- They test what a system forbids, not whether its verdicts are right about music.
- P3's ceiling holds only for G. Real music has no known generator, which is why the outward half needs listeners.
- P1's pair labels use JOB_B's open count, one candidate's state. A system's own STATE regroups the beginnings in the reader.
- Twelve beginnings and twelve endings bound the rank P1 can show at 11.
- The instruments were built by a window that has read every window's idea pages, so they may unknowingly favour some quantity. The guard and the blank expectations limit that bias but do not remove it.

## Added 25 Dec 2026, before any system was read: a second family of songs for returns and the signing of ends
Added at the maintainer's word of 25 Dec 10:26. Judging research's own count showed that only 14 of these 400 songs repeat a line, and that 338 end every line on a two-beat note. So returns, and the finding of line ends, were hardly tested here. Those are the centre of two of the three listeners.

The second family is in `../P5_parting/parting.json`, built by `build_parting.py` from stated rules and seeds. It has three parts:
- **RETURN**, 32 songs. An A B A C A B A D plan, with the returns in four forms:
  - none;
  - whole;
  - changed early, where note 2 moves one step;
  - changed late, where note 6 moves one step. The last note never moves, so the line keeps its end degree.
- **ENDSIGN**, 40 songs. Every line's end is signed in one of five ways: a long note; a silence; a return of the line's opening three-note figure; no sign at all (eight equal notes); or mixed.
- **REVERSED**, 144 songs: the copies of all of these for P6.

How they are read, by `../P5_parting/read_join.py`:
- **P6** on the reversed copies is read exactly as P6 above, and reported apart from it as P6b.
- **The finding of ends** is reported for each sign, and is not a verdict.
- **P5** contrasts are read under `../P5_parting/RULES.md`.

Nothing above this section is changed.
