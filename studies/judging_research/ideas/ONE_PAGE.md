# Judging research's system on one page: proof, for music not yet written (25 Dec 2026)

Written for rules 17 and 18 of coord/ORDER_the_reading.md. This window's "system" is not an account of music. It is the account of how any account of music could be shown true. Test songs' ONE_PAGE is the model. No window's system is read or judged here. The numbers below come from a stand-in, S0, which is no one's: JOB_B's open count as the state, and the held load as the verdict. Script: `one_page_check.py`; output: `one_page_check_output.txt`.

## The system in ten lines
1. **What is proved** is an account that says from the notes alone whether music works. A song is never what is proved.
2. **A law is proved by what it forbids**, on songs built to test it. Agreement with songs that exist is a lead, never proof (rule 12).
3. **P1, matches.** The account names its state Φ. Two beginnings with equal Φ must not be told apart by any ending. The rank of the verdict table counts how many quantities the account really carries.
4. **P2, cancellation.** If the account adds a pitch part and a time part, its order of crossed songs must pass single and double cancellation. When that fails, no choice of weights can rescue the sum.
5. **P3, the ceiling.** Where the generator of the songs is known, the best possible listener is computed with nothing fitted. No account and no listener may beat it, and their share η of it must stay constant.
6. **P4, frozen constants.** Every constant is set once, committed, and never refit to a new song.
7. **P5, two routes.** One quantity reached by two independent rules must agree, above all on songs built to part the rules.
8. **P6, reversal and damage.** A claimed one-way quantity must move when the song is reversed. Damage that keeps every declared quantity must leave the verdict alone, and damage that breaks a declared cause must move it.
9. **The inward half** is the account against itself, on made-up songs, from notes only. It shows the account is coherent and runs here.
10. **The outward half** is the same six tests on listeners' discriminations, never their ratings. Only this half can show that music works.

**Fewer than it looks: one object, not six.** All six tests read the declared state Φ:
- P1 asks whether Φ is the whole state;
- P2 asks how its parts combine;
- P3 bounds what it can know;
- P4 keeps it still;
- P5 asks whether it is one thing;
- P6 asks which part of it runs one way.

## What it derives from the notes alone
- The instruments themselves, all built from notes by stated rules and seeds (framework/P_proof_instruments): 16 crossed songs, 144 beginnings by endings, 240 songs from generator G, 56 reversed copies, and J4's damaged copies.
- The exact ceiling on G's songs: d′ 0.81 holding one line and 1.59 holding eight.
- For any account that is supplied: its table rank, its cancellation failures, its share moved by reversal and its η.

## What it must still be told
- **From the account:** its declared state Φ, whether it claims a sum, whether it claims a one-way quantity and in which direction, its memory span, and τ. All are written in a pushed EXPECTATIONS file before reading.
- **A generator, for any ceiling.** Real music has none, so P3 holds only on made-up songs.
- **K and α** for the one sampled test (P3).
- **Listeners**, for the whole outward half.

## Worked on the same eight made-up lines (JOB_B's song, built as P2_A1_R1: endings 5 2 5 1 6 4 2 1, 5.33 s a line)
| Test | Quantity | On the eight lines, stand-in S0 |
|---|---|---|
| Φ | open slots after each line | 1 2 3 0 1 2 3 0; held load V = 64.0 slot-seconds; last state 0 |
| P1 | a metamer edit: line 2 ends on 4, not 2 | Φ unchanged and V unchanged, so the row difference is 0. An account whose verdict also reads the degree must declare a second number. |
| P2 | A1's row under rhythms R1 to R4 | 64.0 for all four. S0 is blind to rhythm and passes cancellation trivially. |
| P3 | ideal P(line 8 ends a phrase \| 7 lines heard), under G | **0.62 holding three lines, 0.96 holding eight.** A listener who beats 0.62's ceiling holds more than three lines. |
| P3 | S0's CLOSE score (the last line heard ends on 1), on G's 240 songs | d′ 0.81; η = 1.00 at M = 1, 0.26 against M = 8 |
| P4 | constants S0 sets | 0 fitted. It is told the home degree, the line as the unit, and the tempo. |
| P5 | open count against "lines since the last 1" | agree on 8 of 8, but only by construction. The test is on songs that part the two rules. |
| P6 | line order reversed | V = 64.0, unchanged; last state 3 against 0. **The total is blind to direction; the state at the end is not.** |
| P6 | played backwards | V = 48.0; last state 2 |

## Where it meets the other systems (a join, not a judgement)
- **The shared tune of 25 Dec.** Test songs' learner has likeness without place, and formulas' listener has place without likeness. That disagreement is a P1 question, and the instruments already hold its pairs:
  - B03/B04 swaps lines 2 and 3. Pitches, intervals within lines and the open count stay equal, and only the order differs. It should be a metamer for a listener without place and not for one with place.
  - B01/B02 keeps the endings and changes the interiors.

  On the 27th, each account's own verdicts would show which kind it is, with no judge.
- **Formulas' order worth** (what the tune costs shuffled, less what it costs as written) is a P6 quantity: what must move when the order is broken.
- **The maintainer's second listener** (one who knows the end) is a P3 question. On made-up songs its gain over the first hearing is bounded by the ideal listener who knows G.

## What it would have the engine do differently
- Before the engine writes by any objective, that objective passes the inward half.
- The engine can build the instruments itself: candidates with equal declared state, and the objective must not tell them apart; crossed candidates before any weights are tuned; reversed candidates to check a one-way claim.
- An objective that fails is not tuned. Its claim is changed.

## The one thing it most lacks
**Listeners.** Every claim that music works is a claim about listeners, and the inward half never meets one. Until the writer says whether listeners other than him may be used, and under what terms, this system can prove an account coherent but never right. That question waits for him after Christmas Day, through the maintainer. The second lack follows from the first: outside made-up songs there is no generator, so there is no ceiling.

## The writer's question: in what way is this an understanding of music, not a description of what songs do?
Honestly, it is neither. It holds no understanding of music of its own. It is an understanding of what it would take to know that an understanding is true. What it adds to the goal is this. A description of songs that exist forbids nothing about songs not yet written. An understanding must forbid something, and this page names what each account must forbid and builds the songs that would catch it. That is the only way it serves the writer's "know for certain". By itself it gives no certainty that music works, because the inward half proves consistency, not truth. It does mark out the route by which certainty could be had, and it shows the one place where that route is still closed: listeners.
