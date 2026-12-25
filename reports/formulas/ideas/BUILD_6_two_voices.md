# BUILD_6: a second voice in the ledger

Formulas window, 25 Dec 2026, under coord/ORDER_the_reading.md, by the writer's word of 25 Dec (10:24 ET) as the maintainer relayed it: "Put a second voice in the ledger: what a note under the tune costs, what it foretells of the tune and the tune of it, and what the listener holds when two things sound at once. Made-up two-voice tunes; the same one rule (least cost); no table of chords from any song."

All of it is on paper and made-up tunes. No song was opened. There is no table of chords in it, from any song or from anywhere. The check beside this page is `two_voices.py`; every figure below is printed by it.

## 1. The seed, and how much of it I used

- **IDEA_the_turning** (my page of 23 Dec; its sources are named there). It says a song with two voices can go round one way: one voice moves first and the other answers. It gave a sign for who leads, but in units of its own, outside the ledger.
- **Nothing new was read for this build.** It is made from the plain listener (BUILD_the_ledger), the least-cost rule (BUILD_3), and likeness in part (BUILD_5).

## 2. The build in three plain sentences

A second voice is cheap when the listener can say it by a tie to the tune (the same bar under a change, at the same moment or a bar later), and dear when it must be learned as a tune of its own. Which voice leads is read in bits: what each voice's last bar tells of the other's next, one way less the other. A listener with one small room can hold a tune and a tied voice, or a tune and a loop, but not two tunes of their own.

## 3. The object

Two voices on the same bars: the tune a(1), a(2), … and the under-voice b(1), b(2), …. The listener is told which is the tune and hears it first in each bar.

**Three kinds of held thing vote for the next bar.** All votes go into one count, and the chance of a bar is its votes over all votes plus one, as before.

- **Its own past.** Each voice's held units vote for its next bar, exactly as for one voice.
- **Together.** The listener holds each pair (tune bar, under bar) that sounded at once. When the tune's bar now is a change of a held pair's tune bar, the pair votes the same change of its under bar.
- **Answering.** The listener holds each pair (one voice's bar, the other voice's next bar). When the leading voice's last bar is a change of a held pair's first bar, the pair votes the same change of its second. Both directions are kept: the tune leading, and the under-voice leading.

The changes are the same four (as it was, turned over, backwards, both). Figures are one memory: a figure met in either voice is known in both.

**The one rule chooses the hearing.** There are eight ways to listen (each of together, tune leads, under-voice leads, on or off). The listener hears the two voices in whichever costs least. Not being told which costs at most 3 bits (log₂ 8), by the same reckoning as the bar in BUILD_3.

**The readings.**

| Reading | What it is |
|---|---|
| Paid, each voice | the bits each voice costs, bar by bar, in the cheapest hearing |
| What the under-voice adds | Paid for both, less the tune's Paid alone |
| Bound | the two voices' Paid alone, added, less their Paid together |
| Tells now | what one voice's bar saves on the other's bar sounding with it |
| Tells ahead | what one voice's last bar saves on the other's next bar |
| **Lead** | tells ahead (tune of under-voice) less tells ahead (under-voice of tune). Above zero the tune leads |
| Held, both | the least of: each voice kept whole; or the tune whole and the under-voice kept only as its tie |

A tie that costs more than it saves is not listened for. So no voice tells less than nothing.

## 4. A made-up example, worked by hand

G = 1 2 4 3. T is G turned over (4 3 1 2), B backwards (3 4 2 1), R both (2 1 3 4).

**The tune is the third song of BUILD_4:** G T G T B R G T B R G R G T B T. Alone it costs 35.08 bits.
**The under-voice is the tune turned over,** note against note: T G T G R B …

Heard together, the first six bars:

| Bar | Tune | Votes for it | Cost | Under-voice | Votes for it | Cost |
|---|---|---|---|---|---|---|
| 1 | G (new) | none | 8.00 | T | none: one of four known forms, or new: 1/5 | 2.32 |
| 2 | T | none: 1/5 | 2.32 | G | together: G once. 1/2 | 1.00 |
| 3 | G | none: 1/5 | 2.32 | T | together: T twice. 2/3 | 0.58 |
| 4 | T | own: T once. 1/2 | 1.00 | G | own: G once; together: G three times. 4/5 | 0.32 |
| 5 | B | none: 1/5 | 2.32 | R | together: R four times. 4/5 | 0.32 |
| 6 | R | own: R three times. 3/4 | 0.42 | B | own: B three times; together: B five times. 8/9 | 0.17 |

