# BUILD 5: likeness in part (formulas window, 25 Dec 2026)

Rule 17, deepening Job B. SHARED_one_tune_two_accounts found that "a figure that differs from another by one note is a stranger to my listener." This page mends the price of that, by the system's own rule and no new idea. Paper only, made-up tunes only. The change is behind a switch in `plain_listener_check.py` that is off by default, so every earlier figure stands; the counts are the last part of `shared_reading_check.py`.

## 1. The rule: the least-cost rule again

BUILD_3 had the listener carve the tune where carving costs least. The same rule, applied to a bar it has not heard before:

    a new bar is paid for the cheapest way it can be said:
        raw                       every note named                                   notes × log₂(pitches)
        or as a known bar, changed    which known bar  +  which k places  +  the k new notes
                                      (its vote, or its share)   log₂ C(notes, k)    k × log₂(pitches − 1)

- **Likeness becomes a price and stops being yes or no.** The four changes of BUILD_the_ledger are the likenesses that cost nothing. A bar one note away costs a little. A bar unlike anything costs its full length.
- **Being ready for a changed note is itself paid for.** Before each bar the listener allows a chance (changes so far + 1) / (bars so far + 2) that the bar will be a changed one. If none ever comes, that readiness costs log₂(bars + 1) bits over the tune: 4.09 bits for sixteen bars. This is the only thing it adds to a tune with no near-likenesses.
- **A limit:** no more than half the notes may be changed. Past that the bar is not like the other in any useful sense.
- **New constants: none.** The half is the only choice made, and it is not taken from a song.

## 2. Two bars by hand

Test songs' made-up song on their scale (a new note costs log₂ 26 = 4.70 bits), read at bars of four: abcd abce fgfg fgfh abcd abci fgfg fgfd.

- **Bar 1, abcd.** Nothing is held. Raw: 4 × 4.70 = 18.80. Ready for a change at 1 in 2, and none came: 1 bit. **19.80 bits.**
- **Bar 2, abce.** Four bars are known (abcd and its three changes) and nobody votes, so each known bar and "something new" has 1/5.
  - Raw: log₂ 5 + log₂(3/2) + 18.80 = **21.70.**
  - As abcd with one note changed: log₂ 5 (which bar) + log₂ 3 (a change came, at 1 in 3) + log₂ 4 (which place) + log₂ 25 (the new note) = 2.32 + 1.58 + 2.00 + 4.64 = **10.55.**
  - The listener pays 10.55. Without likeness in part it paid 21.12.

The whole song, bar by bar: 19.80, 10.55, 16.04, 11.08, 5.67, 8.04, 5.50, 8.49. **Total 85.2 bits, where it was 140.8.**

## 3. The shared tunes again (test songs' scale; the bar found, not told)

| Tune | Before: bar found; Paid | With likeness in part: bar found; Paid | Understood; rote (room for 4) | Understood; rote (room for 6) | Test songs' learner, Paid |
|---|---|---|---|---|---|
| their song | 2 notes; 105.8 | **4 notes; 85.2** | 7.1; 4.9 | 26.5; 40.8 | 100.1 |
| their "difference first" | 1 note; 94.8 | **4 notes; 85.2** | 7.1; 4.9 | 26.5; 40.8 | 101.3 |
| their loop | 2 notes; 23.8 | 2 notes; 27.9 | 20.0; 1.7 | 20.0; 1.7 | 41.5 |
| my first song | 2 notes; 38.0 | 2 notes; 43.1 | 24.1; 3.6 | the same | |
| my third song | 2 notes; 41.9 | 2 notes; 46.9 | 27.0; 1.8 | the same | |

Plainly:
- **The listener now finds their song's own bar.** Before, it had to carve the tune into pairs, or single notes, to make sense of it. Now the lines of four are the cheapest carving, and the two songs that differ only in where the odd note falls cost it the same.
- **It reads their song for less than their own learner does** (85.2 against 100.1) on their scale.
- **Tunes with nothing near-alike pay only for being ready:** 3 to 5 bits.
- **The room is now what binds.** Their song has six kinds of line, alike in pairs and threes. With room for four the listener understands 7.1 bits of it; with room for six, 26.5. Each near-alike figure still takes a whole place.

## 4. What is left

1. **Near-alike figures should share a place.** A figure held as "that one, with its last note changed" is a small thing, and the room should count it as less than a whole kind. That is what test songs' chunk does, and it is the next step here.
2. **A vote does not yet reach a near miss.** When the listener expects abcd and abce comes, it pays for abcd's vote and then for the change, which is right. But a held unit that contains abce cannot yet vote for abci.
3. **The cheapest single way is taken, not the sum of all ways.** The sum would be a little cheaper and is the exact price; the single way is what can be worked by hand.

## 5. What it would have the engine do when it writes

- **Price a varied return for what it is.** Today a line that returns with one note changed is either "the same" or "different" to a rule. Here it has a price between the two, and the price falls with every such change the song has already made: a song teaches its listener to expect variation.
- **Spend variation where the room allows.** Each near-alike figure takes a place until item 1 above is built; a tune with more kinds than places teaches less than nothing, however alike the kinds are.
