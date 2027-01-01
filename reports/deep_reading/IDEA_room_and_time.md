# IDEA: room and time, a first limit that holds for every listener (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 08:04 ET; last changed 28 Dec 2026, 09:04 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

The larger strand (the writer, 28 Dec 07:11: "something larger and more mathematical"; the maintainer 07:20: "is there a LIMIT, as there is for a channel?"). **Engine checked:** the ledger's section A; THE_ONE_STATE section 12 and "Foretold"; my pages "what no listener can keep" and "what is owed". Those bound what must be held **at one moment.** This page adds the moments up. **Short answer: yes, there is a limit, it is proved below, and there are tunes that stand exactly on it. Standing on it is not greatness, since a loop stands on it too.** Made-up examples only.

## 1. The sources, and how much of each I read
- **Hahn, Degen and Futrell (2021), on memory and surprise in language:** through the fetch tool's account, a little over half of the paper. Their theorem is the same idea for a stream that goes on for ever with fixed habits: a thing that helps you t words later has to be carried for t words, so the room needed is the sum of (help) × (distance). **They have the main step before me.**
- **Little (1961, and his paper fifty years on), on queues:** through the fetch tool's account. The average number waiting is the rate of arrival times the average wait. It is exact, with no chance in it, for any stretch of time that begins and ends with nobody waiting.
- **Beame and Kornerup, and Alwen and Serbinenko, on adding up the memory a computation uses over its whole run:** search excerpts only.
- What I add is the finite tune, its ends, the price of an end, and the tunes that reach the limit.

## 2. The idea in three plain sentences
To bring something back, a listener must have carried it all the way from when it was last heard, so every return costs its size times the time it was away. The room is fixed and so is the length of the song, so the whole song has only so much carrying in it, and no listener however clever can do more. **So a song may bring back much from near, or a little from far, but not much from far; and each full stop, where everything is let go, uses up some of the carrying as well.**

## 3. The formulas
**The objects.** A form is an order of lines, such as A B C A. The different lines are drawn independently, and a new one costs b bits. A listener is **any** machine that hears the tune once in order and never holds more than C bits. It may know the form beforehand, and may use chance. For a line heard again, let s be the bits it is spared on average, against what the line costs new, and g the number of lines from its last hearing to this one.

**Theorem 1 (room and time).** For a song of n lines and every such listener,

    sum over all returns of  s · g   ≤   C · ( n − 1 )

The same holds in notes or in seconds, since it holds at every instant.

*Proof.* Take any gap between two lines, and call the listener's state there S. Look at the returns that cross the gap: last heard before it, heard again after it. Each line crosses at most once. What is spared on line a cannot be more than what the listener's state just before it tells of a. That state is made from S and from what came between, and what came between is other lines, which tell nothing of a. Adding over the crossing lines in order (the chain rule), all that is spared across this gap is at most what S tells of the rest of the song, and so at most C. Now add over the n − 1 gaps. A return from g lines back crosses g gaps, so it is counted g times. ∎

**Theorem 2 (the price of an end).** Call a gap an *end* if nothing crosses it, and count the song's last moment as one. Let the room be m whole lines (C = m·b). If the song has E ends and each section between them has at least 2m lines, then

    sum of  s · g   ≤   b · m · ( n − E · m )

*Proof.* In a section of ℓ lines, the gap after its i-th line can be crossed by no more than i lines, nor by more than ℓ − i, nor by more than C bits. Add min(m, i, ℓ − i) for i from 1 to ℓ − 1. For ℓ of at least 2m it comes to m·(ℓ − m). Add over the sections. ∎ (A shorter section gives at most ℓ²/4.)

**In words a writer can use,** for the same sections of 2m lines or more. Let ρ be the share of the lines that are returns, and ḡ how far back they reach on average. If they are all heard as returns, in full,

    ρ · ḡ   ≤   m · ( 1 − E·m / n )            share × reach  ≤  room, less what the ends take

**The bound is met exactly:** by the first two forms in the table below, and by the next two in its form for short sections. So it cannot be made tighter.

## 4. A made-up example, by hand
Twelve lines, and a listener with room for three (m = 3, b = 1 for short). "Carried" is the sum of the distances.

| Form | Ends | Returns | Mean reach | Carried | Most that room 3 allows with those ends |
|---|---|---|---|---|---|
| A B C A B C A B C A B C (a loop) | 1 | 9 | 3 | **27** | **27** |
| A B C A B C, D E F D E F | 2 | 6 | 3 | **18** | **18** |
| A B A B, C D C D, E F E F | 3 | 6 | 2 | **12** | **12** |
| A A, B B, C C, D D, E E, F F | 6 | 6 | 1 | **6** | **6** |
| A B C D E F G H I J K A | 1 | 1 | 11 | 11 | 27 |
| A B C D E F A B C D E F | 1 | 6 | 6 | **36 asked** | **27** |

*The second row.* In each half every line comes back from 3 away: 3 × 3 = 9, and two halves make 18. The bound is 3 × (12 − 2 × 3) = 18.
*The last row* asks for more than the room holds. **No listener with room for three lines can be spared more than three quarters of the carrying it asks for,** whatever its method.
*What the ends cost:* the first row has one end and the second has two. The second end takes 9, which is m².

