# Judging research, run 14: the new system with the four tweaks, run live

28 November 2026, about 13:00 to 13:50 ET, at Jason's word. Rules: 46cd8ef7 (plan and predictions, before any outcome); e1c1ef33 (the outcome tests' code, before their joins); 54bc986e (the search's picks, before the sealed half). K = 4, α .0125. No paper; no agent brainstorm (a live run; the orchestrator designed the tests from run 13's findings).

## In three sentences
The engine side of the new system works: in 3/4 and 4/4 the engine's melodies are told from real songs almost perfectly, and the building-block tables now say exactly which bars real songs use that the engine never writes (straight eighths and plain quarters in 4/4; three quarters and a dotted half in 3/4), and the rule trial sorts which gaps a gate can fix (repeated notes) from which need a change to how lines are made (phrase length). The second source helped: on Lakh MIDI melodies, run 13's rhythm formula landed almost on its prediction (+0.027 against +0.03), though too weakly to count. The search, on a fresh split of the same songs, found nothing above chance, which shows it needs more songs before it can discover anything of the size the notes carry.

## The tests
| Test | Prediction (first) | Result | Verdict |
|---|---|---|---|
| engine_gap34: 3/4 builds against real 3/4 | AUC ≥ 0.85; 3 checks | AUC 0.997; 3 of 4 checks true | no outcome |
| rule_trial: gates on 4/4 builds | 5 checks | 4 of 5 true; phrase length unreachable by any gate | no outcome |
| blocks: bar cells and 8-bar forms | 3 checks | 0 of 3 true, but the tables are the finding | no outcome |
| lakh_rhythm: run 13's formula on Lakh | +0.03 | +0.027 (SE 0.015, p .079) | estimate (power 0.14) |
| search14: 3 picks on a new split | +0.019, −0.015, +0.016 | +0.004, −0.002, +0.003 | estimates |

## What the engine still lacks (4/4 and 3/4)
- Plain grid bars. 4/4: straight eighths 4.3% of real bars against 0.1% of the engine's; four quarters 3.1% against 0.9%; two halves 2.2% against 0.3%. 3/4: three quarters 14.2% against 0.3%; a dotted half 12.1% against 1.4%; half plus quarter 7.0% against almost none.
- Bars real songs never use and the engine does (4/4 x....x...x.x....: 1.3% of engine bars; 3/4 x..x......x.: 3.3%).
- Whole-bar repetition (AAAAAAAA, ABABABAB) instead of the engine's two-bar loop after an opening bar (3/4: ABCBCBCB 16.7% of engine windows, 0 real).
- Long phrases: real 18 notes a phrase, the engine 7.5 to 9.5; one phrase per 8 bars in real 3/4, four in the engine's. No gate reaches this; it is made where lyric lines become phrases.
- Repeated notes (4/4: 0.18 real against 0.39; 3/4: 0.065 against 0.23): a gate on this raises realness by about half a log-odds and keeps 11% to 46% of builds.

## Do I like the new system?
Mostly yes, with one part to rebuild. The engine comparison, the building-block tables and the rule trial produce concrete, checkable rules every pass, with unlimited data, and today's tables answer an open engine gap (pop's six bar rhythms a section). The second source is worth keeping: it gave the first independent replication-shaped result. The formula search, as built, is underpowered: on a fresh split it found noise. It should search on pooled Hooktheory and Lakh songs (about 14,000 within artist), with fewer, grounded candidates (the gap list and the cell tables give them), and use the other source as the sealed check.

## For the maintainer (proposed, rule first, nothing in the engine)
- **R14-1. The pop bar cells as a reading.** Read the kept songs' share of plain grid bars (the table above) and of never-seen cells, then the builds'. It bears on the standing 3/4 gap (8 to 9.5 bar rhythms a section against pop's 6).
- **R14-2. Repeated notes as a gate trial.** On spent songs only: the builds over the real 75th percentile of repeated notes passed over, read against the kept range first.
- **R14-3. Phrase length is made, not chosen.** Real pop phrases run about two lyric lines (18 notes); the engine breathes after every line. A form for joining lines is a generator change, for the maintainer to weigh.
- **R14-4. Data request:** a spent 6/8 record with the settled 6/8 package, committed, so the 6/8 comparison can run.

Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); Discogs-VI 20240701 (CC BY-SA 4.0); the Luthier engine, run read-only.