- **Bar 5 is the point of it.** The tune does something it has not done (B, at 2.32 bits). The under-voice's answer to it, R, has never sounded either. It costs 0.32 bits, because every pair so far has been "the tune, and the tune turned over", and that tie holds for a bar never heard.
- **Over all sixteen bars** the under-voice costs 7.56 bits heard together. Alone it would cost 35.08.
- **Held at the end.** The tune alone: 54.3 bits. Each voice kept whole: 100.7. The tune whole and the under-voice kept as one tie: 54.3 + 4 = 58.3. (The 4 bits are one pointer pair: which figure, under which change.)

## 5. What a note under the tune costs

The third song (35.08 bits alone, 64 notes, so 0.55 bits a note), with seven under-voices:

| Under-voice | Cheapest hearing | It adds | A note | Bound | Held, both |
|---|---|---|---|---|---|
| the same bar in both voices | together, and the under-voice leads | 2.57 | 0.04 | 32.51 | 58.3 |
| the tune turned over | together, and the under-voice leads | 2.57 | 0.04 | 32.51 | 58.3 |
| the tune one bar late | each leads the other | 7.77 | 0.12 | 27.81 | 58.3 |
| the tune one bar late, turned over | each leads the other | 7.77 | 0.12 | 27.81 | 58.3 |
| one bar repeated (a ground) | apart | 16.71 | 0.26 | 5.68 | 70.3 |
| a tune of its own, perfectly nested | apart | 16.71 | 0.26 | 5.68 | 70.3 |
| the four forms in random order | apart | 37.18 | 0.58 | 5.68 | 102.3 |

- **A tied note costs about a fifth of a tune's note, or less.** A note of a voice with nothing to do with the tune costs as much as a note of the tune (0.58 against 0.55).
- **The 5.68 bits that bind even unrelated voices** are the shared figure: the under-voice's first bar is already known from the tune (2.32 bits and not 8.00).
- **A ground is not tied.** This listener pays for it as a loop of its own (16.71 bits) and it tells nothing of the tune. It is cheap because it is a loop, not because of the tune above it.
- **The same bar and the tune turned over cost exactly the same.** The listener hears that two bars are kin. It hears nothing of how two pitches sound against each other. Section 9 says what that leaves to build.

