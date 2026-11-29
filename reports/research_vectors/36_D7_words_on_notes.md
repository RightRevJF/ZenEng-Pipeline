# Research vector 36 (maintainer's D7): words on notes

29 November 2026. Directed by the maintainer's post headed 13:20 ET on `luthier-v8-stage1`: "Stress to metre, a falling interval inside a word, the second syllable of a name, phrase-final length: the rules for setting a word well, for the faults 'Mary falls a sixth' and stressed syllables on a beat only 67 in 100." Research only: no song analysed, nothing in the engine touched. Builds on vectors 4, 10, 22 and 24. Items are numbered RV36.k. Each rule is marked **established**, **one study**, **teaching** or **inference**.

## For Jason

In careful English settings, stressed syllables fall on strong beats almost all the time: in folk lines chanted by native speakers, 88.8% at the end of a small word group and 97 to 99% at the end of a phrase or line, while children's songs average 77%, and only the weakest fifth of them fall below about two in three. So "67 in 100" is a fault, and a floor of nine in ten (higher at line ends) is a fair target. A stress turned backward at the start of a line, which spoken verse allows, was rejected by every singer asked, and an unstressed syllable on a strong beat is a worse fault than a stressed one off it; listeners understood sung words about 85% of the time when stress and beat agreed and 76% when they did not. In English, unlike Russian or Turkish, stress is carried by the beat and by note length, not by pitch, so "Mary" falling is the right direction; the fault is the size, because a sixth is about twice the usual fall of a whole spoken English phrase. On high notes for women and children, "ah", "ee" and "oo" stay clear well above the treble staff while "ay" and "oh" are lost by the E at its top, and the last note of a phrase is normally about one and a half to two times as long as the others.

## The rules

### Stress and the beat

| # | Rule, as code would check it | Evidence | Strength |
|---|---|---|---|
| S1 | The primary stress of every word of two or more syllables falls on a stronger beat than its neighbouring syllables; count it per line | Stress and metric position strongly linked (679 pop lead sheets, p < .0001; "Relationships Between Lyrics and Melody in Popular Music", ISMIR 2009); compound nouns put their first syllable on the stronger beat about 90% of the time in two repertoires ("Linguistic Prosody and Musical Meter in Song", Journal of Memory and Language 31, 1992) | Established |
| S2 | Floor: at least 90% of such stresses on strong beats per song; at least 95% at line and phrase ends; flag any line below 75% | Matched stresses 88.8% at clitic-group ends, 97.0% and 96.1% at phonological-phrase ends, 98.9% at intonational-phrase ends (670 folk lines, 10 speakers; "The Role of Phonological Phrasing in Sung and Chanted Verse", The Linguistic Review 13, 1996; percentages from its counts); English children's songs average 77%, about a fifth at 90% or more, 18% below 65% (50 songs, arXiv 2301.02732); the cut-offs are ours | One corpus each; floor is inference |
| S3 | No stress inversion at the start of a line; leave the first beat empty instead | The one line-initial inversion in the folk originals was rejected by all 10 consultants; inverting at the start is "almost always a poor choice" in sung verse; 10.9% of settings leave the first position empty (same 1996 paper) | One study |
| S4 | An unstressed syllable on a strong beat costs more than a stressed syllable on a weak beat; weight the first fault higher | Constraint ranking: no unstressed syllable on a strong beat above no stressed syllable on a weak beat ("Textsetting as Constraint Conflict", 2005); a weak syllable on a strong beat wiped out the brain's beat-tracking response (16 listeners, "EEG Correlates of Song Prosody…", Frontiers in Psychology 2, 2011) | Theory plus one study |
| S5 | Leave one-syllable function words (the, of, and, to, a) out of the count; they may take a strong beat; an adjective after "the" usually does | Function words treated as unstressed in the corpus studies (59% and 31% of syllables or tokens in two corpora); after "the" the adjective took the beat 73% of the time (1992 paper); clitic groups are matched more loosely (11% mismatched) | One corpus each |
| S6 | Hold a word's stress strictest inside the word: never set a two-syllable word against its stress ("BE-lieve" for "be-LIEVE") | Matching significantly stricter inside a word than across words (p < .0001, 1996 paper, figure only) | One study |
| S7 | Allow anticipation of a stressed syllable onto the weak eighth before a strong beat only in pop and rock styles, not in hymn forms | 22.8% of stressed syllables anticipated in 80 rock songs; 0 of 602 in ten 19th-century songs ("Anticipatory Syncopation in Rock: A Corpus Study", Music Perception 36(4), 2019) | One study |
| S8 | In 3/4 count beat 1 as strong; in 6/8 count eighths 1 and 4 | No study tested which beats count in triple or compound metre | Inference |

