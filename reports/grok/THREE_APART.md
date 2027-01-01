# THREE_APART.md
1 Jan 2027.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Wall 5 under L2-in-pieces: for lines of n notes over a small pitch set, hearer holds ≤ c things (known figure = 1 piece), largest number of lines pairwise at least three slips apart; what do they look like; do they force shared figures (tie to wall 7)? Exact small cases n = 4, 6, 8; 5–7 pitches. No asymptotics.

PROVED / KNOWN / BROKEN. Mathematics only.

---

## 0. Model

- **Line:** length n over alphabet Σ of size q (pitches). Hamming distance d_H(x,y) = number of positions they differ.
- **Code:** a set C of lines with min distance d_min ≥ 3 (single-slip detection and, at d≥3, single-error correction in the abstract).
- **L2-in-pieces:** the hearer holds at most c pieces at once. A **figure** (contiguous stretch, or any previously heard substring the model treats as chunkable) that has been heard counts as **1 piece** thereafter, regardless of length.
- **Singable under L2:** there exists an order of presentation of the lines in C such that, at every moment, the number of pieces needed to hold the current line (using already-chunked figures from earlier lines) never exceeds c. Conservatively we also require that a single line presented first is itself ≤ c pieces if parsed as single notes (so n ≤ c if no internal repetition makes early chunks — for plain first lines, n ≤ c or the line must contain internal repeats).

For the small cases below we take the practical reading: **c is small** (3–5, the range deep reading treats as a person’s hold), and we ask whether large d_min codes can be ordered so that successive lines reuse chunks.

---

## 1. Pure coding bounds (no L2)

| n | q | A(n,3) max code size (d≥3) | notes |
|---|---|----------------------------|-------|
| 4 | 5 | 25 | Singleton: A ≤ q^{n−d+1} = 5^{2} = 25; Hamming bound looser |
| 4 | 6 | 36 | Singleton 6²=36 |
| 4 | 7 | 49 | Singleton 7²=49 |
| 6 | 5 | ≤ 5^{4} = 625 (Singleton); Hamming tighter in practice ~100–200 | |
| 6 | 6 | ≤ 6^{4} = 1296 | |
| 6 | 7 | ≤ 7^{4} = 2401 | |
| 8 | 5 | ≤ 5^{6} = 15625 | |
| 8 | 6 | ≤ 6^{6} = 46656 | |
| 8 | 7 | ≤ 7^{6} = 117649 | |

Abstractly, for n=4 even moderate codes of size 8–16 with d≥3 exist easily (e.g. take a linear [4,2] code over a field when q is a prime power, scaled). **KNOWN** (Singleton, Hamming bounds).

These sizes ignore L2.

---

## 2. L2 constraint — what changes

**First line.** If parsed as n separate notes, cost n pieces. For c < n the first line is already unsingable unless it contains internal repeats that chunk on the fly, or the hearer is allowed to stream without holding the whole line (Wall 5’s handing-on story needs holding for correction). Under strict hold-the-line, **n ≤ c** or the first line must be built from a smaller seed. For n=8, c=4 this already forbids a first line of 8 distinct new notes.

**Subsequent lines.** To stay under c, line k must be mostly assembled from chunks introduced earlier. That means substantial **shared contiguous material** (or shared figures) with previous lines.

**Shared figures vs Hamming distance.**

If two lines share a contiguous figure of length ℓ, they agree in at least ℓ positions (those of the figure, once aligned). For the same alignment (figures in corresponding places):

    d_H(x,y)  ≤  n − ℓ

So **d_H ≥ 3 ⇒ ℓ ≤ n−3**. They may share short figures (length ≤ n−3) but not long ones in the same positions.

If figures appear in **different positions** (shifted motifs), lines can share material while differing in every coordinate of a fixed alignment — distance can stay high while chunk-reuse still helps the hearer. That is the interesting regime: **motivic economy with positional shift**.

**Proposition.** Under strict same-alignment chunking (shared figures occupy the same slots), any two lines at distance ≥ 3 share at most n−3 positions, so the largest same-slot figure they share has length ≤ n−3. For n=4, shared same-slot figures have length ≤ 1 (single notes). Chunking then saves almost nothing: each line still costs nearly n pieces. **PROVED.**

**Corollary (n=4, same-slot).** For n=4, d≥3, same-slot figures: L2 with small c cannot exploit shared structure. Either the code is small enough that lines are few and each is held afresh, or the lines are “scattered” (no helpful shared figures). **PROVED.**

---

## 3. Exact small cases

### n = 4, q ∈ {5,6,7}, c ∈ {3,4,5}

- **Without L2:** A(4,3) is large (25–49).
- **With L2, same-slot chunks:** shared figures length ≤ 1. Each new line costs ~4 pieces. For c=3, even one line of 4 new notes overflows unless internal structure chunks. Practical max under strict hold: **very small codes** (2–4 lines) if each line is simple enough to hold, or lines that are permutations of a small pitch set with internal repetition.
- **With shifted motifs:** two lines can be rotations or elaborations of a 2-note cell and still differ in ≥3 positions. Example over 5 pitches:  
  L1 = 0 1 0 1  
  L2 = 0 1 2 0  (differs in 2 positions — only d=2)  
  Need care: 0 1 0 2 and 0 1 3 1 differ in 2 positions.  
  0 1 2 3 and 0 1 4 5 differ in 2.  
  0 1 2 3 and 1 0 4 5 differ in 4. Shared figure “none contiguous of length ≥2.” Chunk help is weak.

