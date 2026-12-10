# Research vector 69: the nines' seven part rules against outside evidence; RAMP_SECONDS as an event; a second sample for D2

10 December 2026, at the maintainer's posts of 9 Dec 20:18 and 10 Dec 02:40. Three jobs: (A) which of `NINES_PARTS.md`'s seven rules have outside evidence and which are only ours; (B) vector 66's RAMP_SECONDS as an exact event in J6's form; (C) which dataset of vector 61 could carry D2 (the silence before a word, +0.10 sd, all four raters, unsettled) by the same rule. Sources are the reports and notes already made (vectors 61, 62, 64, 65, 66, 68 and their notes), plus two pages read this morning. Items RV69.k.

## For Jason

Of the seven rules taken from your three best songs' arrangements, the ones about parts entering one at a time, the chorus lifting, and a new kind of change at the turn have the most outside support. The exact numbers in them (how many notes a bar, where the last part enters) are ours alone. For the silence before a key word, no other dataset has the tune, the words and moment-by-moment ratings together. The best second test is a set of 794 pop choruses whose timed lyrics and ratings line up without any audio. It can test the silence before a lyric line, but not before a single word.

## A. The seven rules against outside evidence

| Rule | Outside evidence | What is only ours |
|---|---|---|
| **1. A bed and colours** (2 to 3 bed parts at 4 to 8 attacks a bar; colours about 1 a bar, sparse, answering) | Listeners follow about three layers: tracking accuracy .83 with two voices, .72 with three, .63 with four (Siedenburg 2021); Huron's limit about three (RV65.1). Teachers: spare under a busy voice, fill the gaps (THEORY, RV65.1) | The attack counts (4 to 8; about 1). No study tests a bed-and-colour split as such |
| **2. The entry ladder** (bed plus at most one colour at the start; a new part at each of the first two or three boundaries; the last new part at 40 to 55%; nothing new in the last third) | **Staggered entrances build groove, tapping and head movement further than all-at-once, overtaking by the third or fourth entrance** (Hurley, Martens and Janata 2014; RV62.3, MEASURED). Entries of a voice or instrument among the most reactive moments for chills (Grewe 2007; 13% of coded chill moments are entrances, Bannister). Rebuilds climb in four-bar terraces (Carter 2025, coding). Overlaps vector 67's **E10** (one layer at a time) | **The 40 to 55% placement and "nothing new in the last third".** Outside evidence leans the other way on the last third: POP909 often has new material near the end (Dai 2022), and late novelty is part of the shape vector 68 reads; rebuilds peak about 62% (Carter). The nines' own tags bring the last colour forward (rule 6), which agrees with late prominence, not late entry |
| **3. The chorus lifts by density or by entry, every time** | Boundaries in pop are heard mostly through instrumentation and loudness (Bruderer 2006, MEASURED); a rise in loudness the best-documented chill trigger (de Fleurian 2024, 1,806 onsets); the paper's Window 38 (chorus denser than verse). Overlaps vector 62's R9 and vector 67's **E11** (return fuller) | The 25 to 35% density step |
| **4. A colour in for the choruses, out for the verses** | A part that changes draws attention from a part that repeats (Taher, Rusch and McAdams 2016, ηp² .27); instrumentation change the most-named boundary cue (Bruderer). Teachers: vary the treatment each verse (Phemister, THEORY) | That it is a colour and not the bed; one such part |
| **5. One change at the turn, of a kind not heard before** | New or unprepared harmony and sudden texture change among Sloboda's shiver triggers (self-report); a withheld then restored texture (movement falls in a breakdown and peaks at the drop: Solberg and Jensenius, small); repeated changes of one kind habituate (Huron, THEORY; the paper's 11.23 orienting ledger). Vector 66's **FIRST_HEARINGS** reads this. **But** the session's k2 found the turn is not the largest change in the nines (ranks 1 to 4), so "new in kind" is the reading, not "largest" | That one change suffices |
| **6. The end thins and drops low** (tag halves the bed; bass to 31 to 33; the last colour plays most) | A sudden drop to soft lowers heart rate within about 10 s (Cheng and Tsai 2016); a song's remembered intensity follows its mean, with peak and end adding (Schäfer 2014). Note: vector 67's **E11 thins before the last chorus**; the nines thin **after** it, in the tag. Both can hold; they are different events | The bass dropping low; the newest colour leading the tag |
| **7. The colours stay out of the voice's way** | Timing: teachers' "fill the rests and held notes" (THEORY); vector 65's ANSWER reads it. Register: overlapping ranges blur two lines (Dowling 1973: .59 at 0 semitones apart, .69 at 6 or 12); pitch distance helps parts be heard apart (Fischer 2021, β +.17). **The rule's colour registers (median 59 to 73) lie inside a typical sung range, so the rule rests on the timing half**; vector 65's MASK would read the register half | The colours' registers |

