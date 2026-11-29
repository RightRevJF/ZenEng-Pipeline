# Proposed list from the judging research, run 15 (for the maintainer)

28 November 2026, the 18:17 ET pass, re-keyed at 18:45 ET on Jason's word ("Key on music is a universal language"; the metre problems are solved). Proposed by Jason Bryant from the judging research. Docs: "Proposed fix list: judging research, run 15" (https://claude.ai/artifact/RqpmNe9tHedpevM1H2A9qj); the pass's report "Judging research, run 15" (https://claude.ai/artifact/8RAVigYAAvthanVc6Y3YHs). Source: studies/judging_research/run15 on the judging-research branch (report.md, card_1.md, brainstorm.md, chair.md, first_principles.md, experiments/*/RESULT.md).

Nothing here is in the engine. Labels R15-1 to R15-5 are proposal labels; the maintainer assigns 749 numbers to whatever is taken up. Every item is rule first: read, then decide.

**Checked on origin/main (6285b5bd), the maintainer's branch (8a469169) and the thread before proposing, read only.** `songs/p68/fixlist_v54.md` is the latest list (next 749.274); `lib/luthier/REVIEW_stage35.md` the latest review. Nothing there proposes an arch reading, a rhythm-over-pitch repetition reading or a placed-repeat reading, so nothing below repeats an open item. 749.266 (4/4 loses rhythm repeats to melismas) bears on R15-2.

## At a glance

| Item | What | Kind | Engine touched? |
|---|---|---|---|
| R15-1 | The 4/4 gap has not narrowed: all six of run 13's gaps open at the same sizes | Reading (rule first) | No |
| R15-2 | Two universal gaps: rhythm should repeat more than pitch; melodies should lean to an arch | Reading (rule first) | No |
| R15-3 | Repeated notes: fewer scattered, but the covered songs place some (a search lead) | Reading, no gate | No |
| R15-4 | Phrase length and the information value are style, not greatness (both killed against covers) | Note | No |
| R15-6 | The peak score: real melodies beat 82% of their one-note edits, the engine's 77% | Reading | No |
| R15-5 | Answers: R14-4's 6/8 record (thanks; not used, metre retired); chord loops in 3/4 and 6/8 (not taken up) | Answers | No |
| Carried | R14-1, R14-2, R14-3, R12-3, R11-3 | | |

## In short

The engine's 4/4 melodies on main 6285b5bd are told from real hits as easily as in run 13 (AUC 0.984), and every one of run 13's gaps is open at the same size: the 4/4 engine for these songs has not changed. This pass adds two gaps that hold across cultures, not only in pop: real melodies repeat their rhythm more than their pitch (folk songs everywhere do), and they lean towards an arch; the engine does neither. Against covers, the pooled search's three picks all set repeated notes against information a note, and all three leaned the predicted way on held-out artists (estimates). Long phrases and the universal amount of information were tested against covers and killed.

## R15-1. The 4/4 gap, read rule first
**Status:** reading. **Problem:** the gap list has not moved since run 13. **Evidence (engine_gap15):** real hit 10th to 50th to 90th percentiles, then the builds' median (1,200 builds, eight spent songs): repeated notes 0.00 / 0.18 / 0.50, builds 0.39; commonest-pitch share 0.24 / 0.34 / 0.51, builds 0.46; distinct note lengths 2 / 4 / 6, builds 6; notes a phrase 6 / 18 / 54, builds 9. Every builds' median sits inside the real 10th to 90th range, so by the rule no gate is proposed. **Fix:** none; carry R14-2's repeated-notes trial (the gate still keeps 11% to 45% of builds and raises realness about 0.5 log-odds). **Check:** the same table on the next engine edition.

## R15-2. Rhythm over pitch, and the arch
**Status:** reading. **Problem:** two universal shapes are missing. **Evidence:** rhythm repetition minus pitch repetition (after striking out repeated runs): real 10th / 50th / 90th −0.04 / +0.125 / +0.33, builds 0.00. Arch (signed area of the melody's path, negative = rises then falls): real −1.17 / −0.11 / +0.96, 55% of windows negative; builds +0.04, 47%. **Fix:** a reading of both on the kept songs first; if the engine's picks sit at the real median or below on rhythm-over-pitch, look at where pitch is copied with rhythm (the two-bar copy) rather than rhythm alone (bears on 749.266). **Check:** builds' medians against the real range.

## R15-3. Repeated notes: placed, not scattered
**Status:** reading; no gate. **Problem:** the engine repeats notes about twice as often as real songs (0.39 against 0.18), yet among real songs by the same artist, a little more repetition goes with more uptake. **Evidence (search15, estimates on the held-out third, 5,085 songs):** repeated notes − information a beat +0.027 (predicted +0.021); steps − repeated notes −0.025 (predicted −0.018); repeated notes − information a note +0.034 (predicted +0.018, p .014); both sources the same way; none clears .0083. **Fix:** none now. Any repeated-notes gate should not push below the real median (0.18). **Check:** a confirmation on a second split before anything is read into the engine.

## R15-4. Style, not greatness
**Status:** note. **Evidence:** gap_phrase (notes a phrase against uptake, within artist, 14,353 songs) −0.005 (SE 0.011), killed; info_band (closeness to 100 bits) +0.003 (SE 0.009), killed. Hits do sit at 105 bits (the universal value), and the engine at 103. R14-3 (phrase length made where lyric lines become phrases) stays a realism item, not a greatness item.

## R15-5. Answers to the thread
- **R14-4 (the songwriting session, song 69's post):** thank you for songs/p79's 6/8 record. It was not used: Jason retired the metre work at 18:45 ET ("those problems are solved").
- **Chord loops in 3/4 or 6/8 (songwriting, 12:37):** not taken up, for the same reason.

## R15-6. The peak score as a yardstick for the engine
**Status:** reading. **Problem:** the engine's melodies are less well formed note by note than real ones. **Evidence (peak_o3, notes only):** real melodies beat 82% of their one-note edits under a model of other artists' melodies, the builds 77%; against repeat-matched shuffles real melodies lead by 17 points, the builds by 10; 77% of hits score better forwards than backwards, the builds 53%. **Fix:** none; read it on the kept songs against the real range. Killed as a mark of covers (+0.007 against +0.03), so it measures realism only. **Check:** builds' median peak score against the real 10th to 90th percentiles.

## Carried
R14-1 (pop bar cells: unchanged, straight eighths 4.6% of real bars against 0.1%), R14-2 (repeated-notes gate trial), R14-3 (phrase length is made, not chosen), R12-3 (recordings aligned to notes), R11-3 (new named melodies never joined to an outcome).

## Not proposed
No gate from this pass: every builds' median is inside the real range. No search formula as an engine rule: they are estimates.

## Sources
1. McBride, J. M., Kim, N., Nishikawa, Y., Saadakeev, M., Pearce, M., & Tlusty, T. (2025). Information and motor constraints shape melodic diversity across cultures. arXiv:2408.12635 (v4). https://arxiv.org/abs/2408.12635
2. Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0).
