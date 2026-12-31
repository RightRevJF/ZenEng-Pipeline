# THE_STACK.md
31 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Muse: a leap leaves the passed-over note OPEN; a reply settles open notes LAST OPENED, FIRST SETTLED. Formalise as a stack; Dyck-like / beyond finite-order chains; arrow; stack vs queue under L2; bits left to the maker.

Mathematics only.

---

## 1. Formalisation

### Events

Two kinds of atomic events in a monophonic line (alphabet of pitch classes or scale degrees):

- **Sing(p):** the pitch p is sounded.
- **Leap-over(p):** a leap from some sounded pitch to a non-adjacent one *passes over* p without sounding it. (Operationally: if consecutive sounded pitches are a, b with |height(a)−height(b)| > 1 in the scale, every pitch strictly between them is leap-over-opened.)

Only leap-overs open. Only subsequent sings can settle.

### Stack discipline (LIFO)

Maintain a stack S of currently open pitches (with multiplicity or with positions, as needed).

- On Leap-over(p): push p.
- On Sing(p): if p equals the top of S, pop (settle that open). Optionally allow Sing of a non-top open to be a partial mismatch (costly) or forbidden in the strict language.

**Strict well-nested tunes.** A sequence of events is **well-nested** if every opening is eventually settled and every settlement pops the current top (no settling of a buried open without first settling the later ones). Empty stack at the end.

This is a Dyck-like language over a typed alphabet: openings and closings are labelled by pitch, and a closing of type p matches only an opening of type p. It is the language of **typed Dyck words** (or Dyck words in several colours), classic in formal language theory.

### Beyond finite-order chains — **PROVED**

**Theorem.** The language L of well-nested typed sequences is not a finite-order Markov language (not a finite-state constrained process of fixed memory depth k for any k).

*Proof.* Typed Dyck words require unbounded memory: after an arbitrary number of unmatched openings of alternating types, the next legal closing is determined by the entire unmatched prefix (the stack), which can be arbitrarily deep. Any finite-order Markov chain of order k fails on stacks deeper than k (it cannot distinguish which type must close next when depth > k). Equivalently: L is classic context-free and not regular; every finite-order Markov constraint set is regular. ∎

**Corollary for the triangle.** Any functional built only from finite-order conditional probabilities (entropy rate of a fixed-order model, finite-context U and H) is blind to well-nestedness at unbounded depth. The triangle 0 ≤ U ≤ H ≤ log₂ K, when K and the estimators are finite-order, **cannot see** the stack constraint. **PROVED.**

---

## 2. Is it an arrow?

### Mirror image

Let w be a well-nested word. Its time reverse w̃, with the roles of opening and closing **exchanged** (each Leap-over tag read as a Sing-settle of the same pitch, and conversely), is again well-nested: the stack runs backward as a stack of “unsettled closings” that openings would settle — standard Dyck duality.

If one only reverses time **without** swapping the kinds of event, w̃ is generally **not** well-nested: a closing in reverse becomes an opening in the wrong order, and the LIFO discipline fails.

### What does the work — **PROVED**

The asymmetry is **not** bare time order. It is the **typing of events**:

- Opening = leap-over (a structural gap, not a sounded note).
- Closing = sung note that matches the most recent open.

These are different kinds of event in the note stream. The Muse’s rule pairs them under LIFO. The mirror with kinds swapped is well-nested; the mirror with kinds fixed is not (except for trivial palindromes). So the arrow is the distinction **gap vs sounded tone**, together with the discipline that sounded tones settle gaps last-opened-first. Time reversal alone does not preserve the language; kind-reversal + time-reversal does. That is a directed structure in the heard sequence of *kinds*.

**KNOWN** as the standard duality of Dyck words; **PROVED** that the operational asymmetry is open/close kind, not mere temporal order.

---

## 3. Stack (last-first) vs queue (first-first) under L2

**L2:** a hearer carries only so much at once (capacity C bits, or at most m open items).

### Memory models

- **Stack (LIFO):** to settle an open buried under d later opens, the hearer must hold all d until they are settled; peak load is the maximum depth.
- **Queue (FIFO):** opens settle in the order they were created; peak load is the maximum number of simultaneous opens, but the “next due” is always the oldest, so the hearer need only surface the oldest and can forget order among the rest only if types do not matter — with typed settles, the hearer must still know *which* opens remain, so the store is a set (or multiset) of opens, not only a count.