**A note that breaks the tie** (likeness in part, BUILD_5, switched on for the under-voice; the under-voice's bar 6, 3 4 2 1, has its last note changed to 2):

| | Bar 6 | The ten bars after | The whole under-voice |
|---|---|---|---|
| tie kept | 0.39 | 4.12 | 11.65 |
| one note changed | 6.56 | 7.15 | 20.84 |

- **By hand, bar 6 with the note changed:** the tie's vote, 8/9: 0.17 bits. Which note of four: 2 bits. Which of the three other pitches: 1.58 bits. Being ready for a changed bar, the first time, after five bars: log₂ 7 = 2.81 bits. In all 6.56.
- **One note that breaks the tie costs 9.19 bits in all:** 6.17 at its own bar and 3.02 after, because the listener stays readier for another. That is more than a whole new figure in the tune (8 bits).
- (With readiness switched on, the tied voice costs 11.65 and not 7.56: being ready for a changed note is paid at every bar, as in BUILD_5.)

**The other two made-up songs** give the same order:

| | First song (31.28) | Second song (35.49) | Third song (35.08) |
|---|---|---|---|
| turned over: adds; held | 6.98; 58.3 | 7.28; 58.3 | 2.57; 58.3 |
| one bar late: adds; held | 11.42; 58.3 | 11.68; 58.3 | 7.77; 58.3 |
| a ground: adds; held | 16.71; 70.3 | 16.71; 70.3 | 16.71; 70.3 |

In the third song alone the second voice also makes the tune itself cheaper (by 4.99 bits): the under-voice's last bar is a reminder of the tune's own last bar, and in that song a bar is often foretold by the bar before it.

## 6. What each foretells of the other, and who leads

| Under-voice (third song) | Tells now: tune of under; under of tune | Tells ahead: tune of under; under of tune | Lead |
|---|---|---|---|
| the tune turned over | 21.84; 21.84 | 4.99; 4.99 | 0.00: neither leads |
| the tune one bar late | 1.98; 2.23 | 19.21; 2.92 | **+16.29: the tune leads** |
| a ground, a tune of its own, or random | 0; 0 | 0; 0 | 0.00 |

- **Voices that move together bind, and neither leads.** Each tells 21.84 bits of the other, the same both ways.
- **A voice that answers is led.** The tune tells 19.21 bits of the under-voice's next bar; the under-voice tells 2.92 of the tune's.
- **Played backwards, both voices at once, the lead changes sign:** +16.29 forwards, −16.42 backwards. (Not exactly equal and opposite, because the first and last bars are not alike.) The voices that move together stay at 0.00 both ways.
- **The lead in the other songs:** +21.96 in the first, +24.97 in the second, for the tune one bar late.

**This is the turning of IDEA_the_turning, now inside the ledger.** That page's sign said who leads; here the same sign is a number of bits, taken from the same votes as every other total.

## 7. What the listener holds when two things sound at once

- **One listener, one room.** The room has four places for kinds at each size (16, 8, 4 and 2 bars).
- **The third song takes 1, 2, 3 and 2 places.** Turned over and kept whole, the under-voice would take 1, 2, 3 and 2 more: 6 at the four-bar size. They do not fit.
- **Kept as a tie it takes one place,** and 4 bits. Held for both voices: 58.3 bits against 100.7.
- **A ground takes one place at each size** (1, 1, 1, 1). With the tune that is 2, 3, 4 and 3: it fits, just. Held: 70.3.
- **A random under-voice has four kinds of tie with the tune.** As ties it costs 102.3; whole it would cost 117.0 and would not fit.

So the small room that makes a tune learnable also says what can go under it: **a voice tied to the tune, or a loop, and not a second tune of its own.**

## 8. Why it must be so

- **A listener that predicts uses every voice to predict every other.** Whatever one voice tells of another is a saving the listener will take, because it is cheaper. That is the one rule, and it needs nothing new.
- **A tie is a thing held once that pays at every bar.** So its worth grows with the length of the song, and its cost does not.
- **Telling ahead runs one way in time; telling now does not.** So a sign for who leads can only come from voices out of step. This is true of any two streams, of music not yet written.
- **The room is the listener's and not the voice's.** Two voices do not bring two memories.

## 9. What this would have the engine do, and what is not yet in it

**When the engine writes a second voice:**

- **Choose the tie first** (together or answering; under which change). It costs one place and 4 bits, and it makes every later note cheap.
- **Spend the budget on the notes that break it.** In the one case worked, such a note costs about 9 bits. They are to the second voice what a meant crossing is to the tune (ONE_PAGE, line 9).
- **Choose who leads.** It is a number with a sign, and one voice alone has none.
- **Count the second voice in the same budget.** Tune and tied voice cost 37.66 bits together in the cheapest hearing, against 35.08 for the tune: the second voice comes almost free. A second tune would double the bill and would not fit the room.

**Not yet in it** (25 Dec, later: IDEA_two_as_one takes up the first two):

- **Two pitches sounding at once.** The listener hears kinship of bars, not the sound of an interval. The same bar doubled and the bar turned over cost the same.
- **A held note under moving notes.** Both voices here have four equal notes to the bar.
- **Understood and rote for two voices,** and where a two-voice song rests.
- **Which voice is the tune** is told. Least cost could choose it (the voice that, heard first, makes the pair cheapest).

## 10. What it says that our present equations cannot say

Our present equations read one line of melody. They have no second voice, so they cannot say that a note under the tune can be nearly free or dearer than a note of the tune, depending only on its tie. In their words, the going away of a tune and its homecoming are counted in one voice; a second voice that answers gives a going away that is led and a homecoming that is followed, and the lead is its measure. Effort, as they count it, would be charged twice for two voices; here a tied voice adds between a fourteenth and a quarter to the bill (2.57 on 35.08; 6.98 on 31.28). They have no reading that changes sign when the song is played backwards. Q and fade have no part here.