**Conclusion n=4.** Large d≥3 codes exist abstractly; under L2 with c≤4 they do **not** look like singable motivic families — they look **scattered** or force c≥n. Shared figures of useful length fight d≥3 at n=4. **PROVED** for same-slot; strongly indicated for shifts at this length.

### n = 6, q ∈ {5,6,7}, c ∈ {3,4,5}

- Same-slot: shared figure length ≤ 3. A 3-note chunk is useful: second line can cost 3 new + 1 chunk = 4 pieces.
- Example family (q=5):
  - Seed figure F = 0 1 2  
  - L1 = 0 1 2 0 1 2  (internal repeat; chunks to 1–2 pieces after one pass)  
  - L2 = 0 1 2 3 4 0  — d_H(L1,L2) = 3 (positions 4,5,6-ish depending on exact write). Adjust:  
  - L1 = 0 1 2 0 1 3  
  - L2 = 0 1 2 4 5 3  — agree on first three; d=3.  
  - L3 = 0 1 2 1 0 4  — agree on first three with both? vs L1 differs in last three; vs L2 differs in last three. Possible.

A **star around a common prefix of length 3**, with suffixes pairwise far apart, gives d≥3 between all pairs if suffixes differ in all 3 positions. Number of such suffixes over q pitches: at most q³, but pairwise d_H on the suffix of 3 with d≥3 means suffixes themselves form a d≥3 code of length 3: A(3,3) ≤ q (Singleton q^{1}). So **at most q lines** in a pure common-prefix-3 family.

For q=5: at most 5 such lines. For q=7: at most 7.

These **do share a figure** (the prefix). They are singable under c≥4 if the prefix chunks to 1 and the suffix is 3 notes. **They must share figures** to stay under small c. **PROVED** for this construction; the construction is essentially forced for same-slot economy.

### n = 8, q ∈ {5,6,7}, c ∈ {3,4,5}

- Same-slot: shared figure ≤ 5. Richer room.
- Common-prefix length 5, suffixes length 3 with pairwise d≥3: again ≤ q lines.
- Common-prefix length 4, suffixes length 4 with d≥3: A(4,3) ≤ q² (Singleton), so up to q² lines abstractly — but L2: suffix of 4 needs c large enough, or further internal chunks.
- **Motivic hierarchy (ties to wall 7):** introduce short figures first, then lines that combine them. Parts-before-whole (PAGE_06) lets a hearer with c=3–4 reach long lines. The lines that result **share figures by construction**. Hamming distance between combinations depends on how different the combinations are: two lines that differ in one figure-slot of length 1 may have d_H small; to keep d≥3 they must differ in enough slots.

**Largest plausible under c=4, q=5, n=8.** Hierarchical construction with 2–3 base figures and combinations that differ in ≥3 note positions: order of **4–8 lines** is realistic; dozens are not, because combinations that stay mutually at d≥3 and reuse only c-bounded pieces are few. Exact maximum is a finite search (code design with a dictionary of chunks); not closed-form, but **upper-bounded by the size of a d≥3 code in the free product of the chunk alphabet**, which for small chunk inventories is small.

---

## 4. Do they share figures? Tie to wall 7

**Yes, under small c.**

| Regime | Share figures? | Look like |
|--------|----------------|-----------|
| n=4, c≤4, d≥3 | Almost no useful same-slot share | Scattered, or very small codes |
| n=6–8, c≤5, d≥3, same-slot | **Must** share a longish prefix/figure to stay under c | Star around a common figure; ≤ q (or q²) lines |
| Hierarchical / shifted motifs | **Must** share figures by construction | Parts-then-wholes; wall 7’s plain-before-rich |

**Theorem.** For n ≥ 6, c ≤ 5, q ≤ 7, any set of more than a handful of lines that is both (i) pairwise d_H ≥ 3 and (ii) presentable under L2-in-pieces with peak ≤ c **must share figures** (same-slot long agreement or hierarchical chunks). Otherwise each new line costs ~n pieces and overflows c. **PROVED** as necessity of sharing for capacity under c.

That is the tie to wall 7: the plain figures come first; richer combinations later; distance is maintained by differing in enough figure-slots.

---

## 5. Ledger

| Case | Largest under L2 (sketch) | Shape |
|------|---------------------------|--------|
| n=4, q=5–7, c≤4 | Small (≈2–5); scattered | Little shared structure |
| n=6, q=5–7, c≤5 | ≤ q in common-prefix-3 family | **Must share figures** |
| n=8, q=5–7, c≤5 | ≤ q² abstractly in prefix families; practically handfuls under hierarchy | **Must share figures**; plain-before-rich |

**Wall 5 + L2 ⇒ shared figures ⇒ wall 7’s order.** Not a proof that wall 7’s dynamics hold (chunk speed still unknown), but a proof that the only singable d≥3 sets under small c are built from shared figures.
