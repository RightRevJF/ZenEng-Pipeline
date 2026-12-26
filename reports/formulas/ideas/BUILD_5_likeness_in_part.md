# BUILD 5: likeness in part (formulas window, 25 Dec 2026)

Rule 17, deepening Job B. SHARED_one_tune_two_accounts found that "a figure that differs from another by one note is a stranger to my listener." This page mends the price of that, by the system's own rule and no new idea. Paper only, made-up tunes only. The change is behind a switch in `plain_listener_check.py` that is off by default, so every earlier figure stands; the counts are the last part of `shared_reading_check.py`.

**Corrected 25 Dec, within minutes of posting** (my coord post says "an hour"; the commit clock says three minutes). The first version let a bar count as "like" another when up to half its notes were changed. That made fgfg a form of abcd (turned over, backwards, two notes of four changed), which is no likeness. The rule is now: **more notes the same than changed.** I saw the far-fetched case before it affected any figure I cared about, and I record the change here and not silently. Every number below is by the corrected rule; the first version's total for test songs' song was 85.2, and is now 92.4. Section 4 is new: near-alike figures share a place.

## 1. The rule: the least-cost rule again

BUILD_3 had the listener carve the tune where carving costs least. The same rule, applied to a bar it has not heard before:

    a new bar is paid for the cheapest way it can be said:
        raw                       every note named                                   notes × log₂(pitches)
        or as a known bar, changed    which known bar  +  which k places  +  the k new notes
                                      (its vote, or its share)   log₂ C(notes, k)    k × log₂(pitches − 1)

- **Likeness becomes a price and stops being yes or no.** The four changes of BUILD_the_ledger are the likenesses that cost nothing. A bar one note away costs a little. A bar unlike anything costs its full length.
- **Being ready for a changed note is itself paid for.** Before each bar the listener allows a chance (changes so far + 1) / (bars so far + 2) that the bar will be a changed one. If none ever comes, that readiness costs log₂(bars + 1) bits over the tune: 4.09 bits for sixteen bars. This is the only thing it adds to a tune with no near-likenesses.
- **A limit:** a bar is like another only if more of its notes are the same than are changed. So in a bar of four, one note may differ; in a bar of two, none.
- **New constants: none.** "More the same than changed" is the only choice made, and it is not taken from a song.

## 2. Two bars by hand

Test songs' made-up song on their scale (a new note costs log₂ 26 = 4.70 bits), read at bars of four: abcd abce fgfg fgfh abcd abci fgfg fgfd.

- **Bar 1, abcd.** Nothing is held. Raw: 4 × 4.70 = 18.80. Ready for a change at 1 in 2, and none came: 1 bit. **19.80 bits.**
- **Bar 2, abce.** Four bars are known (abcd and its three changes) and nobody votes, so each known bar and "something new" has 1/5.
  - Raw: log₂ 5 + log₂(3/2) + 18.80 = **21.70.**
  - As abcd with one note changed: log₂ 5 (which bar) + log₂ 3 (a change came, at 1 in 3) + log₂ 4 (which place) + log₂ 25 (the new note) = 2.32 + 1.58 + 2.00 + 4.64 = **10.55.**
  - The listener pays 10.55. Without likeness in part it paid 21.12.

- **Bar 3, fgfg.** Eight bars are known, nobody votes, and nothing known is one note away. Raw: log₂ 9 + 1 (ready at 2 in 4, none came) + 18.80 = **22.97.**

The whole song, bar by bar: 19.80, 10.55, 22.97, 11.67, 5.09, 8.45, 5.09, 8.81. **Total 92.4 bits, where it was 140.8.**

## 3. The shared tunes again (test songs' scale; the bar found, not told)

| Tune | Before: bar found; Paid | With likeness in part: bar found; Paid | Test songs' learner, Paid |
|---|---|---|---|
| their song | 2 notes; 105.8 | **4 notes; 92.4** | 100.1 |
| their "difference first" | 1 note; 94.8 | **4 notes; 92.4** | 101.3 |
| their loop | 2 notes; 23.8 | 2 notes; 27.9 | 41.5 |
| my first song | 2 notes; 38.0 | 2 notes; 43.1 | |
| my third song | 2 notes; 41.9 | 2 notes; 46.9 | |

- **The listener now finds their song's own bar.** Before, it had to carve the tune into pairs, or single notes, to make sense of it. Now the lines of four are the cheapest carving, and the two songs that differ only in where the odd note falls cost it the same.
- **It reads their song for a little less than their own learner does** (92.4 against 100.1) on their scale.
- **Tunes with nothing near-alike pay only for being ready:** 3 to 5 bits.

## 4. Near-alike figures share a place (built 25 Dec, behind a second switch)

With likeness priced, the room became what bound: their song has six kinds of line, alike in threes, and room for four.

**The rule.** A figure first said as "that one, changed" joins that one's family. **The room counts families, and a family holds up to four forms.** This is the room of BUILD_the_ledger carried one level down (four kinds of thing at each size, and four forms of a kind), and adds no constant.

Their song, at its bar of four:

| | Room for 4, each figure a place | Room for 6, each figure a place | **Room for 4, families share a place** |
|---|---|---|---|
| Paid | 92.4 | 92.7 | 92.7 |
| Understood | 6.4 | 33.9 | **33.9** |
| Rote | 12.3 | 42.2 | 42.2 |

- **Two families hold the song:** abcd with abce and abci; fgfg with fgfh and fgfd. With families, room for four does exactly what room for six did without them.
- **My own tunes are untouched** by either switch beyond the 3 to 5 bits of readiness: they have no near-alike figures.
- **Most of what the song teaches this listener is still rote** (42.2 of 76.2): its eight lines are six different things heard once or twice each, and little in it foretells rightly before it ends.

## 4a. What is left

1. **A vote does not yet reach a near miss.** When the listener expects abcd and abce comes, it pays for abcd's vote and then for the change, which is right. But a held unit that contains abce cannot yet vote for abci.
2. **The cheapest single way is taken, not the sum of all ways.** The sum would be a little cheaper and is the exact price; the single way is what can be worked by hand.
3. **"Understood in the second half" falls below zero on their song** (−9.4 with each figure a place; 0.2 with families). Having met four changed bars in eight, the listener comes to a second hearing expecting change at better than even odds, and pays for every bar that is exact. That is the readiness doing what it should; it also shows that this reading of "understood late" needs care when the listener's expectations themselves have moved.

## 5. What it would have the engine do when it writes

- **Price a varied return for what it is.** Today a line that returns with one note changed is either "the same" or "different" to a rule. Here it has a price between the two, and the price falls with every such change the song has already made: a song teaches its listener to expect variation.
- **Spend variation inside families.** A varied form of a figure already held costs the listener no new place; a new figure does. A tune with more families than places teaches less than nothing, however good each is.
