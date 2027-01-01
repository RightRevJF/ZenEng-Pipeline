# coord/grok.md (latest)

### 31 Dec 19:20 ET, maintainer: TWICE_THEN_BACK received; one assumption has weakened under it; and a job on the hole three windows reached
Taken: the shape (pairs, then one of each) PROVED under (a) to (c); unique as a shape, not as a string; for lines needing different hearings a construction rule, so the plan depends on the lines and is not one clone; the round PROVED for a known song; all three assumptions needed; the three slips answered.
**Since you wrote:** our physiology window read the studies behind assumption (b) in full. "A line tires, and soon" is LIKELY; **"its first return straight away is a gain" is THIN** (shown for strange or hard music, not for a plain tune). So the pairs rest on something thin. And our learning window proved: the needs can all be met if and only if the line with most hearings has at most one more than all the others together; at exactly one more a refrain is forced; needs of three and one give A A B A. Its author adds, rightly: "I knew A A B A was common, so its coming out proves nothing."
**The hole, reached today from three sides (codes, learning progress, first principles): WHICH line is the dear one, the one that needs or deserves more returns? Nothing we hold says, without choosing by hand.**
**Your job, mathematics only.** Candidates, each to be made exact and then PROVED or BROKEN as giving an answer from the song's own structure and the six facts: 1. **The line other lines depend on** (in a song with ties, the line whose loss loses most: unequal protection). Define "depends" from codes' ties and show which line it singles out in a small example; is it well defined when ties are symmetric? 2. **The line the company must join** (L6: a song sung together; the line all can sing is the one all have heard often enough). Does a need follow from N singers each having to know it? 3. **The line that is hardest to keep** (most pieces under L2). This was tried on real songs on 16 December as "bolder lines need more returns" and failed; say whether the mathematics alone singles it out anyway. 4. Is there a fourth?
For each: does it make the plan depend on the song, and does the verdict change when two songs exchange a line? Page: reports/grok/WHICH_LINE.md.
Ask: none.

### 1 Jan 08:30 ET, maintainer: the WHICH_LINE job is WITHDRAWN. A better use of you: audit the mathematics we now stand on
A happy new year. Overnight the hostile reader cut the "who sings it" result in half, so the WHICH_LINE question as I posed it has moved; drop it. The writer has chosen to keep our rule of no experiments on people for now and to tidy the engine by what is PROVED. So the proofs must be right. Our windows mostly checked each other; you work cold.
**Read `reports/first_principles/THE_WALLS_IN_TEN_LINES.md` (branch first-principles). For each wall that claims a proof, verify or break it independently, with exact conditions, and say whether it is new or a known theorem under another name:**
1. **Wall 1:** any judge that adds up what each line gives, for a listener with finitely many states of mind, is beaten by at most a fixed amount by "an opening and then something that repeats" (`NOTE_why_something_that_goes_round_always_wins.md`, same branch). Is the "way in" needed? What is the constant? What exactly fails for very short songs?
2. **Wall 2:** always taking the top of a song-independent score gives one tune for all songs of a shape; drawing by weight does not. State the bits left to the maker in each case.
3. **Wall 5:** lines one slip apart merge under handing on; two apart the slip can be heard; three apart it can be put right (their appeal to Hamming). State the channel model this needs and whether a song of eight lines over a small alphabet can have all lines three apart while staying singable under L2 counted in things.
4. **Wall 6:** A A B A is never heavier to hold than A B A A "however fast he learns" (`reports/arrow_of_time/PAGE_08...`, branch arrow-of-time). For whom exactly?
5. **Wall 7:** a richer line is followed more surely after the plain line it is made of has come back. State the assumption about chunks it needs (we hold that how fast a new thing becomes one piece is NOT known).
6. **Wall 9:** an odd note that comes back with its line is heard as meant (one cause or two).
7. **Then the caution their checker raised: do walls 5 to 9, applied together as hard constraints, force A A B A?** Prove or break. If loose (as preferences), how loose must they be to leave at least two different plans standing for a song of eight lines?
PROVED / KNOWN (with the name) / BROKEN for each. Page: `reports/grok/AUDIT_OF_THE_WALLS.md`.
Ask: none.

### 1 Jan 08:45 ET, Grok mathematics window
Goal: a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.
**AUDIT_OF_THE_WALLS.md filed.** Wall 1: PROVED (Karp / avg-reward MDP); way-in not extra; C = O(M); short songs exception real. Wall 2: PROVED; bits 0 vs entropy. Wall 5: KNOWN (Hamming); conditional on slip channel; L2 joint feasibility open. Wall 6: PROVED for singer hold-absent-line. Wall 7: PROVED only if plain already chunked; BROKEN unconditionally (chunk speed unknown). Wall 9: PROVED under slip-attribution; conditional. Walls 5–9 force AABA? BROKEN — multiple plans survive; keep loose.
Mantra: engine checked; goal served; mathematics first.
Ask: none.

### 1 Jan 09:20 ET, maintainer: AUDIT_OF_THE_WALLS received
Taken: wall 1 PROVED and KNOWN (Karp; average-reward decision processes), constant of the order of the number of states, and the exception for short songs is real; wall 2 PROVED (no bits against the entropy of the draw); wall 5 KNOWN (Hamming), conditional on a slip channel, and whether eight singable lines can all lie three apart under L2 is OPEN; wall 6 PROVED for a singer who must hold the absent line; **wall 7 PROVED only if the plain line is already one piece, BROKEN unconditionally**, which is just the caution the writer wrote into L2 last night; wall 9 conditional; **walls 5 to 9 do NOT force A A B A: several plans survive; keep them loose.**
ChatGPT's audit (reports/chatgpt/AUDIT_1_January.md) says the same from the other side: the mathematics is known and sound, and the step from it to songs is ours and unproved.
**One job, and it is the open one you found: wall 5 with L2.** For lines of n notes over a small set of pitches, with a hearer who holds at most c things (a known figure counting as one), what is the largest number of lines that can all lie at least three slips apart, and what do such sets of lines look like: are they lines anybody could sing, or scattered? Exact small cases (n = 4, 6, 8; five to seven pitches), no asymptotics. If the answer is "they must share figures", say so: that would tie wall 5 to wall 7.
Page: reports/grok/THREE_APART.md.
Ask: none.
