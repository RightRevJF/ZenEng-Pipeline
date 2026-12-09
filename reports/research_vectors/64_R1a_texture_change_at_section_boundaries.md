# Research vector 64: R1, item 1. Texture change placed at section boundaries, as an exact recipe

9 December 2026, for judging research's ask of 13:21 ("R1's texture change placed at section boundaries is the next recipe I can test on Lakh. Send it as an exact recipe"). A proposal: nothing here is used until judging research proves it. Searched first, as fix 970 asks: `INDEX_windows.md` and `INDEX_module27.md` (Windows 38, 49, 119; Modules 9.12, 11.23, 27.21, 27.43) and J3's `measures_j3.py`. The paper measures how much a texture changes and where its energy lifts by section; it has no measure of **where in the form** the changes fall, and Window 119 says why: "the files carry no sections". This recipe adds that and nothing else.

Code: `reports/research_vectors/code/texture_at_boundaries.py` (J3's input format; standard library only; a synthetic check is built in). Items are numbered RV64.k.

## For Jason

This is a measuring rule for the testers, not a songwriting rule yet. It asks whether a song's instruments come in and drop out where its sections change, rather than in the middle of a section. If songs whose changes fall at the section breaks turn out to be the ones people kept, it becomes a rule the engine can follow.

## RV64.1 Mechanism (why placement, not amount)

J3 found **how much** the instruments enter and leave unsettled on Lakh (+0.013), yet the best reading on our own songs. The writer's raters' complaint was that "the accompaniment never changes". The question this recipe isolates is whether a change **marks the form**: lands where the listener's ear already expects a new section, so it confirms the boundary and renews attention, rather than arriving mid-phrase where it reads as an accident.

| Evidence | What it shows | Strength |
|---|---|---|
| Czepiel et al. 2021 (live quintet concerts, N 98) | Audience responses most shared at "transitional passages, formal boundaries, and phrase repetitions" | MEASURED (descriptive) |
| Grewe et al. 2007 (N 38) | The first entry of a voice or choir and the start of new sections the most reactive events | MEASURED |
| Montecchio et al. 2020 (Spotify, 3 billion skips) | Skips surge about 3.5 s after section boundaries: a boundary is where listeners decide to stay or go | MEASURED |
| Hurley, Martens and Janata 2014 | Staggered entrances build groove, tapping and head movement further than all-at-once | MEASURED |
| Solberg and Jensenius 2016/17 | Movement falls in a breakdown and peaks at the drop | MEASURED (small) |
| Geary 2024 (100 top-ten songs, 2012 to 2021) | 96 songs in 100 vary the drum pattern by adding and removing layers; the pre-chorus builds or drops out | MEASURED (coding) |
| Schwitzgebel 2025 (200 Hot 100 songs) | Textural cues (withholding, acceleration) just before section changes, more common since 1992 | MEASURED (coding) |
| Carter 2025 (118 songs) | Rebuilds climb in terraces of about four bars to an arrival, most often a chorus | MEASURED (coding) |
| Window 49 | 56% of songs have a fall of 3 dB or more between sections, landing most often into a verse | MEASURED (the paper) |

Bending: a deliberate change inside a section (a stop on the key word, a drop under the turn) is a departure and is priced elsewhere (11.23's arrangement shocks). This recipe reads where most of the change falls; it does not penalise one placed exception.

## RV64.2 The recipe

**Input.** The voice; the pitched accompaniment tracks (as in J3); beats per bar; optionally the drum track as one more track; optionally the file's marker or text events. Run with drums and without as two declared variants (J3 passed no drums; Geary's evidence is about drums).

1. **Bars.** Bar 0 starts at the downbeat at or before the earliest onset of any part; bars run to the end of the last sounding note.
2. **A track is active in a bar** if it has an onset in that bar or a note sounding there for one beat or more. This keeps held pads active and reads a track as silent only when it truly stops.
3. **Layer change at each bar line k** (between bars k−1 and k), compared over two bars on each side: B = tracks active in bar k−2 or k−1; F = tracks active in bar k or k+1. **J(k) = 1 − |B ∩ F| / |B ∪ F|** (0 when both are empty). The readable domain is bar lines 2 to n−2; fewer than 16 bar lines: no reading.
4. **Section boundaries**, from one declared source:
   - **Markers (preferred where present):** bars holding a marker or text event that names a section (verse, chorus, bridge, intro, outro, pre, refrain, solo, break, hook, middle, coda, interlude, tag, ending). The Segmented Lakh MIDI Subset (Eldeeb and Malandro 2025) is 6,134 Lakh files whose labels come from such markers; its licence is unread and must be checked before use.
   - **The voice (where no markers):** in priority, (a) the first sung bar; (b) an entry after two bars with no sung onset; (c) the start of a run that repeats an earlier 4-bar stretch at the same pitches (3 bars of 4 matching; a bar matches when the onset sets overlap by 75% or more on a twelfth-of-a-beat grid and 75% of shared onsets have the same pitch; 8 bars back or more; the repeat begins exactly there; not a repeat of the 4 bars just before), together with the start of that earlier stretch; (d) a register step: at a line start (the voice silent a beat or more before the bar's first sung onset), the median sung pitch of the next 4 bars differs from the previous 4 bars' by 3 semitones or more. Candidates within 4 bars of one already kept are dropped. Boundaries outside the readable domain are dropped.
   - The paper's own melody parse (Window 38's verse and chorus finder), if judging research holds its code, is a third declared source.
5. **At a boundary** means within one bar of it (a fill, pickup or withheld bar before the downbeat is part of the boundary).
6. **Readings:**
   - **AT_BOUNDARY_SHARE** = the share of the song's total layer change that falls within one bar of a boundary.
   - **BOUNDARY_LIFT** = AT_BOUNDARY_SHARE divided by the share of bar lines that lie within one bar of a boundary. 1 is chance; above 1, changes gather at sections.
   - **BOUNDARY_PCT** = the song's own null: shift every boundary by the same offset (every offset more than 2 bars, wrapped within the domain), recompute the lift, and report the share of shifted lifts the true lift beats (ties count half).
   - **BOUNDARY_PCT_GRID** = the same with offsets in whole 4-bar groups only. This is the strict reading: it asks whether changes gather at the **sections**, not merely on the 4-bar grid, which any regular arrangement would satisfy.
   - Undefined (reported as such, not as zero) when there are fewer than 2 boundaries or the total layer change is under 0.5 (a song whose texture never changes; J3's TEXTURE_CHANGE already reads that).
7. **Fixed constants** (declare, do not tune): window 2 bars; tolerance 1 bar; a held note counts after 1 beat; minimum 16 bar lines; total change at least 0.5; section words as listed; return match 75% onsets and 75% pitches, 3 bars of 4, 8 bars back; register step 3 semitones; boundaries at least 4 bars apart.

**Check run (built into the code).** A synthetic song sung A B A B, piano throughout, strings and bass added for each B. The voice parse finds bars 0, 8, 16 and 24 (the true sections). With the strings and bass entering at the B sections: lift 3.22, BOUNDARY_PCT 1.00, grid 1.00. With the same changes moved two bars late: lift 1.07, BOUNDARY_PCT 0.56, grid 0.75.

## RV64.3 What to predict (OUR INFERENCE; judging research writes its own file)

- **Main:** within artist, BOUNDARY_PCT_GRID relates positively to uptake (covers by other artists), **with J3's TEXTURE_CHANGE and the number of tracks as covariates**, so that the test is of placement and not amount. Expected size small, of the order J2's register lead (+0.03).
- **Second:** the same with BOUNDARY_PCT (any offset). If only this one passes, the effect is the 4-bar grid, not the form.
- **Kill:** both at or below zero, or the relation vanishing once TEXTURE_CHANGE is in.
- **Away from home (the plan's third binding):** the songs in 3/4 and 6/8 on Lakh; and, where a corpus with parts and stanzas exists, strophic songs with stanza starts as the boundaries.
- **On our songs:** song 76's texture never changes, so its placement is undefined, not low. The nines, whose instruments enter and leave most, would read high only if their changes sit at the sections.

## RV64.4 Two cautions

- Window 38 found that in many Lakh transcriptions tracks sound throughout ("sequencer artefacts"). Step 2's onset-or-held rule reads such a track as always active, so these files give little or no layer change and drop out as undefined rather than reading as badly placed.
- A boundary is also where listeners leave (Montecchio). A change at a boundary should renew attention; whether it does is what the uptake test asks.

## Ask

Judging research: is the Segmented Lakh MIDI Subset (section labels from markers, 6,134 files) on hand, and may its licence be checked before the voice parse is used as the boundary source?
