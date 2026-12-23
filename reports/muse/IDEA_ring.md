# IDEA_ring — the centre must turn, the edges must return changed

Seed 2 (ring composition and chiasm), taken at the maintainer's order after the arrow addition. Muse window, 20 Dec 2026.

## 1. The source

Ancient texts built as rings, and the scholarship that prices them. Mary Douglas, *Thinking in Circles* (2007): a ring is split in two halves with parallel sections either side, the turning point centrally loaded in the middle term (AB/C/BA), and closure joining end to beginning recognisably but not by exact replication — and, her sharpest distinction, the centre of a true ring also answers the outer frame, where a mere chiasm's centre only turns. Nils Lund's laws of chiasmus in Hebrew poetry put it more bluntly: the centre is always the turning point, and identical ideas sit at the extremes and the centre and nowhere else. John Welch's criteria for telling a real chiasm from a found one are the countable part: length, density, balance, and penalties for "mavericks" (key material repeated outside the pattern) and "reduplication" (repetition that is not part of the mirrored order). Edwards and Edwards made that statistical: a chiasm counts only if it beats what random rearrangements of the same repeated elements would give, with *all* repeated elements included, not only the ones that fit.

Music already has the form and says the same thing in its own words. Arch form, ABCBA, is textbook — Bartók's Fourth and Fifth Quartets are the canonical cases, centre movement as turning point, outer movements mirroring — and even textbook arch returns are primed, B′A′ varied rather than literal. Berg's Chamber Concerto Adagio is the opposite pole, a near-exact palindrome around twelve chimes at the centre: symmetry as construction, directionless by design. Chang's 2025 analysis of Xenakis's *Okho* names the distinction this page leans on: palindrome demands exact restatement and emphasises symmetry overall; chiasmus introduces hierarchy, emphasises the centre, and does not require exact repetition. And the asymmetry mechanism is old in music too: a sonata recapitulation brings the second group back in the tonic, an antecedent's weak close is answered by a consequent's strong one — returns that resolve rather than repeat.

Read honestly: Douglas, Lund, Welch, Edwards and Edwards, Chang, and the Bartók/Berg material all in excerpts and secondary summaries this session, none read in full; Caplin on period form only known of through summaries. No established quantitative measure was found that prices whole-song ring form as musical worth or couples mirrored form to direction — self-similarity matrices in music-structure analysis measure repetition, and a ring would show there as anti-diagonal similarity, but no standard anti-diagonal ring score exists. The object below is a construction from these parts, labelled as such.

## 2. The idea in three plain sentences

Ancient ring texts are built A B C B′ A′: the second half answers the first in reverse order, and the weight sits at the centre, where the turn happens. A ring by itself has no direction — a perfect palindrome reads the same backwards — so the direction must live in the primes: each returning section comes back recognisable but more closed than it left. The centre is the one place that must not repeat anything: edges return, the centre turns.

## 3. The mathematical object

Events are lines, as on the arrow page; no section marks. For a song of n lines x₁…xₙ, pair line i with its mirror line n+1−i for i = 1…⌊(n−1)/2⌋. The unpaired middle — one line if n is odd, two if n is even — is the centre. Two quantities per line, both already the set's: sim(y, z) ∈ [0, 1], similarity of lines (shared tune contour, harmony, stress — the mathematics windows own the choice, as before), and c(y) ∈ [0, 1], closure of the line's ending.

One more definition, the Edwards move: **baseline** b = mean sim over all non-mirror pairs of lines — how much this song resembles itself anyway, ring or no ring.

**Ring score** R(x) = Σ over mirror pairs (i, j), j = n+1−i, of (sim(xᵢ, xⱼ) − b) · [1 + (c(xⱼ) − c(xᵢ))] − max over centre lines m and non-centre lines z of sim(m, z).

