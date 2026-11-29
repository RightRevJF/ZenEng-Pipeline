# Research vector 28: the test plan updated with vectors 19 to 27

29 November 2026. A plan only: no song analysed, no data joined, no engine change, no new reading. Sources: reports 19 to 27 in `reports/research_vectors/`, folded into the plan of `17_test_plan.md` the way that plan folded vectors 1 to 16. Nothing here is MEASURED; quoted figures keep their reports' labels; groupings, order and pass levels are OUR INFERENCE. Read with `17_test_plan.md`: this report adds to it and names what it replaces; it does not repeat it.

## 1. For Jason

The nine reports since the first plan added ninety small checks, and most of them fit the fourteen groups already set; four new groups are needed: tempo, breath and how fast the notes and words go; the emotional aim of a song read from its notes; how later verses are set so they stay alive; and the four-part writing, with a first choice of whether a song's parts are meant for the congregation or for the keyboard and choir. The biggest change is that the test of strong words on strong beats in waltz and 6/8 time can now be run, on free art songs and the Open Hymnal, instead of waiting. The hymn survival test can also begin without asking anyone's permission, using Sacred Harp. The first steps of the work stay the same, and the cheapest new checks (how many notes a second, how long each phrase lasts on one breath) slot in early because they are simple arithmetic on the engine's own songs.

## 2. Method items added

| # | Method item | From | Cost |
|---|---|---|---|
| M10 | Compare equal-sized sets; report bootstrap intervals for every distance or overlap measure; set a minimum set size (two random sets of 100 pieces scored 11.14 apart on one distance, of 1,000 scored 0.28) | RV23.7 | **Cheap.** Arithmetic in each PREDICTION file |
| M11 | Reimplement the nine variability features from "On the evaluation of generative models in music" rather than reuse its unlicensed code, and use them only as an index of variability, never a quality rank | RV23.8 | Low |
| M12 | In every PREDICTION file, name the creativity component each test speaks to (Domain Competence, Value, Originality, Variety) and mark process components (Intention, Independence) as not judgeable from the notes; score typicality and novelty separately | RV23.9 | **Cheap.** Text only |
| M13 | A check study, with its own PREDICTION file, of a text-to-pitch predictor (Kokoro-82M's `F0_pred`, Apache 2.0 code) against human-labelled speech, before RV10.1 or RV10.2 is revived; agreement needed is stated first (for example, per-syllable rise-or-fall agreement at least AuToBI's 73.5%) | RV19.7 | Medium; needs a labelled speech set |

Standing cautions added (no data; written into every scoring PREDICTION file):

- Valence from mode or consonance is scored only within a named tradition; arousal (attack rate) may be scored for any (RV21.2).
- No claim of song function from the notes beyond dance against lullaby, and no "sounds sacred" score (RV21.10).
- Awe, solemnity, transcendence and hope are recorded as aims but never claimed as met (RV21.7).
- A "close to real songs" score is never reported without the Bundle K originality check beside it (RV23.6).
- Claims that a verse-variation plan keeps a congregation singing stay labelled THEORY (RV27.10).
- One Western-tonal expectation model may stand for the whole congregation; children's material keeps a plain tonic–dominant frame (RV20.9).

## 3. Where RV19.1 to RV27.10 go in the existing bundles

