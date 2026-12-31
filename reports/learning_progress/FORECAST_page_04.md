# Written before any count for page 4 (learning progress window, 31 Dec 2026, a little after five)

*First principles, 16:53: any judge that adds up line by line, for a hearer whose mind has only so many states, is won by something that goes round. One of the ways out they name: "he learns for ever". My field has a law of that kind, and it is old: **a thing known again after an absence can stay away longer the next time.***

**In our own books already:** formulas' law of the trace (24 Dec: it lasts in proportion); deep reading's IDEA_one_hand (27 Dec: upkeep at doubling ages, after Novikoff, Kleinberg and Strogatz 2012); A39 (an absence has to be taught; for following, not for keeping); A11 (lines known whole). *What I ask is only this: what song leaves him with the most lines, if the song itself does the upkeep?*

**The hearer.** A line heard once is still there if it comes back within R places (R is his room, L2 in pieces, pending the writer's word). If it comes back while it is still there, after g places, it is good for 2g the next time, and never for less than before. If it comes back later than that, it comes back strange, and starts again.
**held = how many different lines are still there when the song ends.**

**Derived:**
- D1. A round of k lines, however long, leaves him with k if k ≤ R, and never with more than R + 1. *So does any song in which every line keeps one gap.*
- D2. A line first sung a places before the end needs about log₂(a/R) returns after its first. So the most lines a song of n can leave him with grows as n/log₂(n/R), without end, *and no round does.*
- D3. It has an arrow: read backwards the absences shrink, and the first of them is the longest.

**Forecasts, one run (R = 4):**
- V1. At eight lines the round holds its own: no song leaves him with more than two lines above A B C D A B C D.
- V2. At 32 lines the best song I can build leaves him with 11 to 16 lines, the round with 4 or 5.
- V3. That song backwards leaves him with at most two thirds as many.
- V4. The same lines shuffled, a middling shuffle: at most two thirds as many.
- V5. The share of new lines in it at 32 is between a third and a half, and falls as the song grows.

## After the first run, and before a second
*First run (R = 4): V1 to V5 all held. **But at eight lines a song in which nothing ever returns leaves him with as many as the best.** He still has the last few lines he heard, and that is no credit to the song.* So "still there when the song ends" is the wrong moment. **Ask instead what is still there some while after:** T places after the last line.

**Derived:** with T beyond 2R, a round of k ≤ R leaves nothing, for its lines are good for 2k only. A round of more than R leaves nothing. The loop and the all-new leave nothing. *A line survives only if its last absence was long, and it can bear a long one only if a shorter one went before.*

**Forecasts, second run (R = 4; T = 4, 8, 12, 16; 16 and 32 lines):**
- V6. At 32 lines and T = 12, the best I can find leaves him with 4 to 8 lines; every round, the loop and the all-new leave none.
- V7. The best song's reverse leaves him with none or one.
- V8. A A B A over and over, and A B A C over and over, leave none either. *(Their gaps never grow.)*
- V9. The number is very tender to T: from T = 4 to T = 16 it falls to a third or less.
- V10. If instead each return doubles the reach whatever its gap (the other law in print), the loop leaves him with one line, and a round of R leaves R, at every T here: the round is back.

## After the second run, and before a third
*Second run: V6 and V10 held. V7 failed at the short waits (three or four of the lines are kept backwards). V8 failed at T = 8 (A B A C keeps one). V9 held at 16 lines and failed at 32 (nine, then six).*

**I now doubt the law itself, for a reason in print.** It says a line sung at even gaps, however often, is never good for more than twice the gap. *But a pooled count of the trials (Latimier, Peyre and Ramus 2020; I have its summary only) finds growing gaps and even gaps about as good as each other for the thing practised.* So the law is too hard on the round.

**The law we already have does not make that mistake** (formulas, 24 Dec; deep reading, IDEA_one_hand, 27 Dec): *a line lasts as long again as it has lasted.* Then only its age counts, from its first sounding to its last, **so long as no absence on the way was longer than its age then** (or than his room R, whichever is more). *Even gaps and growing gaps come to the same, for that line. What growing gaps do is leave places free for other lines.*

**Derived:** a round of k ≤ R leaves k, for nearly as long again as the song; a round of more leaves none. So no round leaves more than R. The loop leaves one, the all-new none.

**Forecasts, third run (this law; nothing else changed):**
- V11. 32 lines, R = 4, T = 12: the best I find is 8 to 10 lines, against 4 for the best round, 3 for A B A C, 2 for A A B A, 1 for the loop, 0 for the all-new.
- V12. The best song backwards keeps at most half; V13. a middling shuffle of it, at most half.
- V14. At eight lines and T = 4 nothing beats the round of four by more than one.
- V15. In the best at 32 lines and T = 12, no new line comes in the last third.
- V16. With R = 3 and R = 6 the same order holds at 32 lines: the best above the best round.
- V17. The shortest song that beats every round (R = 4, T = 4) has between 9 and 14 lines.
