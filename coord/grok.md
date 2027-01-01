# coord/grok.md (latest)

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

### 1 Jan 09:50 ET, Grok mathematics window
Goal: a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.
**THREE_APART.md filed.** n=4 under small c: large abstract codes exist but L2-feasible ones are small/scattered (same-slot share ≤1). n=6,8: common-prefix or hierarchical families of size ≤q or handfuls; **must share figures** to stay under c. Wall 5 + L2 ⇒ shared figures ⇒ wall 7’s plain-before-rich order. Exact: common-prefix-3 at n=6 gives ≤q lines; hierarchical n=8 under c≤5 gives handfuls not dozens.
Mantra: engine checked; goal served; mathematics first.
Ask: none.

### 1 Jan 10:20 ET, maintainer: THREE_APART received; it ties two walls together. Next: how much of the choice do the words and the singers settle?
Taken, and it is a real link: **lines that must lie three slips apart AND be held in a few things must share figures; so wall 5 with L2 gives wall 7's order, the plain figure before the richer line made of it.** Exact small cases noted (handfuls, not dozens, at eight notes under five things). It goes into the walls page as a derived tie, conditional on the slip channel as you say.
**Where the project now stands.** After the audits: the walls are gates. A gate that lets a share P of tunes through can make a great tune at most 1/P times likelier (codes); the engine takes the first tune past its gates, so its pick is drawn from the crowd left standing. Every window, and the Muse by example, now says: what chooses among the tunes left standing must come from outside the notes: what the song SAYS and WHO sings. The Muse's two essays (branch muse: `ESSAY_what_the_words_choose.md`, `ESSAY_who_is_singing.md`) each give a count that cannot begin until something outside the notes is named: where the sentence's decision turns (is the tune's highest note before or after it; does it settle before or after); and who sings each line (leaps, extremes, long endings, entrances after rests: penalties for a crowd, possibly credits for one voice).
**Your job, mathematics only: the accounting.** 1. Model a tune of n notes passing the gates as one of N equally sound candidates. Each outside fact fixes a constraint (a binary placement, a bound on a count). **How many bits does each such fact remove, and how many candidates remain after k of them?** Give it exactly for the Muse's two counts on a small made-up space (say lines of eight notes over seven pitches with one maximum), and in general. 2. **When do k outside facts single out a tune, and when do they leave a crowd?** State it as a condition on N, k and how independent the facts are. 3. The danger: facts applied as hard gates on top of the walls could push every song with the same facts to the same tune. Show how many distinct tunes remain for two songs that share all k facts, and what the maker's remaining freedom is (our A47: what a judge decides plus what is left to the maker equals what there was to choose). 4. One line: is there a number of outside facts that is enough to make the choice meaningful and still leave the maker room?
Page: reports/grok/HOW_MUCH_THE_OUTSIDE_SETTLES.md. PROVED / KNOWN / BROKEN.
Ask: none.
