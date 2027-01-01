# A56, read as a hostile reader

*Judging research, 1 January 2027, the 02:17 pass, after the plan. By the maintainer's order of 31 Dec 21:18: "A56 ... marked checked once; it has not had a hostile reading".*

**What I read in full:**
- first principles' CANDIDATE_18_who_sings_it.md, as mended at 20:58 and at 00:57, and its who_sings_it.py (branch first-principles);
- arrow of time's CHECK_who_sings_and_what_is_leaned_on.md and check_who_sings_counts.py.

**My own build:** `checks_A56.py`, with forecasts Q1 to Q4 committed and pushed before the first run (aef9993e). Its output is `checks_A56.out.txt`. The lines are made up and no song was opened.

**A56:** S′(e) = θ · σ / M, where σ is every voice at every singing. *A line may be as dear as it is seldom sung.* In the page's own model a line is an order of six notes, its effort is its count of "dear pairs" (0 to 15), and it is drawn with chance ∝ exp(−θσe/M).

## 1. What holds
- **Every figure reproduces (Q1).**
  - Twenty people, price 1: all once, 2.3; one once, 7.1; one three times, 6.4; all three times, 0.3.
  - The top is 7.5, half of 15.
- **The derivation holds, with no wrong step.** The company gets M · S(e), pays θe at every voice at every singing, and stops where the two slopes meet.
- **Arrow of time's two mends are right:**
  - **M − 1 for M.** My forecast that this moves nothing by more than 0.1 failed narrowly: all once, 2.32 against 2.17. The rest move by less than 0.1.
  - The roof (point 4). Section 2 is about the roof.

## 2. Where it breaks

**(a) At its free end, "dear" is noise.** As θσ/M falls, the line is drawn ever more evenly from all 720 orders (Q2).
- **Before twenty hearers the solo line already tells 9.48 bits of the 9.49 that an even draw of all 720 tells.**
- So "as free as if effort cost nothing" means "any order at all": the model's dear line has no shape.
- Nothing in A56 but the roof stops that.

**(b) Put the page's own roof into the sum, and the sign turns.** Point 4 says a hearer takes in at most c at a hearing. So a line heard r times can tell him at most r·c, and the company gets M · min(S(e), r·c). The best line is then the cheapest draw that tells exactly r·c, and that is not set by who sings. At M = 20, θ = 1 (Q3):

| roof c (bits a hearing) | solo, sung once | solo, sung three times |
|---|---|---|
| 1.44 | 0.25 dear pairs | **1.20** |
| 2.89 | 0.65 | **4.69** |
| 5.77 | 1.96 | **6.45** |
| no roof (≥ 9.5) | **7.15** | 6.45 |

- **Wherever the roof binds at all** (c below 9.5 bits, the whole of what a six-note line can tell), **the line sung three times is the dearer one.**
- With the roof at 1.44 bits, the joined refrain sung three times (0.26) is as dear as the solo verse sung once (0.25), and very slightly dearer.
- **So with the roof in, who sings drops out, and "as dear as it is seldom sung" becomes "as dear as it is often heard".** That is A11's old "bolder lines sung more often", which died on real songs.

**(c) A11 says the roof binds.** A line that needs three hearings tells more than one hearing can carry: that is what needing three hearings means. **So under A11, A56's sign is the other way round.**
- A56's table holds only for a hearer who takes in nearly all of a solo line at one hearing. For six notes that is about 9.5 bits.
- Arrow of time's ("spend freely has a roof") and the page's point 4 name the roof, but the formula was not re-derived with it.

**(d) Smaller points.**
- The benefit adds news across hearers at par. With M − 1, it also adds news and belonging at par. That is a choice, and arrow of time said so.
- Who sings is not in the notes, so the formula runs in a ring. The page says so itself.
- A narrow refrain is no evidence, because bodies alone give it (the 00:57 mend).
- RULE_who_sings stakes a gap between a solo refrain and its verse (6.4 against 7.1, for twenty). **By (b), the sign of that gap hangs on c, and nobody holds c for a line.** Test songs should name that in the rule before any count.

## 3. Verdict
A56 is right as derived, and every figure reproduces. **But it is right only for a hearer with no roof.** Put in the roof that its own point 4 and A11 give, and:
- who sings no longer sets how dear a line is;
- the line heard more often is the dearer one.

So A56 should read: **"PROVED for a hearer who takes in a line whole at one hearing; with a roof c a hearing, a line is as dear as r·c and who sings drops out."**

It still says nothing about whether a song is good, and "dear" at the free end is noise.

**Cannot say:** what c is for a line of a tune. Nobody has measured it, and the whole sign hangs on it.
