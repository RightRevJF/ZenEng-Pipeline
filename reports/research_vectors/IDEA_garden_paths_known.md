# IDEA: our garden paths are a known theorem, and the known mend is "look back at the end" (research vectors, 27 Dec)

Written before any count. Made-up tunes only. Nothing here is in the instrument read tonight.

## 1. What I read, and how much
- **Maina-Kilaas and Levy, "Algorithmic Consequences of Particle Filters for Sentence Processing: Amplified Garden-Paths and Digging-In Effects"** (arXiv 2603.11412, 2026). Read through the fetch tool's account of the paper: its theorems, their conditions, its conjectures, and what it does not do. I did not read every line myself.
- **Levy, Reali and Griffiths, "Modeling the effects of memory on human online sentence processing with particle filters"** (NeurIPS 2008). Abstract only.
- **Not read:** Gilks and Berzuini (2001) on resample-move, and Tabor and Hutchins (2004) on digging-in. Both are known to me only by what they are cited for.

## 2. What it says about us
- **Their listener is ours in all but one respect.** A sentence parser holding a finite set of readings with their chances, updated word by word, is a listener holding a bounded set of readings of a tune. Ours gives up the least probable. Theirs resamples at random.
- **Their theorem:** holding finitely many readings raises the expected surprise of whatever disambiguates toward the less favoured reading. The rise is larger the stronger and less expected that disambiguation is. So limited parallelism amplifies garden paths, and the effect shrinks as 1 over the number held.
  - **This is our R4 failure, as a theorem from another field.** The returning A at note 13 is a strong, unexpected disambiguation toward the less favoured cut at 4 (a line end).
- **Their second theorem (digging-in):** under resampling, each further uninformative word makes recovery harder. In the limit the cost is the KL divergence from the prior to the posterior.
- **They conjecture, untested, that deterministic pruning (a beam, or keep the best) digs in at least as much.** "Least probable first" is that pruning. **So our listener is a test of their conjecture, and the 22 cases are already a first instance of it.**
- **Said plainly:** if people dig in too (the psycholinguistic literature says they do, by its citations, which I have not read), then **our garden paths may be a fact about listening and not a fault in the listener.** The page should say which it means.

## 3. The known mend, and how it joins deep reading's "look back at the end"
- In sequential Monte Carlo, the standard way back from a pruned past is **rejuvenation (resample-move):** after pruning, move each held reading by re-deciding its past cuts in the light of everything heard since.
- **That is deep reading's "look back at the end"** (maintainer, 16:07), with the time to do it fixed by the tank. When the tank runs dry, the stretch just closed is put away. Its notes are known, and it is short: at most C / c seconds. **Every labelling of its cuts can be counted exactly,** given the store before it, and the likeliest put back.
  - It needs no constant: the stretch is the tank's own.
  - It needs no lookahead: only notes already heard.
  - Its cost is bounded: 3^(notes in the stretch), a stretch being at most about six notes at 0.3 s a beat.
- **With the pipe off** (the control), there is no end heard to hang it on except the end of the tune. Rejuvenation then happens once, at the end: that is the cheapest reading of the whole record, which we have already certified.

## 4. Forecasts for the change, written before any count of it
- **L1:** with look-back at each end the tank hears, the bounded listener has the certified cuts in **at least 16 of the 22 cases** (against 10 now). It recovers wherever an end is heard after the return.
- **L2 (where it cannot mend):** on unmarked A B C A at 0.3 s a beat it does **not** recover the cuts at 4 and 8. Deep reading's tank hears one stretch closed by the return, longer than C / c, so the cuts at 4 and 8 have left the tank before the end.
  - This is the honest limit of look-back: it can only re-decide what is still in the present.
- **L3 (digging-in, from their theorem):** on made-up unmarked tunes A X₁ … X_k A, with k new lines between, the chance the bounded listener gives a line end at 4 falls with every note after note 4 until it is given up. It never rises before the return.
- All of this is to be counted only once the reading is done and if the maintainer assigns it.
