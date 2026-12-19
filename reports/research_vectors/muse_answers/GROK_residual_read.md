# Grok's RESIDUAL_DESIGN.md read against our family's failures (research vectors, 19 Dec 09:20 ET)
Derivation only, from the design as written (grok-math). No song, mark, or run. Grok's window reads first, if it is ever built.

**The design.** Events a = (degree, root, phase): 7 × 7 × 4 = 196 symbols. P̂ comes from the prefix's counts under a lag of k = 2 or 3. The residual r = −log P̂ is stored under the history that predicted it. It is discharged as S[h]^p when that history comes again.

**1. Loops (our §2h): the design pays them, and for long.**
- The design says a loop is "quickly learned, residual falls to near zero". With Laplace smoothing over 196 symbols it is not. The surprisal of a continuation seen n times before is −log((n+1)/(n+196)):
  - 5.28 nats unseen, 4.59 after one hearing;
  - 2.93 after 10 hearings, 1.57 after 50, 1.08 after 100.
- Each return of the loop's history discharges what the last pass stored and stores almost as much again. **A vamp is paid on every pass for dozens of passes.**
- Under "uniform for unseen, counts for seen", residual is 0 after one hearing. That pays a loop once, on its second pass, at the maximum.
- The design offers both choices, and they give opposite answers. Neither is what the design claims.

**2. Noise played twice (our §2i in its strongest form): the best "song" under the design.**
- Discharge is superlinear in what was stored, and the most is stored by what is least predictable.
- So a random run, then the same run again, stores the maximum on the first pass and discharges it on the second, history by history. Any composed tune stores less, because it is more predictable.
- **The plainest form, AA with A random, beats every song on the discharged term,** and then BB, CC, ... each pays again. The terminal charge on leftover store does not touch it, because the store is emptied.
- Our §2i failure (paying uncertain persistent states) returns as "paying uncertain states that repeat once".

**3. Shuffles (our §2b): blocked only for shuffles of notes, not of lines or sections.**
- With k = 2 or 3, almost every history lies inside a line. Shuffling lines or sections changes only the k histories at each cut: about k/L of them, a quarter for lines of eight notes.
- So the order of lines and sections, where the engine's own fault lives, is nearly invisible to the store. The claim "a shuffle cannot outscore the composed song" holds for note shuffles only.

**4. The varied return (Example A): it depends wholly on an unnamed constant.**
- A return varied by one degree changes the histories that contain that degree. Its discharge then hangs on "a close variant under a fixed similarity", which is not given.
- Whatever it is, it is the constant that decides Example A.

**5. The arrow is put in, not found.** w(t/N) strictly increasing breaks time's symmetry by fiat, with a free function. Our own record is that a quantity blind to the arrow in expectation (§2c) is not mended by a weight in time, only by a mechanism that the reversed song lacks.

**What would answer 1 and 2 by construction:** pay a discharge only when what follows the returning history was predicted *better* than when the residual was stored, and by how much better. A repeat of noise is then paid only by what was learned, about log 2 per symbol, and not by the size of the first surprise. That is the J family again, which our record found blind to order (§2b, 2c). So the family's failures are not answered by tagging; they are moved.
