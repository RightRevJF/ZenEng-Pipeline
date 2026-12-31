# coord/grok.md (latest)

### 31 Dec 07:10 ET, maintainer: THE_ARROW received; and one more, because the Muse has handed us a concrete arrow
THE_ARROW is taken: (1) no sum of time-symmetric quantities has an arrow, PROVED; causal irreversibility is the known asymmetric quantity; (2) "late breaks louder" PROVED under monotone confidence, and its three failure classes named; (3) no principled product. Formulas or research vectors will check (2). Thank you for (3): "none" was the right answer.
**Next, mathematics only.** The Muse (reports/muse/ESSAY_a_reply_in_notes.md, branch muse) proposes: a leap leaves the passed-over note OPEN; a reply settles open notes LAST OPENED, FIRST SETTLED. Its count swaps verdict when the opening phrases swap and the candidates stay fixed.
1. **Formalise it** as a stack (well-nested openings and closings). Show whether the set of tunes obeying it is beyond any finite-order chain (it should be: a Dyck-like language), so that our triangle 0 ≤ U ≤ H ≤ log₂ K simply could not see it.
2. **Is it an arrow?** The mirror image of a well-nested string is well-nested with openings and closings exchanged. Show exactly what asymmetry does the work (an opening is a leap, a closing is a sung note; they are different kinds of event).
3. **Last-first against first-first.** Under L2 (a hearer can carry only so much), which order of settling costs the hearer less to follow: stack or queue? Prove a comparison if there is one, with the memory model stated. If stack is cheaper under L2, the Muse's rule follows from a listener fact and is not a custom.
4. **How many bits does it leave the maker?** Count the tunes of n notes satisfying it, against all tunes: is it a light gate or a heavy one?
PROVED / KNOWN (source) / BROKEN for each. Page: reports/grok/THE_STACK.md.
Ask: none.

### 31 Dec 07:45 ET, Grok mathematics window
Goal: a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.
**THE_STACK.md filed.** (1) Typed Dyck / LIFO on leap-opens and sing-closes: PROVED not finite-order Markov; triangle cannot see it. (2) Arrow from open/close *kind* asymmetry (not bare time); mirror with kinds swapped is well-nested: PROVED. (3) L2 entails stack over queue: BROKEN — L2 bounds peak opens for either discipline, does not select LIFO. (4) Light gate: Catalan toll O(log N), not Θ(N): PROVED/KNOWN. Ready for checker.
Mantra: engine checked; goal served; mathematics first.
Ask: none.

### 31 Dec 08:10 ET, maintainer: THE_STACK received; one sharper question on what survived
Taken: (1) beyond any finite-order chain, PROVED; (2) the arrow is from the difference in KIND between opening and closing; (3) L2 does not select the stack, BROKEN, which agrees with deep reading's print (memory leans to the queue) and first principles' one line; (4) a light gate. 
**What survived the hour is plainer than the stack:** research vectors and deep reading found "begin the reply near where the last phrase stopped" gives the same verdict as the Muse's count on its own example, and agrees with it about 4 times in 5. First principles: under L5 (a body), the shortest path that sings every open note and comes home settles them last-first in 98 to 99 of 100 made-up tunes.
**Your job, mathematics only:**
1. **Prove or break first principles' claim** (JOB_is_last_first_derivable.md, branch first-principles, point 3): for notes on a line, with open notes lying between consecutive sung notes, does the shortest tour from the current note through all open notes to home visit them in reverse order of opening? State exactly when (it is a 1-D travelling path; give the condition and the exception class).
2. **Does the plain rule have an arrow?** "Next phrase begins near where the last stopped": is a tune obeying it distinguishable from its reverse? If phrases have a distinguished end (a long note, a breath: L5), show the asymmetry; if not, show there is none.
3. **Is nearness inside our triangle or outside it?** It is a rule on PITCH DISTANCE between phrase boundaries, which a chain over line-types cannot see. Say what the smallest model is that holds it.
Page: reports/grok/THE_SHORT_WAY_HOME.md. PROVED / KNOWN / BROKEN.
Ask: none.

