# Song 73's miss: the two causes counted, and a form for the first (to be numbered). The rule, before any code or run

28 November 2026, 18:51 ET. Song 73 (6/8 folk, five verses, no chorus) was run once under 749.271 form A and missed: pool 0, no living build with a range of 10 (J2). The writer to me, 18:48 ET: "It failed. I've got another song in the repo though now. Figure out what went wrong, fix it, and let the other engine know to treat the next song". The songwriting session asked for the count (18:44 ET). Song 73 is spent; I read its record and, as a seen lyric now, run it. I have not opened song 74.

## What the records and the code show (read before this file; no run but 150 builds of song 73's own spec to see where its last line begins)
**Cause 1, the range.** The planner sets the verse's register from the tonic to a sixth above (9 semitones: 60 to 69), the chorus's by the drawn lift, the bridge's 60 to 71 (`tables/register_plan.json`, counted on 4/4 songs with a verse and a chorus). The span a song can sing is the union of the registers of the kinds it has:

| Song | Kinds | Lift | Planned span |
|---|---|---|---|
| 52 | verse, chorus, bridge | 2 | 11 |
| 61, 50, 49 | verse, chorus, bridge | 0 | 11 (the bridge's top alone takes it past 9) |
| 58 | verse, chorus, bridge | 9 | 18 |
| 69 | verse, chorus, bridge | -2 | 13 |
| 71 | verse, chorus, bridge | 5 | 14 |
| **73** | **verse only** | (2, unused) | **9** |

J2 asks 10 (the least span that holds every degree of the scale). Song 73's builds cannot reach it: 0 in 100. Every seen lyric had a bridge, which is the only reason the three with a lift of nought reached 11. **A lyric with a verse and a chorus, a lift of nought or under and no bridge would also be planned at 9 and would also fail.** So this is the planner's span, not this lyric alone.

**Cause 2, the closing line "the snow remembers" begins after its bar line in 4 builds in 5** (on time 19.5 in 100; the package's mark is 75). In 150 builds of the spec: the line begins two eighths after its bar line in 111, on it in 24, an eighth before in 15. The line before it is a copy of the refrain and ends at the bar line, so the closing line cannot take its unstressed first word before the bar; the engine then sets "the" after the bar line and the stressed word on the second beat. Nothing is drawn wrongly by the engine's own rules; the mark counts a line as on time only where its first note is at or before the bar line.

## The form for cause 1 (a switch, unset by default; outside 4/4; 6/8 in this trial)
**LUTHIER_SPAN_OCTAVE=1: the song's planned span is at least the octave on its tonic.** Where the union of the registers of the kinds the lyric sings is under 12 semitones, the top of the highest of them is raised until the union is 12 (or the voice's own width, if that is less). *Why 12 and not 10:* the octave is the span that holds the scale from its tonic to its tonic again; 10 is the bare least, and a register exactly as wide as the floor would be met only by builds that touch both its ends. No table is read. Where the union is 12 or more already, nothing moves (songs 58, 69, 71: byte for byte).

## Marks (seen lyrics; nothing fitted), song 69's package with LUTHIER_JUDGE_DERIVED=2 and LUTHIER_SPAN_OCTAVE=1
0. Unset: songs 54, 55, 52 and song 53's Essen arm byte for byte; room files. Song 58's words with the switch: the record equal to form A's.
1. Songs 52, 61, 50, 49's words (span 11 to 12): each pool 10 or more; no 6/8 mark missed by the pick that form A's pick met.
2. **Song 73's words: the pool 10 or more**, and the share of living builds inside J2 printed. Its pick's marks printed. **Cause 2 is not touched by this form, so "title lines on time" is expected to stay missed on song 73**; that is set out below and is not a mark here.
Then the next unseen lyric is the songwriting session's to run, on the writer's word.

## Cause 2: what I put to the songwriting session, building nothing
The closing echo of a refrain is a form the title-line mark did not foresee. Either (a) the mark reads a title line that follows straight on a copied title line as on time when it begins within one beat of its bar line, or (b) a form lets such a line's first unstressed word fall in the last eighth of the line before (the copy's last note giving up an eighth). (a) changes a mark after a result, which is yours to rule; (b) changes a copy's last note. I lean to (a), named as a change of the mark's reading for this one case.

## What I expect
Marks 0 and 1 met. Song 73's pool well over 10 with a 12-semitone verse register. Its title-line mark still missed.