| Bundle | Items added | What they add |
|---|---|---|
| C: closure, phrase ends and rests | RV23.3, RV23.4 (rest rate) | Tonic by position (phrase end, section end, elsewhere) and the difference between them; rest rate against real hymns |
| D: section contrast and arc | RV27.6, RV27.7 | For songs with a bridge, where the lowest and fullest points fall (reference: about 62% and 80% from 118 pop songs, not a target); measure the build by active parts, note density and register, not written dynamics |
| E: rhythm and stress in 3/4 and 6/8 | RV19.1, RV19.2, RV19.3, RV23.5 | **RV4.4 is no longer deferred.** Run it on OpenScore Lieder (CC0; English 3/4 about 61 to 73, 6/8 about 35 to 45) plus the Open Hymnal, with CMU dictionary stress; MTC (Dutch, research only, stress coded per note) as a cross-check; vocal part only, single-metre songs only; add downbeat salience and metric-weight entropy by 3/4 and 6/8 position |
| F: melody against chord | RV24.7 | Non-chord tones in the melody by kind, against the project's own licensed hymn counts (outside figures: about one fifth in Brazilian pop; suspensions in 3.24% of Bach slices) |
| G: repetition and self-teaching | RV20.5, RV20.6, RV20.7, RV23.1, RV23.2, RV23.4 (rhythm patterns) | Identity carriers (distinctness of the first six notes; long downbeat phrase-end notes; rise-then-fall opening); notes until tonic and dominant are stated; one rare motive as a soft weight; bar-to-bar similarity at lags 1, 2, 3, 4, 6, 8, 12 bars; share of new material and of immediate phrase repeats; distinct rhythm patterns per song |
| H: texture, bass and accompaniment | RV19.8, RV25.6 | SLMS on Lakh allowed for research counts on RV6.5 to RV6.8 only (no licence file; ask its authors); bass written first, stepwise at cadences, root on strong beats |
| J: congregational survival | RV19.4, RV19.5, RV19.6, RV19.9, RV22.5, RV22.6, RV22.7, RV22.8 | **A first survival test needs no permission:** Sacred Harp, outcome from the CC BY 2002 convention counts and "dropped from the 2025 book", joined on song number to the edjw index, notes encoded from public-domain printings only. Texts per tune used only within a metre, with tune age and first printing controlled (refines RV11.7). Count metre shares and texts per tune from a public-domain English Hymnal or Hymns Ancient & Modern index. EBBA (CC BY-NC 4.0) and the Song ci counts (MIT; melodies lost) as research-only and shape-only references. Count CCEL Hymnary's tunes. Writing to fasola.org and edjw is Jason's call |
| K: originality and copying | RV23.6 | Pairing rule above, written into the bundle |
| L: form planning | RV22.9, RV24.5, RV27.8 | Writing default for new words to old tunes (common metres, old tunes already carrying several texts); leave room for ornament rather than writing it in; time to the first sung note for the recorded form only |
| M: words on notes | RV22.1, RV22.2 | Three text-setting counts beside the stress floor (empty strong-beat runs, crammed syllables, phrase ends on line ends), reported per stanza, not only stanza 1 |
| N: the style model and surprise | RV20.1, RV20.2, RV20.3, RV20.10 | Surprise scored with its context's uncertainty (the two high-pleasure cells), tested on songs that lasted against matched songs that did not; familiarity by chord bigrams and trigrams; stock-loop counts as description only; triple-metre expectations by beat position from the project's own counts |

## 4. Four new bundles

### Bundle O: tempo, breath and the singable surface

Purpose: check that a song can be sung by an untrained congregation at its marked tempo. Mostly arithmetic on engine output; the Open Hymnal and OpenScore Lieder give real baselines.

- Pitch-changing notes per second at the marked tempo; share above two per second (RV24.1)
- Flags for upward sixths and octaves (sung flat) and runs of repeated notes (sung sharp) (RV24.2)
- Share of phrases of equal length; share of beats with more than one melody note (RV24.3)
- Notes per syllable by style, against a working band of about 1.0 to 1.1 for metred accompanied hymns; two-note groups on strong beats and words of more than one syllable (RV24.4). The songwriting session reports 1.040 to 1.115 in recent records
- Shared-pitch supports: melody doubled in the accompaniment, no long unaccompanied stretch (RV24.6)
- Tempo marked at the slow end of each style's band; expect the room to speed up (RV24.9, RV26.5)
- Notes per syllable and non-chord tones counted on the Open Hymnal and OpenScore Lieder before any threshold (RV24.10)
- Per-phrase seconds and syllables per second at the marked tempo; flags at about 7 to 8 s and about 2.5 syllables a second, hard at 3 (RV26.1)
- Breath point suggested before a slower tempo (RV26.2)
- 6/8 dotted quarter working band about 80 to 100, below about 60 likely felt in six; 3/4 quarter about 88 to 120 in three, about 160 and above in one; the intended felt level recorded in the design (RV26.3, RV26.4)
- Tempo kept steady unless the design says otherwise (RV26.6)
- *Count only:* age note for tempo (RV26.7); the engine's 3/4, 6/8 and 4/4 balance against one worship chart's 25% in 6/8 (RV26.8)
- Plain quarter-eighth preferred where a 6/8 long-short pattern is meant to be reproduced by a congregation (RV26.9)

Data: engine output; Open Hymnal (public domain); OpenScore Lieder (CC0). No congregational tempo or phrase measurements exist, so every threshold is provisional. K about 8.

### Bundle P: the emotional aim, described from the notes

Purpose: describe each song's arousal and valence from its notes and check the description against the new `aim` field in the design file (proposed by the songwriting session, 29 November 10:53 ET).