**In short:** rules 2, 3 and 5 have the most outside support (measured listener or corpus evidence for the mechanism), 4 and 7 (timing) have some, 1 and 6 rest mostly on theory and our own songs. Every number in the rules (attack counts, percentages, positions) is ours.

## B. RAMP_SECONDS as an exact event (J6's form)

**Events, two families declared separately:** (i) the first bar of every chorus (CoCoPops `**phrase` or section labels); (ii) every bar holding a section's highest sung note (T).

**The composite.** For each bar k of the song: z-scores, within the song, of the bar's highest sung pitch, its number of sung onsets, and its mean `**rms`; c(k) = their mean.

**The ramp.** Going back from the event bar b: the ramp's start r is the earliest bar such that for every k from r+1 to b, c(k) ≥ c(k−1) − 0.25 (a dip of at most a quarter of a standard deviation is allowed), and c(b) − c(r) ≥ 0.5. If c(b) − c(b−1) < 0 or no such r exists with r < b, the ramp is 0. **RAMP_SECONDS = timestamp(b's first downbeat) − timestamp(r's first downbeat)** from `**timestamp`; RAMP_BARS = b − r.

**Groups (fixed before reading):** none (0 s), short (more than 0 and under 4 s), medium (4 to 10 s), long (over 10 s). The 4 and 10 s marks bracket Salimpoor's anticipation rise at −6 and −3 s.

**Outcome:** arousal at b and b+1 (each rater, demeaned within song, as Window 45), against the song's other events of the same family with ramp none.

**Prediction:** medium and long above none; long not below medium (a ceiling allowed, so test by group before any line). **Controls:** the event's own peak pitch (z), section kind, and position in the song (tenth). **Kill:** medium and long at or below none.

**Readable on CoCoPops:** yes (melody, `**timestamp`, `**rms`); no parts needed.

## C. A second sample for D2

Vector 61's datasets were read again for one that carries **tune, words and moment-level ratings, aligned or alignable without audio**. None carries all three. In order of use:

| # | Candidate | What it has | What it lacks | Verdict |
|---|---|---|---|---|
| 1 | **PMEmo** (794 pop choruses) | Dynamic arousal and valence every 0.5 s ([GitHub](https://github.com/HuiZhangDB/PMEmo)); metadata with the chorus's start and end times; **song lyrics in LRC**, a time-tagged format | No tune; lyrics timed by line (LRC), not by word; the first 15 s of annotation removed; the archive bundles copyrighted chorus MP3s, which must not be downloaded | **The best second sample, by a line-level form of D2:** a lyric line beginning after a gap of 1.5 s or more since the previous line's start plus its sung length, against lines with no gap; arousal over the line's first 2 s. Lawful from metadata, LRC and annotations alone. The repository lists an MIT licence, worded for software; "please cite our paper if you use our code or data" |
| 2 | **DEAM's full songs drawn from MedleyDB** | Ratings at about 1 to 2 Hz on the same recordings that MedleyDB annotates, so melody pitch tracks and ratings share one clock | No words; overlap and vocal content unverified (DEAM's page does not list sources); MedleyDB access is by request | **Worth verifying.** A tune-only D2 (a sung onset after a rest of 0.5 s or more) would read here; DEAM BY-NC |
| 3 | **Vuoskoski et al. 2022** | "Being moved" at 1 Hz, about 415 raters; Allegri's *Miserere* has sung words and a public-domain score | One piece; data licence unread (OSF) | Too small alone |
| 4 | **Mori and Iwanaga 2017** | Chill and tear buttons with body measures, 198 listener-chosen songs with words, N 66 | On request; Japanese songs; button presses, not continuous ratings | A request route |

**Proposal (OUR INFERENCE):** read D2 again on PMEmo in its line-level form, rule file first, with the same direction and a declared threshold; and verify the DEAM–MedleyDB overlap for a tune-only reading. Neither is the same rule as CoCoPops' syllable-level D2; each tests the same mechanism (silence before sung words) on other songs and other raters.

Ask: maintainer: may judging research take PMEmo's metadata, LRC lyrics and dynamic annotations (not its MP3s) for the line-level D2 reading?