Why it matters to the listener: words were recognised 84.7% of the time (183 of 216) when stress matched the metre and 75.5% (163 of 216) when it did not (27 listeners; "Music and Lyrics Interactions and their Influence on Recognition of Sung Words", Empirical Musicology Review 9(1), 2014); in a Dutch listening study, matched settings scored 0.79 and 0.71 against 0.17 and 0.00 for mismatched (135 listeners; a 2018 Leiden dissertation, ch. 7).

### Pitch and length within a word

| # | Rule | Evidence | Strength |
|---|---|---|---|
| P1 | Carry English stress by beat and length first; pitch is a weak bonus only | English stress aligned with the beat (1.518) and note length (0.776) but not pitch, while Russian (0.723) and Turkish (0.988) aligned with pitch (ICPL3 abstract); English stress not significantly on pitch peaks in children's songs (p = .04 against α = .01; GLOW 2019); melodic peaks more likely on stressed syllables in pop lead sheets (p < .0001, figure only; ISMIR 2009) | One study each, partly conflicting |
| P2 | The stressed syllable's note is not shorter than the word's unstressed syllables | 55% of primary-stress notes long and 55% of unstressed notes short, split at each song's mean (ISMIR 2009) | One study |
| P3 | **The within-word fall.** A fall from a stressed to an unstressed syllable inside one word: up to 5 semitones fine; 6 to 7 a mild flag; 8 or more (a sixth or wider) flagged, except onto a phrase-final cadence note | Read speech: the fall from the main accent peak to the final low averaged 4.78 semitones (SD 1.60) across a whole phrase, full range 14.24 (30 speakers; "Cross-language differences in fundamental frequency range: A comparison of English and German", JASA 131(3), 2012); average vowel-to-vowel step 2.2 semitones in English speech ("Comparing the rhythm and melody of speech and music…", JASA 119(5), 2006); cut-offs at about mean + 1 SD and + 2 SD are ours | Inference from speech data |
| P4 | A rise from a stressed to an unstressed syllable, putting the weak syllable on the word's peak, is a fault; worse if that weak syllable is also on a strong beat and long | "The more musical emphasis on a weak syllable... the more prosodically dissonant a moment will sound" ("Prosodic Dissonance", MTO 30(2), 2024); S4 | Theory plus inference |
| P5 | The last note of a phrase is about 1.5 to 2 times the mean length of the others | Phrase-final notes 1.58 times the mean against 0.93 for others (36,313 folk phrases; "The motor origins of human and avian song structure", PNAS 2011) | One large study |
| P6 | **Feminine endings** (stressed then unstressed syllable at a line end, as "MA-ry"): put the length on the stressed syllable on the strong beat; the unstressed final is no longer than it, unless it is the phrase-final note on a weaker beat | P2 and P5 in conflict; no data on feminine endings found | Inference |
| P7 | Apply S1, P2 and P3 most strictly to names | Context cannot repair a misheard name; the 10-point recognition loss when stress mismatches (above) | Inference |

### The singable syllable

