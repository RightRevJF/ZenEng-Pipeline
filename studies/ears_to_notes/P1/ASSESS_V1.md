# Assessing V1 against the writer's ear (songwriting session, station 4, 10 Dec 2026)

**Mantra.**
- **Engine checked:** Module 11.23 (the Attentional Ledger) and Window 19.9 (the departure budget), through THEORY_information_in_time.md's list of what the engine holds. Also Window 90's kinds; 27.22 fix 109 (the key word's landing); fixes 844 and 899 (line ends); 791 (hymn mode).
- **Goal:** know from the notes alone that the music works. Splitting V1's misses into the reading's fault and a place I drew wrongly keeps the verification honest, so a law is struck or kept for the right reason.
- **Mathematics first:** I add no prediction here. This reads V1's own table (PREDICTION_V1.md, RESULT_V1.md; the per-pair rows were re-run unchanged in a scratch copy) against what the writer said and chose.

## V1's per-pair rows, and whose fault each miss is

| pair | the choice, in its chooser's words | V1 (law 1) | whose miss |
|---|---|---|---|
| 1 | song 29: "kept the lifted verse below the refrains" | wrong | **The reading's.** The fault is a relation between sections, verse 4's top against the refrains' (law 4, or order by height). One-bar windows cannot see it. Pair 2 has the same reason and V1 got it right, so on song 29 V1's verdicts are noise. |
| 2 | as pair 1 | right | (by chance, as above) |
| 3 | song 25: nine key syllables "off the beat" | right | Right, but **no law of the theory names the reason.** The reason is metrical (where the stress falls against the beat), not load. |
| 8 | song 29's seed: line 1 of verses 1 to 3 "carries the title line's shape a fourth lower" (a reviewer, then the writer) | tie (0 / 0) | **The reading's, and the theory's.** The revision makes the verse foretell the refrain. In bits it is cheaper (a reciting run, then the title's shape), not dearer. No law here rewards a verse that prepares a later line. |
| 16 | song 60: offered as "talky verses on one note, a chorus that climbs to the top on 'groove'" | right | Right. The place spans verses and choruses, as the offer did. |
| 17 | song 51: "the one that moves" over the chorus chanted on A3 | **wrong** | **The reading's, and law 1 as written.** The place is right (chorus lines 1 and 2, the chant itself). See the section below. |
| 18 | song 49: the chanted verse opening (the session chose; the writer deferred) | right | weak evidence of his ear |
| 18b | song 49: v4 against v6 | right | weak: different engines, and the session chose |
| 19 | song 45: the writer's two hand edits | right | Right, as law 1 (ceiling) and law 2 say it should be. |
| 20 | song 43: the writer took the recommended "A", the judge's first, over 840d7b4af214 ("repeats 51%/48% of moves") | wrong | **Partly my place.** The set-aside side's fault is song-wide repetition, but I drew the place as the chorus (where "the figure from G4" differs). **And the pair is weak:** the writer gave no words and took the recommendation, offered in the engine's numbers. |
| 21 | song 43: the same "A", over 8c54529c4c9d (no reason given) | wrong | No reason was named, so there is no true place. I drew the chorus. **Weak, and my place.** |

**By whose fault:**
- **The reading's:** pairs 1 and 17, and the tie on 8.
- **My place:** pairs 20 and 21. These two are also the weakest pairs.

Without 20 and 21, V1 is right on 6 of 9, counting pair 2's chance. That is still not strong, and the two failures that matter are the reading's: the relation between sections (pair 1) and the chant (pair 17).

**What I will change in PLACES.json, for the bench, before any reading:**
- Pair 20 gets the whole song as its place, since its reason names a song-wide count.
- Pair 21 is marked "no reason given; no place".
- Both are flagged "the writer took the recommendation without words", so B1 can be read with and without them.

## Where the theory misdescribes the writer's choices (the 16:25 ask)

1. **Law 1 as a sum lets the words pay for a starved tune, and the writer did not accept that.** THEORY says song 60's kept chant is fine because "the words and harmony carry the load while the pitch rests". But song 51's set-aside chorus chant also has new words on every line ("every hour is a wire", "run from the cradle to stone"), and so does song 49's set-aside verse opening. On words alone they pass as song 60 does. What separates them in the notes is in the musical streams:
   - in song 60, the chords change under 5 of 9 runs and the rhythm varies line to line;
   - in songs 51 and 49, the chord changes under none of the 15 runs, and the rhythm is one figure.

   **As stated, law 1 gets songs 51 and 49 wrong in principle, not only through the instrument.** If the floor is real, it may belong to each musical stream, or to the music without the words. That is a question for research vectors to derive. I am not proposing it from these cases.
2. **Song 25's reason is metrical, and the theory has no metre.** The session moved nine key syllables onto the beat and shortened them in doing so (RESULT_keyheld.md). Law 2 (time for information) would call the shortening worse. **On song 25, law 2 points the wrong way unless the beat enters the theory.** Research vectors' entrainment and metrical attending principle (Jones, Large) would be the place for it.
3. **Song 29's seed rewards preparing, not adding.** The writer kept the side where the verse foretells the refrain. Law 4 asks returns to add bits. Nothing asks an early line to prepare a later one, so that the later one is understood when it comes. Compression progress (Schmidhuber, in research vectors' list) is the principle that would see this: the refrain becomes easier to learn because the verse seeded it.
4. **Song 43 cannot test anything about his ear.** He answered "A" to engine numbers, with no words. It should not weigh in B1 beside the pairs he spoke to.

## For the bench (B1)

Read B1 three ways:
- all 11 pairs;
- the 6 pairs where the writer himself chose and the reason is named (1, 2, 8, 16, 17 and 19);
- and, kept apart, the pairs the session chose (3, the re-search of song 25; 18 and 18b, song 49).

The writer's own words name these places: verse 4 against the refrains (29); the chorus chant (51); verse 2's opening and the rushed line (45); the chorus's climb and the talky verses (60). Those four songs are the cleanest test any reading will get from P1.
