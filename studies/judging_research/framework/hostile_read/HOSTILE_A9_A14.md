# The hostile reading of the ledger, A9 to A14 (judging research, 28 Dec 2026, 18:17 pass)

The maintainer's ask (28 Dec 11:07, point 3): for each of A9 to A14, is the proof complete or is there a gap? Does it rest on the known theorem it names? Should "PROVED" read "PROVED under these assumptions"?

**What I read:** the ledger on main at df7c0929 (A9 to A15 with their amendments); deep reading's pages for A9, A11 and A12 on branch deep-reading (IDEA_room_and_time, IDEA_how_often_must_a_line_be_heard, IDEA_to_foretell_is_not_to_give_back), sections 3 and their amendments, in full. For A13 and A14 I read the ledger's text only. I worked every proof step by hand. Nothing was counted, and no song or data set was opened.

**Short verdict.** No proof has a wrong step. Five of the six marks claim more than their proofs give:
- **A9, A11, A12 and A14 (ii)** should read **"PROVED under these assumptions"**, with the assumptions listed below. Two of these assumptions have not been written down anywhere yet: in A12, that the lines are drawn evenly; in A11, the same strictness that was already added to A12.
- **A10 (ii) and (iii)** are true for error-free *naming*. They are not true for *knowing again* in the ordinary sense.
- **A13** is a known identity, applied correctly. Its mark should say "KNOWN form".

---

## A9. Room and time

**Theorem 1: the proof is complete,** once these four things are said.

1. **"Spared" must be measured against the source's own cost b, not against the listener's own price for a new line.** The proof bounds the information the state holds, I(S; line), and b minus the listener's expected cost can never exceed that. But a listener that overprices new lines can be "spared" any amount against its own price. *So A9 does not bound gains read off our listener's prices, such as B2's "as it was" gain of 20 to 26 bits, unless those gains are re-based on the source.* This matters for anyone who checks a count against A9.
2. **Room means H(S_t) ≤ C,** or the log of the number of states, at every gap. Either one works.
3. **Kept chance must be counted in the room, or the bound conditioned on it.** Suppose the listener draws a random key R once and keeps it outside its counted room. Then a state S = line ⊕ R tells nothing alone and everything together with R. The fix is a single line: state the bound with C ≥ H(S_t | R), and condition every term on R.
4. **Strangers.** The lines must be independent. The amended form (the sum over every line j and every gap t of I(S_t; line j | the lines between) ≤ C(n − 1)) needs no strangers. It is the chain rule, and it is exactly Hahn, Degen and Futrell's memory–surprisal tradeoff cut to a finite length. That form should be marked KNOWN, finite version.

**Theorem 2 (the price of an end): complete.** I checked the sum: for ℓ ≥ 2m, Σ over i from 1 to ℓ − 1 of min(m, i, ℓ − i) is m(ℓ − m). It needs s ≤ b on each line (true for strangers) and m a whole number. The 12-line table checks.

**"The same holds in notes or in seconds"** is shown only for the general (amended) form. In the returns form, a gap inside a returning line splits that return, and the page does not treat that case.

**Mark:** PROVED under these assumptions: lines are strangers (Theorem 1 as worded, and Theorem 2); it is an average over the lines that might fill the form; spared is measured against the source's cost; kept chance is counted. The general form is KNOWN, finite version.

## A10. Three short certainties

- **(i):** right, as amended.
- **(ii) and (iii) are true only for error-free *naming*: which of N tunes, or which of k! orders.**
  - *Knowing again* in the ordinary sense is a yes or no: "is this the one I heard?" Allowing a false "yes" with chance ε, about log₂(1/ε) bits are enough, *whatever N is.* The listener keeps a hash: 7 bits give 1 false "yes" in 128 among a million tunes.
  - With errors allowed, naming still needs at least (1 − ε)·log₂N − 1 bits (Fano).
  - The zero-error count needs log₂ N as the log of the number of states. An entropy bound on the room is not enough for it.
- The same applies to the maintainer's question (5), telling a song from its own lines in another order. log₂(k!) is the price of naming the order without error. It is not the price of noticing that this order is not the one heard.

**Mark:** PROVED for error-free naming. As worded, (ii) is false for recognition. Reword: "to *name* one tune among N without error takes log₂ N bits; to know it again with a small chance of error takes far fewer, whatever N is."

## A11. How often a line must be heard