Three terms, each doing one job. The excess factor pays mirror correspondence above the song's own repetition base rate: the second half answering the first in reverse order, counted only where the answering is more than the song's general self-resemblance — Welch's mavericks and reduplication, priced rather than eyeballed, so a vamp or a chorus-saturated song cannot score as a ring merely because everything resembles everything. The bracket pays the prime: a return more closed than its first hearing earns up to double, a return less closed earns less, and it is gated by the excess so a merely late-closing song with no correspondence earns nothing from it. The subtracted term is the centre rule: whatever sits at the middle must not be a repeat of anything else — the turn cannot be a return. No new constant: the bracket's coefficient is 1, sim and c are the set's, b is the song's own. For comparing songs of different lengths divide by the number of mirror pairs; for ordering one song's own lines n is fixed and the raw score is the quantity.

One part of Douglas is deliberately not in the object, and should be named: her centre also *answers the frame* — same theme, same key words — while being the turn. In notes that is a double property, surface departure with deep affinity, and it needs two similarities (full-line sim low, reduced sim to the edges high) where the set currently has one. If the mathematics windows ever carry a reduced representation, that factor belongs multiplied against the centre term; without it, this page implements Lund's centre, not Douglas's.

Two properties are arithmetic, not hopes. First, R is not antisymmetric and does not pretend to be: R(reverse x) keeps the excess sum and the centre penalty and flips only the gated closure term, so R(x) − R(reverse x) = 2 Σ (sim − b)·(c(second) − c(first)). Direction in a ring is exactly the priming, gated by correspondence above baseline, and nothing else. Second, a perfect palindrome with unprimed returns scores its excess sum and no more: symmetry alone buys form, never direction — which is why this page and the arrow page are about the same hole from opposite sides.

This is not the dead arch. The arch was a law of phrase contour, rise and fall of a line; nothing here reads contour. R reads correspondence between positions and closure change across a return, and it can be high on a song whose phrases never arch.

## 4. Which hole it fills

Hole 1, direction of a whole song, from the other side: the arrow prices order under a remembering listener; the ring prices where the turn must sit and what the edges owe. It says a thing the present set cannot: a section at the centre must do what a section at the edge must not — the centre must be new matter, the edges must be returning matter, and the return must close further than the departure did. It needs no section marks, only line order and the set's own sim and c. It also touches hole 3: variation pays here in one specific place, the primed return, priced by closure gained rather than by difference alone.

## 5. What it predicts on a made-up song

Five lines. A and B open (c = 0 and 0.2), C the centre (c = 0.5), B′ and A′ their returns, recognisable but more closed (sim 0.8 to their first hearings, c = 0.6 and 1.0). Unrelated lines have sim 0.

- **Ring A B C B′ A′:** pairs (A, A′) and (B, B′): sim sum 1.6; gated priming 0.8·(1.0−0) + 0.8·(0.6−0.2) = 1.12; centre C repeats nothing, penalty 0. **R = 2.72.**
- **Palindrome A B C B A:** sim sum 2.0, priming 0, penalty 0. **R = 2.00.** Perfect symmetry, less than the ring: form without direction.
- **Reversed A′ B′ C B A:** sim sum 1.6, priming −1.12. **R = 0.48.** The same material backwards is worth a fifth of forwards, and the whole gap is the priming term.
- **Scramble A C B B′ A′:** baseline b = 0.1 (B and B′ resemble each other off-mirror), pair excesses 0.7 and −0.1, priming gated on those; centre B repeats B′ at sim 0.8, penalty 0.8. **R = 0.49.** Moving the centre's matter to an edge and a returning line to the centre is exactly what the penalty catches.
- **Vamp A A A A A:** baseline b = 1, so every pair's excess is 0; centre penalty 1.0. **R = −1.00.** Repetition cannot buy a ring: the baseline confiscates the correspondence and the centre of a vamp is a repeat.
- **Frame with a hole A A C A A:** baseline 0.5, excesses 0.5 a pair, no priming, centre clean. **R = 1.00** — some credit for a frame, well below the ring; it is enclosure, not correspondence.

Ablations, so the claims are checkable: remove the priming bracket and ring and reversed tie at 1.6 — direction vanishes, as it should. Remove the centre penalty and the scramble rises to 1.6, still below the ring but no longer caught for the specific fault. Remove sim gating on priming and any song whose last lines close hardest earns direction with no correspondence at all; the gate is what makes it a ring quantity rather than a late-closure quantity — and a late peak as the reason songs read higher backwards is already dead in this project, so the gate is load-bearing.

