# Research vector 65: R1, items 2 to 5. Measures of accompaniment, as exact recipes

9 December 2026. The rest of R1 in `coord/PLAN_the_framework.md`: what in a texture a listener hears as alive or generic (figuration, onset independence, register spacing, voice-leading economy), each as an exact recipe computable from a record's parts. Proposals: judging research proves; nothing is used before. Indexes searched first (Windows 118, 119; Modules 27.42, 27.43, 11.23); J3 already reads parts off the voice's rhythm (OFF_VOICE), parts moving (MOVE), instruments entering and leaving (TEXTURE_CHANGE) and register movement; vector 64 reads where texture changes fall. None of those is repeated.

Two searches; notes in `/home/claude/research_notes/R1 accompaniment measures/` (texture perception, 18 candidates; figuration and generation metrics, 10 candidates). Code: `reports/research_vectors/code/accompaniment_measures.py` (J3's input format, standard library, synthetic check built in). Items RV65.k.

## For Jason

These are measuring rules for the testers, aimed at the raters' words: the piano that never stops, the strings on block chords, an accompaniment that never changes. Each one measures one of those faults in the notes. No published study has yet shown that any such measure predicts how listeners rate an accompaniment, so a test on real songs would be new.

## RV65.1 What the evidence says, in short

| Point | Evidence | Strength |
|---|---|---|
| Shared onsets fuse parts; independent onsets let parts be heard apart | Fischer et al. 2021 (Music Perception, N 40, 44, 40, orchestral scores): onset synchrony the strongest cue (β −.29, −.22); pitch distance next (+.17, +.12); training no effect | MEASURED |
| Listeners follow about three layers, not many | Siedenburg 2021: tracking accuracy .83 with two voices, .72 with three, .63 with four; Huron's limit about three | MEASURED |
| Overlapping ranges blur two lines | Dowling 1973 (N 12): recognition .59 at 0 semitones apart, .69 at 6 or 12 | MEASURED |
| A repeating part fades from attention; repetition itself is normal | Taher, Rusch and McAdams 2016 (N 40): a repeating part loses prominence over time (2-bar repeats, not 4-bar); Duane 2016: accompaniment lines more repetitive than melodies | MEASURED |
| Variety bar to bar does not raise groove | Senn et al. 2018 (665 listeners, 248 drum patterns): rhythmic variability no effect | MEASURED |
| Real drums hold a pattern within a section and change between | Geary 2024: 749 of 997 sections a single pattern; 9.97 changes against 9.15 sections | MEASURED |
| Parallel inner motion costs non-musicians | Poulin-Charronnat 2005 (N 46): accuracy 90.1% to 79.2% | MEASURED |
| Teachers: spare under a busy voice, fill the gaps; vary each verse; pad lines should move | Jazz Piano Site; Kovarsky (Yamaha); Phemister (Calvin Institute); Rabson (Berklee) | THEORY |
| No notes-only measure has been validated against listeners' ratings of accompaniment | Three generation papers ran listening tests and correlated nothing; a 2025 survey (arXiv 2509.00051) finds no validated symbolic metric | Gap |

**One reading of all this (OUR INFERENCE):** an accompaniment sounds alive when it holds a figure within a section and changes it between sections, keeps two or three clearly separate layers, moves in the voice's gaps, stays out of the voice's range, and moves its inner lines. Generated accompaniments elsewhere fail by too much variety (bar-to-bar groove similarity 0.69 to 0.76 against 0.86 in real jazz); ours were heard as too little. **So each measure below is read two-sided: as distance from Lakh's middle, not as more-is-better,** except where noted.

## RV65.2 The recipes (all in the code; constants fixed, to be declared)

Common: read only from the voice's first onset to the end of its last note; onsets on a twelfth-of-a-beat grid; pitched accompaniment tracks only (drums as in J3).

| # | Name | Exact recipe | Mechanism | Reading |
|---|---|---|---|---|
| A1 | **SYNC** (onset independence) | Over every pair of accompaniment tracks with 8 onsets or more: shared onset times divided by all onset times of the pair (Jaccard); mean over pairs | Fischer 2021 | Two-sided |
| A2 | **INNER_MOTION** (block triads) | Over chordal tracks (10 block attacks or more, a block being 3 or more notes struck together): the share of the track's onsets not inside a block attack; mean over tracks | Rabson; Poulin-Charronnat | Low = whole chords only. One-sided upward until Lakh says where the middle is |
| A3 | **REPEAT_RUN** (the figure that never yields) | Bars from the downbeat at or before the voice's first onset; each bar's combined onset pattern (positions in the bar, all pitched tracks); the longest run of bars each equal to the one before, plus one, divided by the bars in the span. Undefined under 8 bars | Taher 2016; the raters' "runs almost non-stop" | One-sided: high is the fault |
| A4 | **ANSWER** (moving in the voice's gaps) | The voice's sounding time = the union of its notes; accompaniment onset times (deduplicated) inside it and outside it; (onsets outside ÷ beats outside) divided by (onsets inside ÷ beats inside). Undefined if either time is under 4 beats | Teaching: spare under a busy voice, fill rests and held notes | Above 1 = the band answers. Two-sided |
| A5 | **MASK** (the voice's room) | Accompaniment note-time above MIDI 48 that overlaps a sung note, and within 3 semitones of that sung pitch, divided by all accompaniment note-time above 48 that overlaps sung notes. **ABOVE**, from the same pass: the share sounding above the sung pitch | Dowling 1973; critical band (about a minor third near middle C) | One-sided: high is the fault. ABOVE reported, not tested first |
| A6 | **VL_SIZE** (voice-leading economy) | In each chordal track, at each change between successive block attacks (3 or more notes both sides, cut to the top 6), the smallest total semitone motion pairing the notes (all pairings tried), divided by the voices; mean over changes; 8 changes or more | Poulin-Charronnat; Bach about 1.5 semitones a voice | Two-sided (pop follows smoothness least at the chord-name level, Harrison and Pearce 2018; this reads voicing) |

**Check run (built in).** A generic arrangement (piano striking the same triad every beat, strings holding block triads over the voice's range) against an alive one (piano below the voice answering in its gaps, a moving inner string line, the figure changed every two lines): INNER_MOTION 0.00 against 0.40; REPEAT_RUN 0.94 against 0.19; ANSWER 0.62 against 1.02; MASK 0.63 against 0.07; ABOVE 0.58 against 0.00. SYNC 0.25 against 0.32 (the check does not separate it; synthetic). VL_SIZE undefined for the generic one (no chord changes) and 0.44 for the other.

## RV65.3 Order for judging research, sized to its power (OUR INFERENCE)

J3 ran at K = 4 with power about 0.2 on 3,600 songs, so the first family should be four:

1. **REPEAT_RUN, ANSWER, MASK, INNER_MOTION** (each tied to a fault the raters named, each with a direction stated in advance).
2. Then SYNC and VL_SIZE as two-sided readings, once the first family's Lakh distributions give the middle (fit on one half, tested on the other).
3. Deferred, in the notes with recipes: figure contrast between sections (an ILS-like reading: same-label sections more alike than different-label ones; human 1.68 to 1.98 against the best models' 1.19 to 1.52), fills on held sung notes, thinning at phrase ends, spacing violations with a register-dependent limit, common tones kept, parallel fifths and octaves (a style flag only).

**Controls:** J3's TEXTURE_CHANGE, MOVE, OFF_VOICE and the number of tracks, so each new measure is read beyond what J3 already holds. **Away from home:** Lakh's 3/4 and 6/8 songs (the grid covers triplets); quantise first, since performed MIDI rarely repeats exactly.

## RV65.4 Cautions

- Lakh MIDI is sequenced, not performed by a band; a part in a MIDI file is a transcriber's arrangement as much as the record's.
- A5 depends on the voice track being the sung line; J3's voice finder takes the named or monophonic upper track.
- Nothing here is a rule for writing yet. If a reading passes, the writing rule follows from its mechanism (for example: hold the figure through a section and change it at the next; answer in the gaps; keep the top of the accompaniment out of the sung range).

Ask: judging research: would you take the first family (REPEAT_RUN, ANSWER, MASK, INNER_MOTION) as J-next, with J3's readings as covariates?
