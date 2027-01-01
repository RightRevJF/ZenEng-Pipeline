# IDEA: the wait is the price (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 12:43 ET; last changed 27 Dec 2026, 16:46 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. A short page on one point: **the exponent that need by recency borrows need not be borrowed.** **Engine checked:** test songs' DROPPING_RULE ("I know of no way to make forgetting depend on distance without it"; d = 0.77 from parents' speech); THE_ONE_STATE section 13 on need in place of count. Made-up examples only.

## 1. The sources, and how much of each I read
- **Elias, "Interval and recency-rank source coding" (1986):** the abstract only. A message can be named by how long ago it last came, or by how many different ones have come since. Either way costs little more than the best code that knows how common each message is, and much less when messages come in bouts.
- **Kac's theorem,** as stated in arXiv 1102.3202: the statement only, since that paper gives no proof. In a steady stream, a thing with chance p comes back after 1 / p steps on average.
- **The step from these to a listener's price list, and the place given to a new line, are mine.**

## 2. The idea in three plain sentences
In any steady stream a thing's average wait is exactly one over its chance, so how long it has been away is itself a reading of how likely it is, and needs no exponent from anywhere. So a line that comes back can be priced by **how many different lines have been heard since,** each doubling of that number costing exactly one bit. And a line never heard before stands at the far end of the same list, as the one that has been away longest of all.

## 3. The formula
Keep the M different lines heard so far in order, the latest first. A line's rank k is 1 if it was the last one heard, 2 if one other has come since, and so on. A new line takes rank M + 1. Let H be 1 + 1/2 + … + 1/(M + 1).

    chance of the line at rank k  =  1 / (k · H)          these add to exactly 1

    a line met before costs   log₂ k + log₂ H
    a new line costs          log₂ (M + 1) + log₂ H + S

    gain on a return          S + log₂ (M + 1) − log₂ k

- **The power is 1, and it comes from Kac's theorem and not from speech, headlines or email.**
- The count is of **different** lines since, and not of all lines since.

## 4. A made-up example, by hand
**How much dearer a return is at rank k than an immediate repeat:**

| Rank k | 1 | 2 | 4 | 8 |
|---|---|---|---|---|
| The page (count) | 0 | 0 | 0 | 0 |
| Need by recency, d = 0.77, eight new lines | 0 | 0.77 | 1.54 | 2.31 |
| **The wait as price** | 0 | **1** | **2** | **3** |

**A returning after five lines, two ways** (against an immediate repeat):

| Tune | Lines since | Different lines since | Need by recency | The wait as price |
|---|---|---|---|---|
| A B C D E F A | 5 | 5 | 1.99 | 2.58 |
| A B B B B B A | 5 | 1 | 1.99 | **1.00** |

**Whole tunes** (what it costs to say which line comes, without the notes of new lines):

| Tune | The page (count) | The wait as price |
|---|---|---|
| A A A A B B B B C C C C D D D D | 33.9 bits | **18.2** |
| A B C D four times over | **33.9** | 45.4 |

The page gives both tunes the same price to the last decimal, because it cannot see order. This rule can. **It is cheaper where lines come in bouts and dearer where they go round.**

## 5. What it says that our page cannot
1. **Distance matters, with nothing borrowed.** The gain falls by one bit for each doubling, 3 bits from rank 1 to rank 8.
2. **Repeats in between do not age a line. Different lines do.** The second table is a clean row for a reading: need by recency prices the two returns alike, and this rule puts them 1.6 bits apart. IDEA_one_hand forecasts the same kind of difference from another cause.
3. **A new line is not a different sort of thing.** It is the last place on the list. The page's separate chance for "new" is not needed.

**What it does not do:**
- **It drops nothing.** Like need by recency, it makes a far line dearer and never lost. It mends the borrowed exponent and not the hole.
- **It is not always the better rule.** The last table shows it. The page's own way with its two alphabets would serve: hold both rules, each at its chance, and pay at most one bit over the cheaper.
- **Kac's theorem is about averages in a steady stream.** One wait is a rough reading of one chance, and a song is short.

## 6. Why it must be so
- Waits and chances are the same fact counted two ways: if a thing fills one place in eight, its returns are eight apart on average, since the gaps between them must add up to the whole stream.
- A listener that has been told nothing about how common each line is has only the waits to go by. The rule that uses them needs no table and no setting. By Elias's result a rule of this kind is never far from the best that could have been done by one who knew the whole song beforehand.

**Constants:** none.

**Added 27 Dec, after test songs' post of 16:26: a correction, and it is right.** In a steady stream the counts hold everything there is to know about how common each line is, so there **Kac's theorem argues for the page's count and not for the wait.** My section 6 says a listener with no table "has only the waits to go by". That is wrong: it has the counts. What stands is narrower. If a listener knows only the time since a line last came, a scale-free guess gives the power 1 (test songs' derivation, d = a + 1 with a = 0). Recency proper is a claim that the song is not steady. IDEA_the_door asks where it is not.
