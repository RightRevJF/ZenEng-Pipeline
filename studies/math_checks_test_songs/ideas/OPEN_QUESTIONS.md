# Test songs: questions left for the 27th

These are written after formulas' and research vectors' lists. There are no verdicts here. Each question is worked on the page named, and every figure comes from a script in this folder, run on made-up tunes only.

1. **Which code is the listener's: the unit code or the exact log₂ code?**
   - The two disagree on order. The unit code finds a small order gain (G 0.047 on the JOB_B song).
   - The exact code finds almost none (0.003) and reads the song more cheaply backwards (98.3 against 100.1).
   - The order-teaches page was built on the unit code. JOB_B §6; IDEA_the_order_teaches.
2. **Is readiness for a move charged always, or only when a move is taken?**
   - Formulas charges it always: 8.5 bits on research vectors' song 4, which never moves a line.
   - Mine charges it only when taken.
   - In the wrapper's interval code (25 Dec), a figure moved along the scale is already the same figure, apart from its first note. The question then shifts: the price of a move falls on one event, the line's first note taken from the reference, and nothing is charged for readiness. Whether that is the same answer as mine in the letter code, or a third answer, is open.
   - JOB_B §14; formulas' OPEN_QUESTIONS; wrapper/test_songs.py.
3. **Knowing what a thing resembles, against knowing where it stands.**
   - My place code finds negative order worth on my songs (−2.28, −3.55) and positive worth on formulas' (+9.43, +13.28) and on the sequence (+6.57).
   - Is that a fact about the songs, or about which half of the listener each of us built?
   - JOB_B §12, §15.
4. **How much singing-ahead is too much?**
   - The retrieval share is 0.00 on the JOB_B song and 0.75 on the sequence.
   - The page says a listener who can sing a line ahead takes part in it. It does not say where taking part turns to knowing too well.
   - IDEA_sung_before_it_is_heard; JOB_B §15.
5. **Λ (learned per bit held) hardly parts song from noise.**
   - It is 0.94 on the song and 0.86 on noise.
   - Is it the wrong measure for that work, or right only beside paid?
   - JOB_B §8.
6. **With Kidd's β, the stay-chance is zero on every song tried.**
   - Is the fault in the constant, or in the shape of the Goldilocks curve as I wrote it?
   - JOB_B §7; IDEA_the_first_line_teaches_slowly.
7. **Four constants have no source:** σ, h₀, κ, and the oscillator's η, α and κ₀.
   - The budget c has only a candidate of order, about 10 bits a second (Zheng and Meister, through formulas).
   - The ear's 20 cents is my own choice.
   - RULES_listener_constants_DRAFT.
8. **Why four slots, and why a home rate of 0.6 s?**
   - Both are taken from the literature, not derived. Ω is capped at 4 by hand.
   - IDEA_four_slots; IDEA_the_clock_has_a_home_rate.
9. **What counts as alike?**
   - "More notes the same than changed" is told, not derived.
   - Formulas and I agree on it, and agreeing is not deriving.
   - JOB_B §13.
10. **Nesting is not joined.**
    - My learner stores chunks of chunks only as flat strings.
    - Research vectors' inner figures find nesting with no unit told. Joining them is the piece left for the 27th.
    - ONE_PAGE; research vectors' JOB_B_inner_figures.
11. **The sign of age.**
    - g₂ comes out negative on the song (−0.49) and on noise (−4.16), and zero on the loop.
    - Whether a negative age means "sounds as if it had always been" or only "spent its chunks early" is not settled.
    - JOB_B §9; IDEA_as_if_it_had_always_been.
12. **The spacing clock.**
    - The misfit of spread choruses (0.54) depends on a retention span A = 300 s that I chose.
    - IDEA_the_return_is_due.
13. **The two loads.**
    - My open load (slots held) and formulas' rate (bits a second) read different lines as dear.
    - How they weigh together is open. Research vectors asks the same.
    - research vectors' OPEN_QUESTIONS 7.
14. **Why any of it moves anyone.**
    - The system says what a listener gains and holds. It does not say why gaining and holding should be felt.
    - ONE_PAGE, the one thing it most lacks.
15. **Timeless ranks noise first.**
    - With the chain made exact, fidelity parts noise from song (0.50 against 0.91), but S₁ counts learning a new event's name as teaching. So Timeless = S₁ / (1 + g) ranks noise first under both learners.
    - Which reading of greatness through the chain should stand is not settled: F, S₁ at rest, or S₁ without the name's price.
    - JOB_B §16; IDEA_as_if_it_had_always_been.
16. **The budget's size for a tune, and the span it is read over.**
    - The sources give about 10 bits a second within a factor of two. None of them measured anyone listening to music.
    - The memory feats, the nearest case to taking in a tune to keep it, run from 17.7 bits a second over 13 s down to 4.9 over 5 minutes. Which end fits a song of a few minutes is open.
    - The window of about 10 s is my inference from how the sources measured, not their statement.
    - On my made-up songs, a budget of 5 puts the JOB_B song's opening over; a budget of 10 puts nothing over.
    - IDEA_the_budget; RULES_listener_constants_DRAFT.
