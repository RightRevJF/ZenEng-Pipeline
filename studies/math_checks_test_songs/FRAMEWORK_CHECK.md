# Checking FRAMEWORK.md step by step (test songs; one page, amended)

**Mantra: engine checked** (FRAMEWORK.md v2 on research-vectors at 396aa9a8; `oh_measures.py` and `build_checks.py` on luthier-v8-stage1 for what each floor actually measures; my own pages for I4, I5, I6, I7 and the PR03 check); **goal** (one account from which what we hold follows, then says something new); **mathematics first** (definitions and code read; no song opened).

## v2, read 15 Dec 13:2x

**The shape is right.** Five axioms, each item placed as derived, not derivable or contradicted, one stated assumption about value (F5), and the floors and the ranking joined as "decode, then hold, then value". What follows is about steps that are graded higher than their derivation carries.

### A. SUPPORT: the derivation is of a different measure than the one coded
- **What the code measures** (`oh_measures.support`): the share of sung bars where the pitched accompaniment makes 4 or more events. **Drums and percussion are left out**, and every note event counts, so one four-note block chord is 4.
- **Its own stated reason** is that "a thin bed leaves the voice exposed" (NINES_PARTS rule 1), not the metre.
- **The framework's derivation** (F4: the bed cues the metre, one attack per beat) would count **onsets** (a chord once), **including drums**, which carry the metre more than any pitched part in most of the records held. So F4 derives a different quantity: distinct onsets per beat across all parts. It does not derive SUPPORT's form.
- **The step "a sung line alone does not reliably carry the metre (I7, withdrawn)" does not hold.** I7 was withdrawn because my measure read note values instead of a clock. That is a fault in my measure, not a finding about listeners. A withdrawn derivation is no evidence either way.
- **"One attack per beat" is sufficient, not necessary.** Metre is induced from periodic accents (Povel and Essens 1985, which I7 used). A bed on beats 1 and 3, or a half-time groove, cues 4/4 well. So F4 gives no floor at one per beat.
- **So the first prediction does not follow as written.** With chord notes counted separately, a 3/4 bar of bass and two chords already makes 7 events. Fixed-4 SUPPORT will read 3/4 and 6/8 lower only where beds are sparse. Then the reading tests how busy beds are, not F4. If it is kept, it should be stated on the derived quantity (onsets per beat, drums in), with a kill that F4 can lose.
- **Grade:** SUPPORT **not derived in form or constant**. F4 derives a metre-cue floor, a different measure, which could replace it.

### B. LINE_END_HOLD: derived as a cue, not as a floor
- F1 says lengthening is **one** of the cues for a unit's end. In speech, a boundary is also cued by a pause and a pitch reset. In song, a rest or breath after the line is common, and LINE_END_HOLD does not read it: a line ending on a short note before a rest is marked as a unit's end, and fails the floor.
- "1.5 sits under speech's 1.7, so it asks less than speech gives" does not derive 1.5. Any number below 1.7 would read the same.
- **Grade:** derived in form, as SUPPORT was graded in v1, **not in its constant**. The derived form counts a rest after the line as marking the end (note plus following rest against the median).

### C. RETURN_KEPT: derived only if retrieval is all-or-none
- "A changed return is a new item and adds nothing to the old" is stronger than F3. ACT-R's own retrieval has **partial matching** (a mismatch penalty scaled by similarity), so a near return strengthens the old trace in part.
- This matters: the engine varies returns by default (fix 962), and kept songs vary them. With all-or-none matching, the framework says every varied return is wasted, which F3 with partial matching does not say.
- **Grade:** derived **under exact matching**. That premise should be stated as F3's, or F3 should take partial matching, which turns RETURN_KEPT into a balance (how near a return must be).

### D. LIFT_SAME: F1's cue is range, not level
- The derivation uses "focus is marked by a widened pitch range" (Xu 1999). A widened range raises the highs **and** lowers the lows. LIFT_SAME reads the refrain's **level** against the song's.
- So the extension from word to section, granted, derives "the refrain's range is wider than the level-setting sections'", not "above".
- **Grade:** derived, by the stated extension, **in a different form** (range, not level). F4's adaptation level gives contrast against the set level in either direction, so it does not supply "above" either.

### E. I6: its cue is not in F1
- F1 lists three cues: metre, duration and local pitch. I6 rests on transitional-probability dips (Saffran et al. 1996), a fourth cue, from statistical learning.
- **Either F1 adds that cue, with its source, or I6 is not derivable from F1.** Adding it costs nothing and is well grounded.

### F. "A song that fails a floor is not decoded, so nothing of it is held" is too strong, and joining needs less
- A floor failure **lowers** the chance a unit is decoded. It does not zero it: one stress off the beat costs one word, not the song.
- **One quantity would join the account:** what is held = Σ over units of P(the unit is decoded, from F1, F2, F4's cues at it) × its retention (F3). Each floor then enters as a term of P(decoded) at the units it touches, and CARRY becomes this sum. That is one framework, not floors plus a ranking. It would also give the floors their constants, as the size of the loss, instead of fixed thresholds.

### G. The second prediction (lengthening grows with the boundary's level)
- **It follows from F1** (Wightman et al. 1992 show the ladder in speech), and it can be false.
- **But it is likely true of almost every song in notation,** where a section's last note is often a whole bar or tied over. If so, it confirms F1 and **ranks nothing**, like Menzerath (I9). It is still worth reading as a test of F1. It is not a candidate for the judge.
- **Its kill should say what counts as a section's last line.** Is it the last sung line before an instrumental, or before another section? A refrain's last line is often also the song's last.

### What stands
- **Stands as derived:** STRESS_BEAT; PROSODY_FIT's contradiction, and FIT_ACCENT as the derived form; I1; I5; M1 and M2; I4 given F5 (share, not count). DOWNBEAT_FIT's and HELD_FIT's floors stand, and "not higher" is honestly not derivable.
- **Graded down:**
  - SUPPORT (A), to not derived;
  - LINE_END_HOLD (B), to derived in form only;
  - RETURN_KEPT (C), to derived under a premise now unstated;
  - LIFT_SAME (D), to derived in another form;
  - I6 (E), pending a fourth cue in F1.
- **The one change that would most make this one framework:** F (decoded × retained, summed).