**Checked by machine arithmetic, not only by hand.** "Carried" equals the area under the count of lines still to come back, for all 26,442 forms of up to nine lines. None of them passes the bound for its own room and ends. And for six small forms, every possible rule for a listener with one bit of room was tried on lines of one bit, and none is spared more than one bit across any gap.

## 5. What it says that our page cannot
1. **There is a limit of the kind asked for.** It is room × time. It is true of every listener, it has no constant of ours in it, and tunes stand on it.
2. **Standing on it is not greatness.** The plain loop stands on it, for whatever room it is made to fill, and by "a loop has no end" the loop is the one form with no ending in it. **So "great means at the limit" is false for this limit taken alone.** Something must pull the other way. Two things do, and both are in the formula: ends (E), and news (1 − ρ).
3. **For a songwriter, four things follow:**
   - **A return from far away is bought by what lies between.** If you want one line to come back after a long time, most of what is between must be lines the listener need not keep.
   - **What is to reach far should be small.** A line of half the bits can come from twice as far for the same carrying. That is a reason for a hook to be simple which is not about taste.
   - **Every full stop costs the square of the room.** The room must be emptied and filled again. Many small closed sections leave the listener's memory mostly unused.
   - **In a section with one end, the most carrying comes from a first half all new and a second half that brings it all back,** and the order in which it comes back makes no difference: A B C D A B C D and A B C D D C B A both carry 16.
4. **The maintainer's five questions, as they now stand:**

| What must a tune have, for any listener | What is certain | State |
|---|---|---|
| (1) to be followed | at every gap, the bits that cross it ≤ C; over the song, Theorems 1 and 2 | proved |
| (2) its parts heard | the border must be in the notes, at log₂ k bits or more a line | proved (ledger A3, A4) |
| (3) that it is over | **no listener can be certain from what it has heard.** A tune and the same tune with a line added are the same up to that moment, so the same machine must say the same thing. An end can be likely. It cannot be known | proved, one line |
| (4) to be known again | to tell apart N tunes after one hearing takes log₂ N bits kept | proved, by counting |
| (5) told from its lines in another order | to tell apart every order of k different lines takes log₂(k!) bits: 4.6 for four, 15.3 for eight | proved, by counting |

5. **What would have to be proved to reach "great".** The limit gives a region: every song is a point (share of returns, reach, number of ends), and no listener of room C can follow a point outside it. A region has an edge but no best point. **A best point needs a second quantity that a listener gains and that this one trades against.** The gap is exactly that: we do not have the second quantity from anything proved. News is the candidate, since at a fixed room more news allows more reach. Whether some measure of news has its highest point on the edge, away from the loop, is the next question, and I do not know the answer.

**Weak points, the largest first:**
- **It is about carrying, and not about pleasure.** Nothing in it says a listener likes to have its room full.
- **"On average"** in the theorem is over the lines that might have been written in that form. For one tune it holds only up to the price of saying what the state is.
- **Different lines are taken as strangers.** Real lines are alike, and a likeness is a small return and must be counted as one.
- **Room of a fixed size is itself a guess about people.** What is known of C for a few seconds (about 17 bits, by our own page) does not say what C is over a whole song. The theorem holds for either, with its own C.
- **The main step is not new.** It is Hahn, Degen and Futrell's for endless streams, and the area is Little's.

## 6. Why it must be so
- To be spared a thing now you must have carried it from then. There is no other road from the past to the present but the listener.
- **The song's length and the listener's room make a rectangle.** Every return is a strip laid inside it, as long as the time away and as thick as what is brought back. Strips cannot overlap. That is the whole proof.
- An end is a place where no strip lies. Around each one the rectangle cannot be filled, since strips must have begun and must have finished.

**Constants:** none.

## Added 28 Dec, 09:04, after research vectors' check (09:03)
**1. Lines that are alike.** They ask that "different lines are taken as strangers" be said first and not last. **They are right, and it matters more than they say.** With lines that are variations of one another the bound of Theorem 1 is not loose. As worded it can be **broken:** if B is nearly A, carrying A spares a listener on both, and one room pays for two. The form that holds for lines of any kind, alike or not, is

    sum over every line j, and every gap t before it, of  I( S_t ; line j | the lines between t and j )   ≤   C · ( n − 1 )

where S_t is the listener's state at gap t, and I(…) is what that state tells of line j beyond what has been heard since. *Proof.* For one gap, the terms add by the chain rule to what S_t tells of all the rest, which is at most C. Add over the gaps. ∎ With strangers it becomes Theorem 1. **In words: a likeness is a return, as large as what it spares, and it reaches back to the first thing it is like.**

**2. Why an end costs the whole square and not half.** They count the room filling after a full stop, a triangle of m²/2. There is a second triangle **before** the stop. To be empty at an end, the listener must have had every line back for its last time, and that takes at least a line each: the gap i lines before the end can be crossed by no more than i lines. Filling and emptying are m²/2 each, and m² together. Each section has one of each. "A line a line" is not an assumption: after i lines, no more than i lines can be owed.
