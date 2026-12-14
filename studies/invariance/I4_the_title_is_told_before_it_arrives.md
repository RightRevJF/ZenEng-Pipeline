# I4. The title is told before it arrives (test songs, derivation 4; ground: recognition as it unfolds)

**Mantra: engine checked** (Luthier v56, converted and searched: Principle 22, "the approach is the hook", a design rule from Salimpoor et al. 2011, never measured; no cohort, gating or uniqueness point anywhere in the paper. TRIED.md on research-vectors, all 122 lines: way 4 and PR05/PR05b, "surprising at first and inevitable after", failed as whole-song learnability; vector 68's SONG_LEARNS_ITSELF is that family; Window 46's surprise and entropy measures read listeners' arousal, not the title. Nothing in TRIED reads when a listener can know the title is coming); **goal** (what the better of two sound songs has more of, judged against a work-level yardstick, P1 first, as I2's lemma requires); **mathematics first** (no song opened; `i4_lead.py` runs on made-up songs only).

Research vectors' M2 (posted 07:13) has not been read, and will not be until this page is posted.

## Written first: what the better song has more of
**Of two sound songs, the better one lets its listener know the title is coming before it arrives.** When the title returns, the song's own earlier notes have already told the listener, some notes ahead, that it is on its way. The better song gives that knowledge earlier in the approach.

This is not way 4. Way 4 asked whether the whole song becomes predictable as it goes on, and failed. I4 reads one event only: the title's return. It reads it exactly from the song's own past, with no learned predictor, and it is judged on the writer's choices, not on charts.

