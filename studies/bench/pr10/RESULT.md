# PR10 through the bench: result (judging research, 13 Dec 2026, 18:17 pass)

**Rule:** `PREDICTION.md`, commit a555ad17. **Code:** `../pr10.py` and `../pr10_more.py`, commit 8b55fd7b. Both were pushed before any side, copy or mark was joined. One run, of record (`result.json`, `more.json`). Pin 803a4bb6; the harness is `../bench2.py`, unchanged. Declared: `bench2.py --dry` and `pr10_more.py --dry` were run once before the code was committed, after the rule file was. They print coverage only (which lines each probe changed; readable or not), and nothing was changed after them.

## Predicted and came out

| check | predicted | came out | verdict by the rule |
|---|---|---|---|
| **B2, OVER_RATE** (P10_double; K 1, alpha .05, 7 of 7 needed, power 0.21) | passes 7 of 7, held moderately; one or two ties would leave it unsettled | **2 of 7 tell (54, 55), 5 ties, 0 wrong; share 0.29** | **out** (share under 0.60; half or fewer of the songs tell) |
| B2 control (P10_slow_ctrl, 10% slower, tolerance 0) | 0 of 7 moved | **0 of 7** | holds |
| B1, all three channels | not readable (only pair 16 has a tempo) | 0 of 11; pair 16 a tie at 0 on OVER_RATE | **not readable** (said before the run) |
| B4, OVER_RATE | fails, held weakly | **fails:** 0 on every song but 55 (0.036); 0 of 12 relations | fails |
| B4, MEAN_RATE and MAX_RATE (reported) | - | fail; the nines run faster (MEAN_RATE 14 to 20 bits a second) than V3 and the original (9 to 10) | fails |
| B3 | not read | not read | - |

**My prediction was wrong.** I expected most probed lines to sit near or above 19.5 bits a second, so that doubling would carry them over 39. In fact they sit at 8 to 19. Only the two shortest and quickest crossed: the four-word lines of 54 ("and he saw her": 28 bits a second, doubled 56) and 55 ("I'm your yard man": 20.6, doubled 41.2). The other five doubled to between 16 and 38, still under the ceiling.

## How far under the ceiling our songs sit (`more.json`)
- **Line rates:** medians 9.8 to 19.7 bits a second by song; the highest line in any song 43.0 (55). **Of about 320 lines in the seven songs, 2 are over 39, both in 55.** Song 76 and both Gardeners have no line over 19.5.
- **Bits a word:** medians 6.0 to 7.4. That is low for "fresh, rare words", and the reason is V1's song-so-far model, used as the rule says: an order-1 PPM gives a word it has not seen a share of about 1 / (words learned + 1), mixed half and half with English. Early in a song a fresh word costs only a few bits (song 76's first line: "born" 13.0 bits, then "into" 3.0, "silent" 4.0). This is the page's choice ("as in V1's word stream"), not a fault of the code. It pulls every rate down, so it makes ties more likely. Changing it would be a new rule, not a mend.

## Songwriting's case, by name: song 45 (P1 pair 19), at the songbook's ♩ = 72 (reported, not credited)
The set-aside "you're only in the next room" runs faster than the kept, held line **at all three chorus places**, as predicted:

| place | set aside | kept |
|---|---|---|
| Chorus 1 | 41.5 bits in 1.67 s: **24.9 bits a second** | 41.5 bits in 5.42 s: 7.7 |
| Chorus 2 | 15.7 bits in 1.67 s: 9.4 | 2.9 |
| Last Chorus | 32.8 bits in 2.08 s: 15.7 | 6.1 |
| Verse 2 line 0 (rhythm unchanged) | 13.1 | 13.1 |

Neither side crosses 39 anywhere, as predicted, so **OVER_RATE ties at 0 on the song and at every place**. WORD_RATE itself orders the writer's fix the right way; the ceiling at 39 is far above where the rushed line sits.

## What it means
- **OVER_RATE at R = 39 is out on B2.** The ceiling sits well above where our lines run, even at double speed, so it rarely binds. It is not a check on the songs we write.
- **The control held:** slowing a line 10% moved nothing, as it should.
- **The rate itself (WORD_RATE, MEAN_RATE) moves the way the page says:** it doubles on the doubled line and falls on song 45's held line. That is close to arithmetic, since the probes change only durations. What failed is the ceiling, not the direction.
- **Read against song 45, a crammed line is about 25 bits a second at this model**, not 39. A floor near 20 would see it, and would also flag 10 to 30 lines in each of 52, 54, 55 and 70 (about a third of their lines). Choosing that number now would be fitting to what was just seen. It would need its own derivation and rule file, and the ORDER of 13 Dec says no rescue.

## What it cannot say
Seven songs, one break a song, one strength. The bits come from a word frequency list and an order-1 model of the song so far: no grammar, no meaning, no rhyme, no diction. The song model gives fresh words few bits early in a song. R comes from speech in syllable bits and is used here on word bits. Ten of P1's eleven pairs cannot be read for want of a tempo. Nothing here says whether songs under the ceiling are liked.
