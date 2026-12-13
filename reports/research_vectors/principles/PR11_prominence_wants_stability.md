**Mantra: engine checked (TRIED.md: HELD_FIT and DOWNBEAT_FIT, chord-tone shares on held notes and downbeats, a net only, "higher is not better"; the arena's tune-against-chords, chord-tone share and resolved non-chord tones, failed as rankers; PR03, prominence by metric weight, length and height, with no tonal stability; Window 90's first kind, "a key word treated as a passing note"); goal (know from the notes and words alone that a setting works: the word that matters must sit where the ear is settled); mathematics first (this page, before any P1 pair or song is read with it; `coord/ORDER_idea_supply.md`).**

# PR11. Prominence wants stability: the word that matters sits on a tone the ear hears as settled

## The principle
Listeners hear each pitch as more or less settled in its key and over its chord. That is measured directly: probe-tone ratings (Krumhansl and Kessler 1982), the most replicated measurements of tonal hierarchy. Speech, meanwhile, marks which syllables matter (PR03). A setting works when the two hierarchies agree: the words that matter land on tones the ear hears as stable, and passing tones carry the words that pass. A key word on a passing tone asks the listener to treat as passing what the sentence treats as central. That is the writer's first kind of fault (Window 90).

## Formula
For each sung syllable i:
- **s(i)**, spoken prominence, exactly as PR03 (0 unstressed; 1 stress in a function word; 2 stress in a content word; 3 the nuclear accent).
- **σ(i)**, tonal stability of its note = ½ · KK_key(pc) + ½ · KK_chord(pc), where KK_key is the probe-tone profile of the key in force (major or minor) and KK_chord the same profile rotated to the sounding chord's root and quality (a chord heard as a local tonic).

Readings:
- **STABILITY_FIT** = Spearman ρ(s, σ) within each line; the song's value is the mean over lines.
- **KEY_ON_STABLE** = for each line, the percentile of its nuclear syllable's σ among the line's syllables; the song's value is the mean.

## Constants, from the listener
- **The probe-tone profiles** (Krumhansl and Kessler 1982, ratings 1 to 7, tonic first, by semitone):
  - Major: 6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88.
  - Minor: 6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17.
- **That a chord acts as a local tonic** for the tones over it is Krumhansl's finding on chord contexts (1990), not a song statistic. **The weight of ½ is stated, not read**: a measured split between key and chord context was not found. A second form, key profile alone, is fixed now and reported beside it.

## What it forbids
1. A nuclear syllable on a tone below its line's median stability, unless the design declares that word a departure (the deliberate unsettled word).
2. A line whose stressed content words sit on less stable tones than its function words (ρ < 0).
It does not forbid passing tones, chromatic tones or dissonance on the words that pass.

## What is new beside TRIED's rows
HELD_FIT and DOWNBEAT_FIT count chord tones without asking which words they carry, and are nets only. The arena read chord-tone shares as rankers and failed. PR03 reads prominence by rhythm, length and height. **New:** a graded stability measured on listeners, aligned with the words' own prominence, read at the place.

## Ranking or floor
**A floor.** It finds a fault at a place: the key word made a passing note. It does not claim to tell a good song from a great one, and is not to be used as a ranking.

## Predictions and kill rules (written now)
- **P1 first** (the writer's own choices, 13 pairs with both sides): where the two sides differ, the kept side has the higher STABILITY_FIT or KEY_ON_STABLE **at the named place** in more pairs than not. **Kill: wrong on most of the pairs where the sides differ.** Ties are reported, not counted.
- **B2:** in each song, move every line's nuclear syllable to the nearest diatonic tone that is not in the sounding chord (rhythm and words kept). STABILITY_FIT falls on 7 of 7. **Control:** transpose the whole song a whole tone; unchanged on 7 of 7.
- **Away (B3):** on CoCoPops' syllables, the 770 copies' k-damage is not this principle's probe; a stability probe is made there by the same rule as B2.