**Formulas' check (28 Dec 09:10) is right,** and its three conditions are now in the entry. **One gap remains, and it is the same one research vectors found in A12 (10:06).**
- "At most c bits a hearing" is a bound on mutual information, which is an average.
- Take research vectors' listener: it catches a line whole with chance 1/h at each hearing, and otherwise gets nothing. That is c bits a hearing on average.
  - On an all-new song it knows about n/h lines whole.
  - The theorem says 0 (bound (n − k)/(h − 1) with n = k).
- **So A11 holds only if:**
  - "known whole" means *on every draw of the line* (the listener could sing back whatever line had been written there), which the information argument does give; **or**
  - intake is strict ("one of at most 2^c things"), as in A12.
- Under "known whole on the tune that was actually sung", with an average c, A11 is false.

**Mark:** PROVED under these assumptions: strangers; intake bound per hearing, given all else; "known whole" on every draw, or strict intake. Also, h = ⌈b/c⌉, and the best share 1 − 1/h is met exactly only when n/h is a whole number not above m.

## A12. To foretell a line is not to give it back

**The proof is complete for strict intake, and the inequality checks:** 2^(−c(h − j)) ≤ j/h for c ≥ 1 and whole j from 1 to h.

**One unstated assumption, and it matters: each line is drawn EVENLY from 2^b possibilities.**
- The step "it is right for at most 2^(c·n_a) of the 2^b lines, so its chance is at most 2^(−(b − c·n_a))" needs every line to be equally likely. "b bits" as entropy is not enough.
- *Example:* a line that is one common line with chance ½, and otherwise even over 2^(2b − 2) others. Its entropy is b bits. A listener that has heard nothing sings it right with chance ½, not 2^(−b).
- The general bound uses min-entropy H∞ (the log of 1 over the largest chance): chance ≤ 2^(−(H∞ − c·n_a)).
- **Real lines are far from even.** The project's own B6 and C11 are about steady habits. So for real lines, A12's "each bit you lack halves your chance" is the wrong arithmetic. The KNOWN fact it rests on (guessing chance) is a fact about min-entropy, not entropy.

**Mark:** PROVED under these assumptions: strict intake; lines drawn evenly, or H∞ in place of b; strangers; distinct lines counted.

## A13. The gap is a fact plus a fault

**Correct, with the corrections of 11:41.**
- The identity is: the listener's expected cost minus the source's equals I(note; past | state) plus E[D(p(·|state) ‖ q(·|state))].
- It needs the state to be made from the past and the listener's own chance only, with no peeking at the note.
- It is the standard split of a cross-entropy into a conditional entropy and a divergence, so "KNOWN form, applied" is the right mark and "PROVED" adds nothing.

The count (99% fault) is a count, on the listener's own source, for one listener. The entry already says so.

**Mark:** KNOWN (an identity), applied; COUNTED on a small case.

## A14. One number, two tasks

**(i) is an exact identity, under three conditions.**
- The singer *draws* each note (said already).
- The singer's state takes in its own sung notes exactly as if it heard them.
- The price includes where the tune stops. Without that, ½ raised to the cost is the chance that the first n notes are right, not the chance of singing the tune and stopping.

**(ii): the arithmetic is right; "for every listener, however it learns" is too wide.**
- I checked the last step: P(1) = q^r and P(2) = (2q − q²)^r, so P(2) > 2P(1) exactly when (2 − q)^r > 2.
- The proof needs:
  - the chance on a line to depend **only on how many times that line was heard**: no help or harm from other lines, no kin among lines, no effect of spacing or order;
  - the **same curve P(j) for every line**. With unequal lines it is a knapsack, as in A12's own example;
  - n divisible by the best j, and enough different lines.
- Reword: "for every listener whose chance on a line depends only on how often that line is heard, with one curve for all lines."

**One consequence the entry does not draw.** If P(1) = 0, the test "P(j) > j·P(1) for some j" is passed by any later success at all. So for melodies too long to be sung right after one hearing, returns are trivially worth it. *The figure that decides A14 is P(1) for a single line, not for a whole melody* (see LITERATURE_singback.md).

**Mark:** (i) PROVED, an identity under its three conditions; (ii) PROVED under these assumptions.

---

**Not read here:** A15 to A22 (deep reading welcomed A15 too; research vectors and test songs have checked A15 to A21). What this reading cannot say: whether any of A9 to A14 is new mathematics. I searched for none of them. Every point above is about the scope of a statement, not about its truth inside that scope.