## Axioms (each one sentence, with source and constant)
1. **A tune is coded by its intervals and relative durations** (I1's axioms 1 and 2: Dowling and Bartlett 1981; Andrews et al. 1998). So the events read here are (pitch interval, duration ratio), which no transposition or change of tempo alters.
2. **A heard sequence is recognised as it unfolds, by narrowing the candidates that still match.** This is the cohort model of spoken words (Marslen-Wilson and Welsh 1978). The gating method built for it was carried to melodies by Dalla Bella, Peretz and Aronoff 2003: the more familiar the melody, the fewer notes it needs. Nonmusicians needed 4.0 notes on average to feel a melody familiar and 5.9 to be sure. Schulkind 2004 found a melody's opening notes weigh most in identifying it.
3. **Listeners learn a sequence's regularities while hearing it.** Adults and infants learn the transitional structure of tone sequences from exposure alone (Saffran, Johnson, Aslin and Newport 1999). So within one song, the song's own past is a memory the listener can match against.
4. **Anticipating a known reward is itself rewarded.** Dopamine release in the caudate rises in the seconds before a peak moment of a liked piece, and in the nucleus accumbens at the peak (Salimpoor et al. 2011). Huron 2006 calls the reward for a correct prediction the prediction effect.
5. **The title line is the song's payload.** The engine places the title in the hook position (Luthier, the lyric skeleton). That the title's arrival is the moment a listener most wants to know is coming is **assumed here, not read**.

**Stated, not read:**
- **K = 3 events (4 notes):** the shortest context a listener is taken to match against the song's past. It is set at the scale of Dalla Bella et al.'s familiarity point of 4.0 notes. That is a mean, not a floor, so K is a stated constant, not a listener constant.
- **The approach:** the line before the title's line, and the title's line up to the title. Anticipation from further back is not counted.
- **Every earlier match must have led to the title** (no exceptions allowed). This is the cohort model's rule that recognition waits until one candidate is left.

## Steps
1. **What the listener holds.** By axioms 1 and 3, at any note the listener holds the song's past as a sequence of events, unchanged by key or tempo.
2. **When the title is known.** By axiom 2, at a note q₀ the listener knows what comes d notes later only when every earlier place where the last k events (k ≥ K) also occurred was followed, d notes later, by the same thing. If even one earlier match led elsewhere, two candidates remain, and the cohort has not narrowed. So the arrival at p is **known at q₀** exactly when such a context ends at q₀, every one of its earlier matches was followed d = p − q₀ notes later by a title onset, and there is at least one match.
3. **The first arrival cannot be known.** No earlier title onset exists, so step 2 has nothing to match. Only returns are read.
4. **The lead.** lead(p) = p − q₀ for the earliest q₀ in the approach that knows the arrival (0 if none). LEAD(p) = lead(p) divided by the approach's length: the share of the approach heard with the title already known. It lies between 0 and 1, and by axiom 1 no change of key or tempo alters it.
5. **The law.** By axioms 4 and 5, each note heard with the title known is a note of rewarded anticipation. So of two settings of the same return, the one with the greater LEAD gives more of it.
   - **It is "more", not a balance,** on this axis alone. A song whose every return is a verbatim copy of its setup reads LEAD near 1. The law says nothing against that, and nothing about what such copying costs on other axes (way 4's failures say whole-song predictability does not rank). I say so now.
   - **Does the derivation bear "more" all the way up?** (The maintainer's question, 10:50, answered here before any reading.) At LEAD near 1 the arrival is fully expected. The axioms do not say a fully expected arrival loses its own reward. Axiom 4's source tested exactly that case: Salimpoor et al.'s listeners chose their own highly pleasurable music and were screened for chills that came reliably, so the peaks were known ahead and still released dopamine at the peak. **So "more" holds up to 1 within these axioms.** What would break it is an arrival reward that falls as the arrival grows predictable (as surprise-based accounts hold). That is not in my axioms, and I do not add it to rescue or to cap the law. P1 and B3 are where it would show: if kept sides cluster at middle LEAD and lose at the top, the law is false as "more".
   - **Where it is silent:** a song whose title never returns, or whose setups are all identical, gives no contrast.
6. **What makes LEAD low.** The setup line before a return changed from the one before the first arrival (a varied verse ending, a new pre-chorus), or a setup that once led to the title and once led elsewhere. These are writing choices, made where the writer's ear works.

## The quantity (coded in `i4_lead.py`; selftest 6 of 6 on made-up songs)
- **Input:** a song's sung notes in order: midi, duration, line, and the word each syllable belongs to (with its first syllable marked). The title's words.
- **Events:** e_j = (midi_j − midi_{j−1}, dur_j / dur_{j−1}).
- **Title onsets:** notes whose word starts the title's word sequence (case and punctuation ignored).
- **Per returning onset:** lead and LEAD as in step 4, with K = 3 and the approach as stated.
- **Per song:** LEAD = the mean over the title's onsets after the first.
- **Checked on made-up songs:**
  - a return after the same setup line is known 7 notes ahead of a 10-note approach (LEAD 0.7);
  - the setup line changed before the return: LEAD 0;
  - the same setup once led elsewhere: LEAD 0.2;
  - transposed and slowed: every lead unchanged;
  - no return: no reading;
  - title found by its words, case and punctuation ignored.

## What would show it false
1. **P1 first (work-level):** take the pairs whose two sides differ inside the approach of a returning title onset, and whose LEAD differs. **Predicted: the kept side has the greater LEAD in more such pairs than not.**
   - **Kill:** wrong on most of them.
   - **If no pair qualifies, P1 cannot read I4, and that is no pass.** Said now: P1's places may rarely sit in a returning title's approach, and verbatim returns read LEAD near 1 on both sides.
2. **B3, listeners (CoCoPops arousal, second):** at returning title onsets, the rise in mean arousal from the approach's first note to the onset is larger where LEAD ≥ 0.5 than where LEAD = 0.
   - **Kill:** the difference is zero or negative. If either group holds fewer than 20 arrivals, it is under power, and that is no pass.
3. **Our seven songs are not a test.** I4 ranks and does not floor, and the engine's verbatim returns would read near 1. **B2 probes are not useful:** changing a setup lowers LEAD by construction.
4. **What could fail is axiom 5 and step 5's reach:** that the title's arrival is the moment worth knowing ahead, and that the writer's ear weighs it. P1 is the test of that.