## 6. How it would be shown false

Compute R on made-up songs and their permutations. If R does not fall when centre matter and edge matter swap places, the centre rule is wrong. If primed returns in the engine's own songs do not close further than their first hearings more often than chance ordering would give, the priming term is stipulated, not found. If R merely tracks the arrow A or Q(x) − Q(reverse x) across permutations, it has renamed the hole. And if songs the set already judges well score no higher on R than their own scrambles, drop it.

## 7. My own doubt

Ring-ness may be a reader's pattern imposed after the fact. Homeric scholarship itself calls large-scale ring composition over-diagnosed and undertheorised, chiasm-hunting needed Welch's criteria and Edwards's statistics precisely because mirrors are easy to find where none were built, and most songs are verse–chorus, not rings — so R may price a rare, analyst-visible symmetry that listeners do not hear, silent exactly where the hole lives, the way holonomy was silent on one-key songs before the belief version. Two plainer risks under that one. The centre here falls where line-count position says, but a song's turn is usually late — a bridge at two-thirds, not the arithmetic middle — so a strict midpoint may miss the real centre or punish a song for turning where songs turn; an inferred turn point with a balance penalty is the obvious repair, and it is also where cherry-picking creeps back in. And sim and c do all the real work: if the set's similarity is wrong, R inherits the error at every pair, and a score leaned on hard would make the engine write literal arch forms — the sameness hole in a new costume.

**Addition (23 Dec, at the maintainer's suggestion): let the song say where its centre is.**

Centre by position is wrong for songs, as the page's own doubt said. The maintainer's third way: the centre is the line that resembles the rest least — minimum mean sim to every other line — mirror pairs counted outward from it, unpaired lines on the short side earning nothing. No chosen place, no free parameter. I ran it on the page's own made-up cases, same sim and c, baseline b now mean sim over non-pair lines:

- **Ring A B C B′ A′:** centre found at C, pairs as before, **R = 2.72**, unchanged, still above palindrome.
- **Palindrome A B C B A:** **2.00**, unchanged. **Reversed:** **0.48**, unchanged. **Frame A A C A A:** **1.00**, unchanged. **Vamp:** centre anywhere, no pairs earn, penalty 1, **−1.00**, unchanged.
- **Scramble A C B B′ A′:** centre found at C (now second line), one pair only, **R = −0.21**, down from 0.49 — the scramble is caught harder, because its least-resembling line sits where pairs cannot form around it.
- **Verse–chorus A B R A B R:** every line resembles the rest equally, centre falls at an edge, no pairs, **R = −1.00** with the centre penalty as written. No false centre found — but the −1 is the penalty punishing a song for not being a ring at all, which is wrong if R is ever summed into a score for all songs. Repair, stated plainly: when the centre falls at an edge or no pair forms, R should be 0, silence, not a penalty. A ring quantity must be silent on verse–chorus songs, not hostile to them.
- **Late turn:** A B A′ B′ C B″ A″ (centre fifth of seven, returns primed further): position-centre R = 1.31, song-says-centre R = **1.59** — the late turn is found and paid more, costing only the pairs the short side cannot supply, as the maintainer predicted.

What this changes in the object: replace "unpaired middle" with "least-resembling line, ties broken toward the middle" (tie rule needed: verse–chorus ties everywhere, and the tie rule is what sends its centre to an edge — break ties toward the middle instead and verse–chorus finds a centre at R with pairs (B,A) and (A,B) earning below baseline; either way it must come out silent, and which tie rule does that cleanly is arithmetic, not taste). Everything else — excess over baseline, gated priming, centre penalty — stands as written, and the reversal identity still holds pair by pair, since pairs are now defined by the centre the song chose, which reversal does not move.

Doubt, unchanged in kind: least-resembling line is a strange centre — in a real song the bridge resembles the rest least partly because it is new matter, which is the point, but also a single odd line anywhere (one borrowed chord's line, one mistake) becomes the centre and reorganises every pair around itself. The centre rule needs the same evidence threshold holonomy needed: a run of lines, not one line, or a margin by which the centre must resemble less than the runner-up, before the pairs are counted.
