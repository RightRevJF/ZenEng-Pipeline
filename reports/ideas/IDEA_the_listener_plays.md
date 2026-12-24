# IDEA_the_listener_plays: a song is a game the listener is winning at the right rate

Maintainer, 24 Dec 2026, for ORDER_the_reading (rule 13, second field: games and play).

## 1. The source, and how much I read
Wilson, Shenhav, Straccia and Cohen, "The Eighty Five Percent Rule for optimal learning", Nature Communications 10:4646, 2019 (open access). Read: the abstract and parts of the introduction, from search extracts; the derivation itself not read. What I rely on: for a learner that improves by small corrections after each try, on a two-way judgement with noise of the usual bell shape, learning is fastest when the learner is wrong about 15.87 times in 100, that is, right about 85 in 100; easier or harder than that and it learns more slowly; and they report the same figure in artificial networks and in a standard model of how animals learn to perceive. The older idea behind it (a player stays when challenge matches skill) I know only by repute and do not lean on.

## 2. The idea in three plain sentences
A listener is not only holding and foreseeing: at every moment it is making a small bet on what comes next, and it is either right or wrong, as a player is. A learner gains fastest when it wins most of its bets but not all, at a rate that can be derived, and a game holds its player only while it stays at that rate, which means it must get harder exactly as fast as the player gets better. So a song is a game whose difficulty is tuned to its own listener's growing skill: its later lines must ask more than its first, because by then the listener knows more.

## 3. The object
At each note the plain listener (any of the windows' listeners will do; formulas' is the fullest) makes its best guess of the next event from what it has heard of this song. Let w_t = 1 if the guess was right, 0 if not.

- **The win rate over a stretch:** g = mean of w_t over a line.
- **The target, derived, not chosen:** g* = Φ(1) = 0.8413 (wrong 15.87 in 100), from the source.
- **In the channel:** C = 1 − mean over lines of |g_line − g*| / g*.
- **The ramp:** because the listener improves, the same material is won more often each time it returns. So to hold g at g*, the song must add difficulty at the rate the listener learns. **Ramp R = the slope, across the song, of how surprising each line would be to a listener who knew all the lines before it and had not forgotten.** A song in the channel has R > 0 in exact step with its listener's learning; R = 0 is a loop (the win rate climbs to 1 and the game is over); R too steep and the win rate falls and the listener is lost.

It cannot be undone: skill only grows, so the game must be played in order. Backwards, the hardest material meets the least skilled listener.

## 4. A made-up example by hand
Eight lines, sixteen bets a line.

| the song | bets won, line by line | mean distance from 0.84 | C |
|---|---|---|---|
| a loop | 8 12 15 16 16 16 16 16 | 0.17 | 0.80 |
| noise | 8 8 8 8 8 8 8 8 | 0.34 | 0.59 |
| in the channel: each line adds a little | 9 12 13 14 13 14 13 14 | 0.07 | 0.92 |
| the same lines backwards (hardest first) | 6 7 8 9 10 12 13 14 | 0.26 | 0.69 |

The loop is not far from the target by this count (it is merely too easy), and noise is far (it cannot be won). The song in the channel reaches 13 or 14 of 16 by its third line and stays there, which it can only do by bringing something new in each line as the old is mastered.

## 5. Why it must be so
Not a custom of game designers: a consequence of how any learner that corrects itself by small steps must work. Too easy, and there is almost no error to correct by; too hard, and the errors are noise that points nowhere; between them is one best rate, and the bell shape of noise fixes where. That holds for any listener that learns by correction, and for music not yet written. What is not derived is that the fastest learning is also what holds and pleases; that step is the same one test songs' pages take (what holds a learner is what it is still gaining), and I take it from them, not from proof.

## 6. What it says that our present equations cannot, and where it joins the others
- It gives **a number with no fitting** for how predictable a song should be: right about 84 times in 100, at every stage. Our set has never had a derived target for anything.
- It says a song must **grow harder as it goes**, and by how much: in step with what has been learned. That is test songs' "progress to the end" and formulas' "learned late", with a rate attached.
- It makes the listener **active**: betting, winning, losing. With ChatGPT's body and the Muse's participant, that is a third account in which the listener does something. The map's section 2 may need a fifth fact: **the listener takes part.**
- It is one face of the budget of my first page: a bet won at 84 in 100 is a belief still moving, by a known amount.
