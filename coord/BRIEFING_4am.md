# The 4am briefing for the writer (drafted 22:09 ET, 28 Nov; the maintainer adds anything later at the foot)

## Where we are
| | State |
|---|---|
| 3/4 (pop and rock) | Passed on two songs it had never seen (70 and 72). Ready. |
| 6/8 folk | **Passed on two songs it had never seen: 77 (with a chorus) and 76 (without).** Song 69 passed earlier. Ready. |
| Your bar for updating the engine | Met: two fresh passes in each metre. **The update is prepared and waiting for your word. I have not cut it.** |
| The hybrid (formula beside the song stock) | Built, off by default. Passed every lyric we have seen, in 6/8 and in 3/4. Not yet tried on an unseen lyric. |

## What happened after you went to bed
1. **Song 77 passed, then song 76 passed.** Song 76 first stopped on a word the engine could not pronounce ("luthier", in its own title). A small fix; then it ran once and passed.
2. **The formula was tested against real songs before I built it.** Its two ideas (strong syllables on strong places; stressed syllables held longer) hold in about 19 of every 20 real 3/4 and 6/8 songs. So they are rules real writers follow, found in the songs and not copied from them.
3. **The hybrid works on everything we have seen.** Half the lines by formula, half from the stock: every one of the eight 6/8 lyrics and five 3/4 lyrics still passes. With the formula alone, 6/8 still passes too. A song can now be written with no line's rhythm drawn from an existing song.
4. **3/4 no longer needs the pop-clip judge.** The notes-only judge was checked on real 3/4 songs (three of its four rules hold there; "mostly small steps" failed on pop and is out for 3/4) and then tried on our 3/4 lyrics: every one still passes, and it picks the same melody as before in four of five.
5. **Two smaller counts.** The 3/4 stretched-syllable setting I doubted yesterday is right after all (3/4 songs stretch more even at the same word speed): I was wrong and it stays. And the looping chords: the chord writer's verses stand still more than real songs at every length, worst in long verses. For the next edition, as you said.

## Decisions I made without you (all can be undone; the log is coord/DECISIONS_overnight.md)
| # | Decision | Why |
|---|---|---|
| 1 | The limit on how fast words may be sung is shown for information, not enforced | I would not put in a number without reading its source |
| 2, 3 | The folk-tune beat marks decide nothing in tonight's runs, including songs 76 and 77 | Your word on emulation; the songwriting session ruled the same |
| 4 | Song 76 ran on the same settings song 77 passed on, without the formula | Your bar is two passes on one setting; mixing in the new generator would test two things at once |
| 5 | Asked the test-songs window for two fresh 6/8 lyrics for the hybrid's own unseen test | It is the only test that counts for the hybrid |
| 6 | Took 3/4 through the notes-only judge and the hybrid tonight | Your words on emulation apply to 3/4 as much as 6/8 |
| 7 | Stopped my scheduled check-ins | They were what was alerting you |

## What is still imitation, said plainly
- The stock of rhythms is still there beside the formula (that is the hybrid you asked for).
- One early step in the engine still scores drafts against existing songs before the judge sees them. I counted what it does: it never changed which melody was picked in the three lyrics I read. It can come out next.
- The notes-only judge is thin: range, where notes fall in the bar, the commonest note, small steps. It says nothing yet about repetition. The one rule I derived for repetition failed against real songs and I threw it out.

## The one thing I need from you
**Shall I build pop 3/4 and 6/8 folk into the engine now, as they passed?** The formula dial would stay off by default until it passes an unseen lyric of its own.

## Added at 03:55 ET
- **The hybrid passed its own unseen test before the night was out.** The test-songs window wrote two fresh 6/8 lyrics at your 20:12 word; the songwriting session ran each once at 21:32 with half the lines made by formula: song 78 (with a chorus) and song 79 (without) both passed.
- So 6/8 has four fresh passes: two on the song stock (76, 77) and two on the half-formula hybrid (78, 79).
- The one thing I need from you is unchanged, with one addition: whether the engine's 6/8 default should be the hybrid (the dial at a half), now that it has passed unseen.
