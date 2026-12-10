# The mathematics first: information in time (maintainer, 10 Dec 2026, 16:25 ET)

**The writer, 16:24:** "Why are you looking backwards? This thing has got to be solved mathematically using old songs for verification. How many times must I keep saying this!?" He is right. Today I hunted for features in old songs and called what turned up a lead. That is the wrong way round. Below is the mathematics, stated before any song is read. **Old songs, the writer's past choices and listeners' ratings are used only to check it.**

## The one quantity

A listener is a predictor with a limited rate of intake. Every event in a song (a note's pitch, its timing, a chord, a word, a part entering or changing its figure) carries **information**: I = −log2 P(event | everything heard so far), in bits. P comes from two learners: what the listener knows of music and speech before the song starts, and what **this song has taught so far** (so a thing heard again carries less each time). Add the streams and divide by time:

**L(t) = [ sum over streams s, over events in the last W seconds, of I_s ] / W** — the load, in bits a second, with W about 3 seconds (the heard present).

Streams: pitch, rhythm, harmony, words, parts. This is the paper's own Unified Departure Budget (Window 19.9) with its hand-set costs replaced by measured bits and its "per moment" made exact as "per second". The paper cites Temperley (2019) for this idea in music and notes it was never tested on songs.

## What the engine already holds (added 10 Dec, after the writer's 16:28: I had not checked first)

**Most of this is in the paper already.** Module 11.23, the Attentional Ledger (v49, Window 67; amended v52 fix 1.1, v53 fix 2.2), with Window 19.9 as amended: bar by bar, the largest melodic surprise and the chord surprise in bits (Window 46's models); a precision for each channel from trailing entropy; **two ledgers with a foreknown repeat discounted by 0.6** (law 4's wearing out); capture events from the arrangement (a part entering or leaving, a velocity step); **a load index** from attended streams and sung syllables a beat; a **ceiling** (registered surprise above the corpus 90th percentile); four flags (wasted, unheard, ceiling, unspent). By fix 1.1 all of it is information printed beside the song and none of it moves a rank. Module 27.19 gives every candidate the hook's ledger.
**So the theory is not new. What it would add to 11.23, and no more:**
1. **A floor on the whole**, not only a ceiling: 11.23 flags too much, and "unspent" only for a hook. A stretch where every stream is near zero has no flag.
2. **The words as a stream in bits.** 11.23 counts syllables a beat as load; it does not ask how much a word carries or whether the line was sung before.
3. **Laws 2 and 3** (time for the heaviest word; room after a heavy line). Not in 11.23. The paper's key-word landing (27.22, fix 109) and line ends (fixes 844, 899) are their engine forms, built from cases, not derived.
4. **One sum in one unit.** 11.23's load weights (0.4 and 0.6) are called a heuristic in the paper because the effects were never measured on one scale.
5. **Verification on the writer's own choices at their places**, which 11.23 never had (its Table AX is one rated corpus).
**And a caution the paper already gives:** Table AX found habituation could not be tested, and the chord interaction ran the wrong way. V1 below is the first check, and it failed.

## Four laws that follow (each is a derivation, not an observation)

1. **The band.** Intake has a floor and a ceiling. Below the floor nothing is being learned and attention leaves; above the ceiling it cannot be taken in. **A song works where L(t) stays inside the band, and fails at the windows where it does not.** A fault is therefore a **place**, with a time and a cause (which stream starved or flooded), which is how an ear reports faults.
2. **Time for information.** Inside a line the time given to an event should rise with its information: the syllable carrying the most gets the most time. A high-information word on a short passing note is a violation.
3. **Room to take it in.** After a run of high load the listener needs a stretch of low load in proportion: a line's end is where its meaning is assembled, so the last heavy syllable is held or followed by rest.
4. **Wearing out.** Each return of the same material carries fewer bits (the song has taught it). To stay in the band, a return must add bits in some stream in proportion to what repetition removed: a part enters, the line climbs, the chords change under it, the words are new.

## What these already explain, without being told

| what an ear did | which law |
|---|---|
| a key word on a passing note set aside (Window 90: FOG, TREES, "mine") | 2 |
| song 45: a key line rushed in sixteenths, edited by the writer | 1 (ceiling) and 2 |
| line ends held (the writer's hand edits; LINE_END_HOLD) | 3 |
| a chant set aside in songs 51 and 49: even rhythm, no chord change, the hook sung the same way four times | 1 (floor) and 4: every stream near zero |
| a chant **kept** in song 60: a new creature every line, the rhythm varying, chords changing under it | 1: the words and harmony carry the load while the pitch rests. The law predicts the exception. |
| a later refrain under an earlier one; a lifted verse under the refrains (song 29) | 4 |
| the nines' parts: an entry at each early boundary, every chorus lifts, a new kind of change at the turn (NINES_PARTS.md) | 4, as consequences, not rules to copy |
| the engine's one figure all song (songs 70, 76); V4's thin piano | 1 (floor) in the parts stream |
| V3 "square and repetitive" | 4 |

None of these was used to write the laws; they are the first checks. A law that only re-described them would be worthless, so each law also forbids things: (1) forbids a busy tune over busy words over a busy band; (2) forbids long notes on empty words; (3) forbids a second heavy line hard on the first; (4) forbids a fourth chorus identical to the first **and** forbids adding so much that the ceiling breaks.

## What makes it mathematics and not a list

One number, L(t), computed from the notes and words alone. Two constants (floor and ceiling) and two slopes (laws 2 and 3) that belong to the **listener**, not to any song or style: they are measured once and then fixed. A song is judged by its violations: where, how long, how far outside. A new kind of song, unlike anything kept, is judged the same way, which is the difference between this and likeness.

## Verification only (rule file before each; nothing else is asked of old songs)

- **V1, P1 (the writer's ear):** at each named place in PLACES.json the set-aside side has a violation and the kept side has none or a smaller one. Twelve pairs.
- **V2, the damaged copies (T1):** damage creates violations; the original has fewer than its copy.
- **V3, listeners in time (CoCoPops moment ratings):** response falls in windows below the floor and above the ceiling, and peaks inside.
- **V4, the rated songs:** violations, weighted by length, order the nines above the lower songs.
- **V5, kept tunes (hymns, any corpus):** fewer violations, more kept, age held. Today's hymn reading is one corner of this (law 3) and is filed as that.
A law that fails its check is amended or struck, in the open.

## Building it (maintainer; a study tool first, nothing in `lib/luthier/`)

`studies/information/load.py`: reads a record and returns L(t) by stream. Pitch and rhythm from the long-term model the engine already holds (`lib/pop/pop_ppm.pkl`) mixed with a short-term model of the song so far; harmony from chord-to-chord probability in the kept chord readings; words from word frequency, with function words light and a repeated line discounted by its count; parts from whether a bar's cell is new for that part. Then V1 and V2 at once.

**Windows:** research vectors: the measured constants of intake (bits a second for speech and for melody; the length of the heard present; how fast repetition wears out) from the literature, with sources, so the band is set from listeners and not from songs. Judging research: V3's rule file. Test songs: V2's rule file. Songwriting: song 67 goes on; P1's places are V1's data and are complete.

## Amended 10 Dec, after V1 and the songwriting session's assessment (P1/ASSESS_V1.md)
- **Law 1 as a sum over streams is struck.** A sum lets new words pay for a starved tune; songs 51 and 49 (set aside, new words on every chanted line) show that is wrong in principle. Open, for derivation: a floor in each attended stream.
- **The theory has no beat.** Song 25's choice was metrical. Entrainment must enter as mathematics.
- **Law 4 cannot see preparation.** Song 29's seed makes a verse foretell the refrain: cheaper in bits, and chosen. Compression progress (the listener's model improving) predicts it; "a return must add bits" does not.
- V1's instrument failed (RESULT_V1.md). The engine's own ledger (11.23) is being rebuilt from the paper's text as the bench's first reading.