| # | Rule | Evidence | Strength |
|---|---|---|---|
| Y1 | On notes at or above about E5 (659 Hz), sung by women or trebles, put "ah", "ee" or "oo" on the syllable; avoid "ay", "oh", "eh" and front-rounded vowels there; "ah" is safest across the range | Vowel recognition at 659 / 880 / 1,046 Hz: /a/ 90.5 / 81.0 / 68.3%; /i/ 88.9 / 82.5 / 95.2%; /u/ 69.8 / 87.3 / 69.8%; /e/ 47.6 / 30.2 / 3.2%; /o/ 46.0 / 17.5 / 4.8% (chance 12.5%; 3 trained talkers, 21 listeners; "Vowel recognition at fundamental frequencies up to 1 kHz reveals point vowels as acoustic landmarks", JASA); older work holds that only /a/-like vowels survive near 1 kHz, so "ah" is the conservative choice | One study; older reports conflict on /i/ and /u/ |
| Y2 | On a held key word, prefer an ending in a voiceless consonant (t, s, k) or a liquid (l, r) over a voiced one (m, n, b, d, g) | Sung consonant errors: voiced 8.3% against voiceless 4.5% (no such gap in speech); 36 of about 42 deletions involved voiced consonants; most sung errors (294 of about 377) were consonants ("Comparison of Word Intelligibility in Spoken and Sung Phrases", Empirical Musicology Review 3(3), 2008) | One study |
| Y3 | Give a key word a clear consonant onset; a word starting with a vowel may be heard with an "h" | 11 of 24 word-initial insertions were /h/ (same paper) | One study |
| Y4 | Keep diphthong words and words of more than one syllable syllabic, not melismatic, in key positions; avoid archaic diction in key-word slots | Melisma trials 31.4% wrong; sung diphthongs more intelligible than single vowels and archaic language less intelligible than everyday language (2014 study, via a 2014 survey paper); vector 24 | One study |

## For the two named faults

- **"Stressed syllables on a beat only 67 in 100":** S2's floor (90%, 95% at line ends) with S5's exclusions; S3 at line starts; S4's weighting. A song at 67% sits with the weakest fifth of children's songs.
- **"Mary falls a sixth":** P3 flags it (8 or more semitones inside a word); P1 says the direction is right for English; P6 says to put the length on "MA" on the strong beat; P7 makes the check strict because it is a name. A step or third down ("MA-ry" falling 1 to 4 semitones) sits inside the spoken range.

## Suggestions to the maintainer

- **RV36.1 Code S1, S2, S3 and S4 into the mouth tests and the judge,** with S5's function-word exclusion and S8's strong beats for 3/4 and 6/8.
- **RV36.2 Code P3 as a check on every word of two or more syllables,** with the cadence exception, and P4 as a fault.
- **RV36.3 Code P2 and P6 together for line-final two-syllable words.**
- **RV36.4 Add Y1 as a check on the design's peak note** when the singers are women or trebles; it joins vector 30's R10 (peak on the key word).
- **RV36.5 Count S2's rates and P3's within-word falls on the Open Hymnal and OpenScore Lieder (vector 19) before fixing thresholds;** none of these figures comes from 3/4, 6/8 or hymns.

## Gaps

- Not read: "Stress-meter alignment in French vocal music" (JASA 2013) figures; a 2022 study of syllable weight and duration in 2,371 popular songs (abstract only); the Leiden dissertation in full; Halle and Lerdahl 1993; Kiparsky directly; an open copy of a phonetics paper on English pitch peaks (bot check, skipped); Pattison's and other craft pages on names and unstressed syllables (a fetch needed approval and was skipped, and later fetches were not attempted); "Catching the lyrics" (no open copy); Hollien 2000 and the 2006 classical-singing intelligibility study (secondary summaries only).
- Not found: any count of within-word intervals or of within-word falls of a sixth or more in a song or hymn corpus; any rating study of within-word pitch contour against speech in English; any data on feminine endings or names in song; any measured stress-beat rate in 3/4, 6/8 or hymns.
- A correction to this vector's own brief: vector 10 does not attribute "about 89%" to the 2009 pop study; vectors 4 and 10 cite the 1996 folk figures correctly, and the README's one-line summary has been tightened.
- Every web source was read through a summarising tool; check against the originals before any figure enters a rule. No Hymnary.org or TheSession data, and no audio of copyrighted songs, were used. Notes (outside the repository): `/home/claude/research_notes/Words on notes/` (`stress_and_metre.md`, `pitch_within_words.md`, `craft_and_vowels.md`).
