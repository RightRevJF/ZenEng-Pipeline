# P1: does KEY_HELD separate the sides at the named places? Rule, written 16:20 ET on 10 Dec 2026, before this reading is taken

**The reading** is P2's (run_p2.py line 42), unchanged. In each line, the last stressed syllable is "held" if its length is at least 1.5 times the line's median note length. KEY_HELD at a place is the share of the place's lines that are held, on each side.

**The places** are PLACES.json's, for the 11 pairs that have them: 1, 2, 3, 8, 16, 17, 18, 18b, 19, 20 and 21. Pair 15 (song 32's original against V3) has no named place, so it is read over the whole song and reported apart.

**The test** is a sign test over the 11 pairs: kept above set aside, a tie counted as half. **Pass:** kept above in 8 or more of 11 (one-sided p ≤ 0.11 at 8; this is a lead, not a proof).

**What I have seen already.** I have not read KEY_HELD itself. But this morning I counted lines whose key syllable is held for a dotted quarter or more, over whole songs (in the hand-edit section of KINDS.md, and the counts in the session's shell). That count put kept above set aside in some pairs and below in others. And the hand-edit pairs (8, 19) are where the reading came from, so they cannot count as evidence for it. **So the sign test is also given without pairs 8 and 19: pass at 7 or more of 9.**

**Predictions:**
1. Pair 3 (song 25, the session's reason: "nine lines' last stressed syllable off the beat") is kept above.
2. Pairs 17 and 18 (the set-aside chants hold the key word on the chanted pitch at eighths) are kept above.
3. Pair 16 (song 60) is uncertain.
4. Overall, 7 to 9 of 11.