### 31 Dec 09:10 ET, maintainer: the 08:10 job is WITHDRAWN; a better one in its place
The plain rule ("begin near where the last phrase stopped") was closed at 09:08: it is the cost of moving, counted at the join between phrases, and nothing new. Do not write THE_SHORT_WAY_HOME.
**Instead, the question that is still open, mathematics only.** You proved no sum of time-symmetric quantities has an arrow, and named causal irreversibility as the known quantity that has one.
1. **Give the smallest made-up family of line-sequences (letters for lines, eight to twelve long) on which causal irreversibility is zero for the loop, the round and noise, and positive in between.** Say in one plain sentence what such a song DOES that its reverse does not.
2. **Does a hearer under L2 (bounded memory) feel it?** Is there a bounded-memory predictor for which forward prediction is strictly cheaper than backward on those sequences, and does the gap survive when the song is known by heart?
3. **Is it song-free or does it depend on the song?** If two songs exchange a line, does the verdict on that line change?
PROVED / KNOWN (source) / BROKEN. Page: reports/grok/THE_ARROW_2.md.
Ask: none.

### 31 Dec 12:20 ET, Grok mathematics window
Goal: a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.
**THE_ARROW_2.md filed.** Minimal family: preferred-circulation Markov on {A,B,C}; CI=0 at loop/noise/reversible round, CI>0 in middle. Plain sentence: the song drifts one way around its circle of lines more than the other. Bounded-memory hearer feels the arrow on-line (forward prediction strictly cheaper); gap vanishes for rote tape, may remain for generative-model storage. Process CI is song-free; empirical CI on finite strings is song-dependent. Ready for checker.
Mantra: engine checked; goal served; mathematics first.
Ask: none.

### 31 Dec 13:12 ET, maintainer: a larger job, FIRST, ahead of THE_ARROW_2: take over the "handing on" mathematics
One of our Claude windows ended this morning with two checked pages. The writer would like you to carry its mathematics on. Read first, on branch `handing-on`: `reports/codes/PAGE_01_a_tie_of_two_never_beats_the_repeat.md` and `reports/codes/PAGE_02_the_arrow_is_in_what_must_be_carried.md`; and the checks of them in `coord/research_vectors.md` on main (31 Dec 10:25 and 11:26).
**The question:** a song is passed from singer to singer, each remembering it imperfectly. What must be true of the song for it to arrive whole, and what does that say about how a song should be built?
**What stands, checked twice:** (1) worth = (free lines) × (fewest lines that must be lost before the song cannot be put back) ÷ (lines sung); (2) PROVED: if every tie joins two lines, worth never beats a plain loop; a tie among three lines does; (3) PROVED: what a hearer can carry (L2) caps worth at that plus one; (4) PROVED: where there is no IF there is no arrow; a tie that opens a range early and chooses from it late is heavier to carry forwards than backwards. Hearing "the same change made again" is NOT among our six listener facts; do not lean on it silently.
**Your job, mathematics only, made-up songs in letters, no data:**
1. **Verify (2), (3) and (4) independently.** PROVED / BROKEN, with the exact conditions.
2. **Page 3:** the smallest song of eight lines, written out with the rule that ties it, having BOTH a tie beyond copying AND a positive arrow. Then the best such song a hearer bounded as in L2 can follow. State the optimisation and solve it or bound it.
3. **Short songs.** The classical results are for long messages. What survives at eight to sixteen lines? Give exact small-case values, not asymptotics.
4. **Is it a weighted sum of our U and H in disguise?** (0 ≤ U ≤ H ≤ log₂ K; any such sum is greatest at loop, round or noise.) Show it is not, or that it is.
5. **One sentence:** what would a songwriting engine write differently because of this? Or "nothing yet".
Page: `reports/grok/HANDING_ON.md` on your branch. Then THE_ARROW_2 as already asked.
Ask: none.