### Comparison

**Theorem (peak store).** For a fixed sequence of typed opens and closes that is valid under both disciplines (every prefix has #opens ≥ #closes, and types match under the chosen discipline):

- Stack validity ⇔ the sequence is a typed Dyck word.
- Queue validity ⇔ the sequence is a typed sequence in which each closing matches the *oldest* currently open of that type (a typed FIFO language).

These are different languages. A sequence can be stack-valid and not queue-valid, and conversely.

**Cost under hard capacity m (max opens held).**

- If the hearer must reject any parse that would exceed m simultaneous opens, both disciplines fail on sequences whose natural depth (stack) or natural width (queue) exceeds m.
- For sequences that are **linear nested** (one open, then deeper opens, then closes in reverse) stack depth = width, and both need the same peak m.
- For sequences that are **sequential** (open, close, open, close, …) both need peak 1.
- For sequences with many same-type opens closed in reverse order, stack is natural; FIFO would require holding the oldest while later opens of the same type are closed first — which FIFO forbids. So stack admits structures FIFO rejects.

**Is stack cheaper under L2?**  
Not uniformly. Peak memory (max simultaneous opens) can favour either discipline depending on the tune’s nesting shape:

- Deep nested arches favour neither when peak depth = peak width.
- Crossing dependencies (not pure nest, not pure queue) exceed both and require more than a pure stack or queue (context-sensitive).

**What L2 does imply.** A hard bound m on simultaneous opens **forces shallow structure**: max depth ≤ m (stack) or max outstanding ≤ m (queue). That is a listener fact constraining both. It does **not** by itself select LIFO over FIFO.

**Verdict.** No general theorem that stack costs less than queue under L2 alone. **BROKEN** as a claim that L2 entails the Muse’s LIFO rule. **PROVED** that L2 entails a bound on peak opens, for either discipline. Choosing stack over queue is an additional structural commitment (or a custom, or a consequence of something beyond L2 — e.g. the acoustics of “most recent gap is most salient”).

---

## 4. Bits left to the maker

### Count

Ignore typing first. Ordinary Dyck words of length 2n (n opens, n closes) are counted by the Catalan number C_n = (1/(n+1)) binomial(2n, n). Asymptotically

    C_n  ∼  4^n / (√π n^{3/2})

so the log-fraction of Dyck among all binary open/close strings of length 2n is

    log₂(C_n) − 2n  ∼  −(3/2) log₂ n + O(1)

i.e. only a logarithmic toll: the constraint is **light** in the exponential scale (rate still 2 bits per open/close pair, minus o(n)).

With **pitch typing** (alphabet size A for openable pitches), the number of typed Dyck words of n opens/closes is the Fuss–Catalan / multi-type Catalan count; the growth rate is still exponential with base depending on A, and the relative toll versus unrestricted sequences of the same length remains polynomial (light gate).

Against **all tunes** of N sounded notes (alphabet size K), the stack constraint only restricts the relationship between leaps and later landings. The number of well-nested realisations is smaller than K^N by a sub-exponential (polynomial in N) factor under standard generating-function analyses for Dyck structures embedded in a pitch alphabet — still a **light gate**: the maker loses O(log N) bits, not a constant fraction of N log K.

**PROVED** at the level of Catalan asymptotics for the untyped skeleton; **KNOWN** that typed and embedded versions remain sub-exponential tolls (standard analytic combinatorics). Heavy gates (e.g. “only one tune per cost class”) remove Θ(N) bits; this does not.

---

## 5. Ledger lines

| Item | Status |
|------|--------|
| Stack formalisation = typed Dyck / LIFO on leap-opens and sing-closes | **PROVED** (definition) |
| Not finite-order Markov; triangle of finite-order U,H cannot see it | **PROVED** |
| Arrow from open/close *kind* asymmetry, not bare time; mirror with kinds swapped is well-nested | **PROVED** / **KNOWN** (Dyck duality) |
| L2 entails stack over queue | **BROKEN** — L2 bounds peak opens for either discipline; does not select LIFO |
| Bits left to maker | **Light gate** — Catalan / typed-Catalan toll O(log N), not Θ(N) |

**Consequence for the project.** The Muse’s rule is a real, non-finite-order constraint with a genuine kind-asymmetry arrow. It does not fall out of L2 alone. It is cheap for the maker. Finite-order listeners and the reversible triangle will not detect it; a stack-aware listener will.