- Arousal as attack rate in real seconds; valence as mode, within a named tradition (RV21.1, RV21.2)
- A per-emotion weighted sum of written cues (mode, tempo, register, written dynamics, slurs against staccato), as a description, never a gate (RV21.3)
- Tender against sad told by mode (RV21.4); peace band: major, about 54 to 100 MM, pedal or steady figure (RV21.5)
- Deliberate cue conflict recorded for bittersweet aims (RV21.6); mood mismatch between words and tune flagged, never penalised (RV22.3)
- *Check:* near-universals (clear tonal centre; mostly unison, second and minor third steps; 1:1, 2:1, 3:1 durations) as sanity checks, no credit (RV21.8)
- Lullaby and children's forms reward narrow, smooth pitch movement (RV21.9), with vector 18's narrower range

Data: engine output with its `aim` field. Weights from the published factorial study (200 versions of four tunes; metre, harmony and contour never varied), so every weight is provisional. K about 4.

### Bundle Q: stanzas and the last verse

Purpose: describe, for each strophic song, how the setting changes across stanzas while the tune stays fixed.

- One tune for all stanzas (RV22.4); any reharmonised chord still contains the melody note it sits under (RV20.8, RV27.4)
- Per-stanza record: texture (unison or parts, accompanied or not), share of bass notes and of chords changed from stanza 1, any added line (RV27.1)
- A rationed plan: plain stanzas, one thinner verse, the fullest last verse, recorded in the design (RV27.2)
- Descant checks: above the melody, within an octave of it, peak no higher than about A-flat5, one or two high notes, no consecutive fifths or octaves with melody or bass; only in the last or second-to-last verse (RV27.3)
- Last-verse reharmonisation: bass changed first, melody note for note, return to the original cadence (RV27.4)
- Which stanza carries the most added material (RV27.5)
- Accompaniment figures of about 2 bars not repeated exactly for many bars (RV27.9)

Data: engine output; descant and last-verse rules are practitioner THEORY; no congregational measurement. K about 3; most items are *count only*.

### Bundle R: four-part writing and the parts setting

Purpose: decide whether a song's parts are for the congregation or for keyboard and choir, then judge the four-part writing against measured practice.

- *First:* a per-song parts setting, unison congregation with keyboard harmony or congregation in parts (RV25.1). Inner-part singability items apply only to the second
- Outer-voice parallel fifths and octaves as a gate; inner-voice parallels as a flag with a non-zero baseline, counted apart from fermata and passing-note cases (RV25.2)
- Exposed octaves reported only (RV25.3)
- Smoothness: semitones moved per voice per chord change, melody weighted most, against Bach (about 1.49) and the Open Hymnal (RV25.4)
- Doubling: do not double tendency tones; prefer doubling the bass in root position and second inversion (RV25.5)
- Inner parts either shadow the tune or are tunes of their own; filler flagged (RV25.7)
- The tune audible for men: soprano melody with tenor doubling at times, or the melody doubled in the accompaniment (RV25.8)
- Parallel-motion rules tradition-specific (RV25.9)
- *Count only:* harmonic rhythm and cadence types in licensed hymn data by metre (RV25.10); harmonic function against the Sacred Harp model (RV20.4)

