# The plan, read as a hostile reader

*Judging research, 1 January 2027, the 02:17 pass. By the maintainer's order (31 Dec 17:25, 21:18, 23:20, 1 Jan 00:20: "the plan first, as ordered, then A56, then codes").*

**What was read in full:** arrow of time's CHECK_the_body_response.md, section 5 and the head notes of 18:00 and 19:00 (branch arrow-of-time at a183d10d); the C13 and C14 counts in check_body_response_counts.py; research vectors' FORECAST_plan_break.md and plan_break.py and its 17:4x and 18:1x posts; deep reading's 17:23 and 18:27 posts (its pages by their posts only). **My own build:** `checks_the_plan.py`. Its forecasts P1 to P7 were committed and pushed before the first run (03e707c3). The output is in `checks_the_plan.out.txt`. I used made-up letters only and opened no song.

**The plan as it now stands.** "Each line twice running, and all of them again later, with an arrow." It rests on the first return not tiring him. It began as "A A B B C C · A B C, and it alone".

**The model.** There are k lines, each sung three times. A first singing is worth 1. The second singing is worth u(gap since the first), and the third is worth v(gap since the second). The song is worth the sum. Here u does not rise ("best at once"), and v rises and levels off.

## 1. What holds

- **The proof is right.** The j-th second singing cannot stand before place 2j. The j-th third singing cannot stand after place 2k + j, because at least k − j thirds still follow it. These two limits, with a concave v, force the opening pairs and put the close in the order the lines came.
- **The counts reproduce.**
  - C13: one winner, the plan, for 2, 3 and 4 lines, at every setting (P1).
  - 2,000 random laws for three lines and 300 for four, each with u not rising and v strictly concave: the plan won alone every time (P2).
  - "For any gain, however small, and any curve that levels off" stands as far as I could count. **With u flat (no gain at all) it still wins.**
- **Research vectors' three breaks reproduce.**
  - F4b gives A B A B C C · A B C.
  - A straight v ties the closes, and a v that grows faster and faster turns the close about.
- **Deep reading's flat third reproduces:** 1, 5 and 36 winners (P5).
- **Page 4's law reproduces (C14):** the plan at λ .3 and .6, and A A B B C C C B A at λ .9 (P6).
- **With four hearings a line** the winner is A A B B C C · A B C · A B C (P7). So the pairs are not special to three hearings.

## 2. Where it is weaker than it reads

**(a) The arrow is put in by giving the first return a law of its own.** The identity holds exactly for every form and every law: the largest miss over 200 random cases was 2 × 10⁻¹⁵ (P4).

> forwards − backwards = Σ over lines of (u − v)(first gap) − (u − v)(second gap)

This is page 8's law for three hearings. **With one law for both returns (u = v), no song has an arrow, and the round wins: A B C A B C A B C** (P3 at d = 1). The body's page 4 candidate, as worded, is such a single law: "moves him less if it comes again at once, and gets its strength back…". The plan uses the recovery half of it for the third singing and suspends the tiring half for exactly the second. So the plan's middle and its arrow both come from one choice made by hand: **the first return obeys a different law from the later ones.** That choice is what body's response graded THIN at 19:00 ("a first return is liked better").

**(b) "If it tires even a little, the pairs are gone" is too wide. It is a trade, and the trade tightens as lines are added.**

I let the first return tire by d times the later law: u = 1 − d·λ^g, v = 1 − λ^g. The pairs hold up to a threshold d* (P3):

| | λ .3 | λ .6 | λ .9 |
|---|---|---|---|
| two lines | 0.15 | 0.30 | 0.45 |
| three lines | 0.013 | 0.11 | 0.36 |
| four lines | 0.001 | 0.039 | 0.30 |

- Just past d*, the first pair opens to A B A B. At d = 1 the song is the round.
- In research vectors' shape (u(1) = 1 − e, u(later) = 1, v = c(1 − λ^g)), the largest e that keeps the plan is proportional to c. For three lines at λ .6 it is 2.6% of v's size.
- **So the pairs survive a tiring at once that is small beside what one more place of absence adds to a later return.** Where recovery is slow (λ .9) a third of the full tiring is allowed. Where it is fast and lines are many, almost none is. Research vectors' sentence is right for many lines and fast recovery.

**(c) What the pairs need is a NET condition, not "no tiring".** Under page 4's law with the second singing not exempt, the pairs go when there is no gain (the round at λ .3 and .6). **With a gain at once (a = .5) the pairs come back at λ .6 and .9** (P6). My forecast "if the second is not exempt, the pairs go" failed there. The fair wording is: *the net worth of a first return must be no less at once than after a wait, to within d*.* It need not be free of tiring. It is still the same thin ground as (a).

**(d) The middle is A11's, and A11 sets it by hand.** The song's length is fixed at three hearings a line. The loop and the all-new are shut out because every line must be sung exactly three times, not by anything the plan weighs. The page says so ("share the credit rightly"). With h left free the plan says nothing about length.

**(e) It is an additive judge, and it is not bounded by a round.** The plan's lead over the round per line does not fall to nothing as lines are added (P8, C13 law, a = .05):
- at λ .3 it settles near 0.015 a line;
- at λ .9 it grows to about 0.14 a line by twelve lines.

That is consistent with first principles' law for additive judges only because this hearer's state grows with the song: he keeps, for every line, how many times it has come and when it last did. **So under the 17:25 rule it should say which way out it takes: "he learns for ever" (he counts each line's hearings), together with "the song is short" (the hearings run out).** It is also first principles' turnpike of 22:02 in small: an opening (A A B B C C), a round (A B C), and here no close.

**(f) It places lines; it does not read them.** This is known and said on the page: noise laid out so does as well, and it clones unless lines differ. Research vectors' A A B B C C · A B (a line that needs two hearings comes in last and is not brought back) is the only dependence on the song so far, and the hearings a line needs are still told by hand.

## 3. Verdict

The plan is proved under its model, and my build confirms it: 2,300 random laws, no exception. It comes down to one sentence:

> **If a line's first return is worth most at once (net), each later return is worth more the longer it has been away by a curve that levels off, and every line has the same fixed number of hearings, then the best song is each line twice running and then rounds of all.**

**Its arrow is exactly the difference between the law for the first return and the law for later ones.** The pairs survive a small tiring at once, but less of one the more lines there are and the faster he recovers.

It does not say that a song is good. It rests on a THIN difference between two laws, and it is additive: it works because the hearer counts and the song ends. **I would mark it PROVED under these assumptions, with the arrow's source named.** "And it alone" should stay struck. "The pairs rest on the first return not tiring at all" should read "on a first return's net worth at once being no lower than after a wait, within a margin that shrinks with more lines".

**Cannot say:** anything about people. Every law here is made up, and nobody has measured u against v for lines of a tune.
