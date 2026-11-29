# 749.303: the design route judged by the paper's own terms (rule file, before code)

From `NOTES_spec_read.md`. Every form below is the paper's (Luthier v53), cited; nothing is new theory. No mark is closeness to any song's notes.

## The forms

1. **The budget is read** from the design's `departures` (type, total, per-moment ceiling: 19.9 s3; chosen departures with their prices). A design entry that departs and is not priced stops the run (the form's first rule).
2. **Each phrase's melodic DU is counted from the notes** by 19.9 s2's table: 0 for stepwise motion on a stable degree in mid tessitura; 1 for a leap of a fourth or less, or its peak on the 2nd degree, or a tessitura one tier over its section's baseline; 2 for its peak on the 6th or 7th, an ascending leap of a fifth or more, or crossing the passaggio at the peak; 3 for a peak well above the passaggio, a whole phrase held high, or a leap past an octave. A phrase's level is the highest that applies. Harmonic and arrangement DU are taken from the design's priced entries at their places. (Rhythmic DU is left at 0 in this step and said so in the record.)
3. **Gates:** no phrase over the per-moment ceiling; the song's total within the budget counting each chosen departure once; a departure above 1 DU only where the design names one.
4. **The Tradeoff Rule as the pick's first reading (19.9 s4):** the per-phrase spend is highest at the design's hook moment and the phrases before it sit under the ceiling; a build whose spend never comes within 1 of the ceiling is flagged "payload not delivered"; builds are ranked first by whether the peak of spend falls at the hook moment.
5. **The convergence matrix (11.12) at the hook and at the summit:** T, D, H and L read and printed, with the star where all hold. Reported, never a verdict (Principle 10); used only to break ties among builds equal on form 4.
6. **The contour checklist (Part XII), read on the build:** the verse mostly by step and mid-range; the chorus or refrain with at least one leap of a fourth or fifth on a weighted word; steps most common and the largest leap at the hook or summit; the highest pitch at the design's summit; local turns and a global arc. A build missing an item is ranked under one that meets it. This replaces S2, S4, S14 and S15. The directed line's fill takes its allowance of leaps from the phrase's place: a refrain or hook phrase may leap a fourth or fifth onto a weighted word; a verse phrase moves by step.
7. **Distinct but coherent, as Module 27.16's reading relative to the pool:** judging research's two functions (copied into `lib/luthier/pool_reading.py`, credited) are printed for the pick and its pool. Among builds equal on forms 4 to 6, the one further from the pool's centre that is at or above the pool's median for coherence is taken. Information first; the tie-break last.

## Marks (song 32's lyric and design with its departures priced; 1,000 builds)

1. The run stops on an unpriced departure (tried by removing one price) and runs with all priced.
2. The record prints, per phrase, the DU by dimension, the ceilings, the total, and the convergence matrix at the hook and the summit.
3. The pick's spend peaks at the design's hook moment and no phrase passes the ceiling; the total is within the budget.
4. The pick meets every item of the contour checklist that applies; in particular the refrain has a leap of a fourth or fifth on a weighted word and the verses move mostly by step.
5. Judging research's prediction, taken as mine: the pick's coherence is at or above its pool's median.
6. Every design row still honoured; unset byte for byte.

Before the code: read Windows 19.5, 19.7, 19.8, 11.21 and 11.23 in full, and song 32's priced design when the songwriting session posts it.

## Addendum, 29 Nov, before any code (marks unchanged)

After reading Windows 19.7 and 19.8 and Module 11.23: the per-phrase count is taken in all four dimensions the paper prices, each from the paper's own table and no other source.
- melodic: 19.9 s2's table, 19.6 s3 (a peak at or just above the break, 2), 19.7 s5's intervals where the type is congregational;
- rhythmic: 19.7 s1 (where the hook lands in the bar, by type), s2 (density tier against the type's baseline), s3 (syncopation against the type's profile);
- harmonic: as the songwriting session prices the design's chords from 19.5 s2;
- arrangement: 19.8 s2 and s3 (density tier and dynamic step against the type's rows), read from the design's players.
Nominal DU against the ceiling is the rule, as 11.23 says; anything else is printed as information. The "unspent" flag of 11.23 is the Tradeoff Rule's other half and is reported at the hook. No surprise model is used: Window 46's is not in this repository.

## Second addendum, 29 Nov, after the counter's first print and before any mark is read

I wrote the counter (`lib/luthier/departure_reading.py`, reading only, writes no note) and printed it on the third and fifth readings to see that it ran. Form 2 as I wrote it above is wrong against the paper and I say so before anything is marked: I wrote "its peak on the 6th or 7th" and "crossing the passaggio at the peak" for every phrase, where 19.9 s2's table says "**hook** on 2nd scale degree", "**hook** on 6th or 7th scale degree" and "passaggio crossing **at hook**". Read my way, a soprano singing anywhere in her compass costs 2 DU a phrase (over twenty of thirty-three phrases), which prices nothing. Form 2 is therefore the table's own words:
- the degree clauses and the break-crossing clause are counted **only at a hook moment**;
- the leap clauses, the tessitura clauses, "peak well above passaggio" and "sustained high tessitura through full phrase" are counted on any phrase.
A **hook moment** is what the design names: `departures.hook_moment` (for a Narrative, the interpretive line: 19.7 s1, 19.6 s7), the title lines, and the summit. A design that names no hook moment is read with the title lines and the summit only, and the record says so.
The marks are unchanged. What the first print showed, the right way round or the wrong: in both readings the title line is among the cheapest phrases of the song and the spend peaks in Verse 4. That is recorded here so it cannot later be passed off as a prediction.