Data: Bach chorales in music21 (BSD-3 code, encodings' terms unchecked); Open Hymnal (SATB, public domain). K about 6.

## 5. Order of work, updated

| Step | Work | Why here |
|---|---|---|
| 1 | M1 to M4, then M10 and M12 | Cheapest, no data; M10 and M12 are text and arithmetic |
| 2 | Bundle A | Unchanged: the known fault, data in hand |
| 3 | Bundle B, then Bundle O | O is arithmetic on engine output plus the Open Hymnal, like B |
| 4 | Bundle E, now with OpenScore Lieder | RV4.4 is runnable on CC0 and public-domain data; still underpowered in 12/8 |
| 5 | Bundle R's parts setting (text), then Bundle D | The setting is one field and decides how R and Q are read |
| 6 | Bundle K | Unchanged |
| 7 | M5 to M9 and M11, then Bundle N | N now includes the surprise-with-uncertainty test |
| 8 | Bundles C, F, G | G gains the bar-lag and new-material counts |
| 9 | Bundles R, Q, P | R after the parts setting is used; P after the `aim` field is in the design file |
| 10 | Bundles L, M, H, I | Unchanged; M gains the three text-setting counts |
| 11 | Bundle J | Sacred Harp can start without permission; the rest as before |
| — | M13 | Only if RV10.1 or RV10.2 is wanted |

## 6. Deferred list, updated

Lifted or narrowed from `17_test_plan.md` section 5:

- RV4.4 for 6/8: no longer "probably inconclusive on 6 lyric settings"; about 35 to 51 English 6/8 songs now exist in CC0 and public-domain data (vector 19).
- RV11.6, RV11.7, RV11.9: a Sacred Harp start needs no permission; Genevan still needs encoding by hand; HTI and Hymnary still need permission.
- RV6.5 to RV6.8: research counts allowed on SLMS; still not for a paid Luthier.
- RV10.1, RV10.2: now wait on M13, not on a tool's existence.

Added:

- RV23.10: listening-panel design rules are for panels run by others only; nothing involves Jason rating audio.
- RV26.10: where the beat is felt in 6/8 and 3/4 by tempo needs a tapping or singing study run by others; it is the largest gap vector 26 found.
- RV22.10: no measurable form of tune–text climax alignment exists.
- RV24.8: a lined or call-and-response form, if ever wanted, follows the measured lined-hymn profile; it is a possible separate form, like the children's and lullaby forms.

Corrections carried: vector 24's "uniform 10 s phrases" in the heart-rate study is unconfirmed (vector 26); vector 1's Jazz Transformer figure was rechecked and stands (vector 23).

## 7. Data added since the first plan

| Set | Licence and use | Note |
|---|---|---|
| OpenScore Lieder (English) | CC0; paid app yes | 335 English songs with lyrics under every voice note; 3/4 61 to 73, 6/8 35 to 45, 12/8 1 to 2 |
| Meertens Tune Collections | CC BY-NC-SA 3.0; research only | Word stress and beat strength per note; 1,857 single-metre 6/8 songs with lyrics |
| CMU Pronouncing Dictionary | "completely unrestricted" | Stress source |
| edjw Sacred Harp index | No licence file; ask | 1991: 554 songs, 3/4 41, 6/8 27, 407 dated 1930 or earlier |
| 2002 Sacred Harp convention counts | CC BY 1.0 | About 557 rows; the only open Sacred Harp outcome table found |
| CCEL Hymnary | "free to use in any manner" | Tune count and formats not yet checked |
| EBBA | CC BY-NC 4.0; research only | Ballads per tune title, copies not de-duplicated |
| chinese-poetry Song ci | MIT | 21,050 poems under 1,421 tune names; melodies lost |
| SLMS on Lakh MIDI | No licence file; research counts only | 6,134 files, 5,148 with verse or chorus markers |
| PDMX | CC BY 4.0; no-conflict subset for a paid app | Multi-part scores; no sections |
| Kokoro-82M | Code Apache 2.0; weights stated Apache, phonemizer licence unchecked | For M13 |
| GregoBase corpus | CC0 data, MIT code | Chant; notes-per-syllable reference |
| Natural History of Song | Licence file not yet read | Function and near-universal figures |
| EMOPIA, VGMIDI | Data licences unconfirmed | Symbolic emotion labels; pop piano and game music |

## Index: where RV19 to RV27 went

RV19: RV19.1 to RV19.3 E; RV19.4 to RV19.6, RV19.9 J; RV19.7 M13; RV19.8 H; RV19.10 data table. RV20: RV20.1 to RV20.3, RV20.10 N; RV20.4 R; RV20.5 to RV20.7 G; RV20.8 Q; RV20.9 standing caution. RV21: RV21.1, RV21.3 to RV21.6, RV21.8, RV21.9 P; RV21.2, RV21.7, RV21.10 standing cautions. RV22: RV22.1, RV22.2 M; RV22.3 P; RV22.4 Q; RV22.5 to RV22.8 J; RV22.9 L; RV22.10 deferred. RV23: RV23.1, RV23.2, RV23.4 (rhythm patterns) G; RV23.3, RV23.4 (rests) C; RV23.5 E; RV23.6 K and standing caution; RV23.7 to RV23.9 M10 to M12; RV23.10 deferred. RV24: RV24.1 to RV24.4, RV24.6, RV24.9, RV24.10 O; RV24.5 L; RV24.7 F; RV24.8 deferred. RV25: R, except RV25.6 (H and R). RV26: RV26.1 to RV26.9 O; RV26.10 deferred. RV27: RV27.1 to RV27.5, RV27.9 Q; RV27.6, RV27.7 D; RV27.8 L; RV27.10 standing caution.
