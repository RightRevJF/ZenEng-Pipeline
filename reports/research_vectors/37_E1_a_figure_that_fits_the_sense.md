# Research vector 37 (maintainer's E1): an accompaniment figure that fits the song's sense

29 November 2026. Directed by the maintainer's post headed 13:35 ET on `luthier-v8-stage1`: "What makes an accompaniment figure fit a song's sense (the walking figure, the bare verse): rules for choosing a figure from tempo, metre and the design's aim, not from a style." Research only: no song analysed, nothing in the engine touched. Builds on vectors 21 (emotion from the notes), 26 (tempo by metre), 27 and 34 (parts with jobs). Items are numbered RV37.k. Each rule is marked **established**, **one study**, **teaching** or **inference**.

## For Jason

No experiment has ever varied an accompaniment figure on its own (held chords against broken chords against a walking bass) and asked how the song felt, so the choice has to run through the things that are measured: how many notes go by each second sets how stirred a song feels, major or minor sets bright or dark, and the felt speed of a song follows how busy its notes are more than the beat itself. That gives a simple order for choosing: find the beat people will feel at the marked tempo, set how many accompaniment notes go to each beat from the aim (few for tender, sad, peaceful or solemn, more for joyful, hopeful or driving), keep the figure quieter when the tune is busy, and only then choose its shape. The old stock figures still carry meaning as teaching: a bass stepping down from the home note to the fifth is a lament in minor, a falling half step is a sigh, a rocking 6/8 is pastoral and tender, slow weight on the first beat of a 3/4 bar is solemn. Schubert's spinning-wheel song shows how a figure should behave across a song: it keeps its pattern while the harmony moves, stops dead at the word that breaks the singer, and starts again hesitantly. A bare verse, the voice nearly alone, kept a sad song sad in the one study that tried it without losing its weight.

## Choosing a figure: the order

### Step 1. The felt beat

| # | Rule | Evidence | Strength |
|---|---|---|---|
| B1 | The felt beat is the metrical level whose interval lies between about 500 and 1,500 ms, preferring the one nearest 600 ms | "Tactus ≠ Tempo…" (Empirical Musicology Review 6(1), 2011): 300 ms "too fast to be heard as the beat", about 600 ms most salient; vector 26 | Teaching plus vector 26 |
| B2 | 3/4: above about ♩ = 120 the bar becomes the felt beat; at ♩ = 60 to 100 the quarter is the beat. 6/8: with eighths at about 120 a minute or slower it is felt in six; otherwise in two (dotted quarters) | Applying B1; vector 26 RV26.3 and RV26.4 | Inference |

### Step 2. How many figure notes to a beat

| # | Rule | Evidence | Strength |
|---|---|---|---|
| N1 | Hard limit: no more than (felt-beat interval in ms ÷ 100) figure notes to a beat | Subdivisions need more than about 100 ms (2011 paper above) | Teaching |
| N2 | Soft limit: where every figure note should be heard on its own, keep them at least 200 to 250 ms apart (up to 4 a beat at 60, 2 at 120, 1 at 180) | Notes heard independently only down to about 200 to 250 ms (cited in "A filled duration illusion in music…", Advances in Cognitive Psychology 5, 2010) | Teaching |
| N3 | Set the figure's notes per beat from the aim: tender, sad, peaceful, solemn: one or fewer (held, or a slow broken chord); bittersweet: as tender; hope: rising across the section; joyful, driving: two or more within N2 | Arousal follows attack rate, about 63 to 66% of arousal from the score in Bach (vector 21); peaceful depends on tempo (15% unique variance), dynamics (14%) and timbre (13%), mode only 5%; sad on mode (54%) and tempo (21%) ("Emotional expression in music: contribution, linearity, and additivity of primary musical cues", Frontiers in Psychology 4, 2013) | One study each; the bands are inference |
| N4 | To make a song calmer, lower the figure's note rate, not only the tempo mark | Busier patterns were judged faster (F(1,23) = 237.04), and when beat rate and note rate conflicted, judgements followed the note rate (2011 paper); a subdivided beat had to be 2.6% shorter to sound equal in tempo, and pianists sped up 5 to 7% at subdivided variations (24 of 28 and 29 of 31 recordings) (2010 paper) | One study each |
| N5 | When the melody has two or more notes to a beat, the figure has one or fewer and places its notes in the melody's gaps | No study tests this; follows from N4 and vector 34's V1 and V3 | Inference |

### Step 3. The figure's shape, by aim and metre

| Aim | Default shape | Metre notes | Basis | Strength |
|---|---|---|---|---|
| Tender | Voice in front; `held_chord` or a slow broken chord, legato, upper register | 6/8: a rocking figure (pastorale, siciliana) | Pastorale "a dance piece of a rustic simplicity and tenderness" (Koch, in The Sense of Music: Semiotic Essays); higher register raised peaceful ratings (β .15; 2013 study) | Teaching plus one study |
| Peaceful | `pad` or a slow rocking figure, at most one attack a beat, a pedal | Major, about 54 to 100 MM (vector 21) | Vector 21 | One study |
| Sad | Low attack rate; `held_chord`; in minor, a lament bass stepping down from the tonic to the dominant (chromatic for a stronger effect), placed mid-verse; falling half-step sighs in an inner voice | Any metre | Lament defined by a stepwise fall from tonic to dominant in minor, a major reading "far-fetched", harmonies "intrinsically sequential" ("Topics and Formal Functions: The Case of the Lament", Oxford Handbook of Topic Theory); a falling minor second "has represented a lament since the sixteenth century" (The Sense of Music) | Teaching |
| Solemn | Steady chords on the beat (`chord_on_beats`), weight on the downbeat | 3/4: slow, sarabande-like stress on beat 1 | Sarabande tied to "serious characters" with dignity (Sulzer, via the Oxford Handbook's introduction) | Teaching |
| Bittersweet | The tender texture with mixed harmony, or deliberate cue conflict (vector 21) | | Vector 21 | One study plus inference |
| Awe | Parts added gradually (`build`); in 6/8, horn-call fifths and thirds | | Intensity "climbed steadily" as orchestral parts were added (vector 34); horn calls evoke woodland, mystery, romance (The Sense of Music) | One study plus teaching |
| Hope | Density and register rising through the section | | Vectors 27 and 34 | Inference |
| Joyful | Higher attack rate, detached notes, upper register | | Higher register raised happy ratings (β .18); valence rose with tempo (−0.29 slow, 0.24 moderate, 0.52 fast; Brazilian Journal of Medical and Biological Research, 2011) | One study each |
| Driving | An ostinato pulse in the figure; in duple metre, march-like dotted figures | | March: duple, uniform pace, dotted rhythms; orderly rather than violent (The Sense of Music) | Teaching |

### Step 4. The walking figure

| # | Rule | Evidence | Strength |
|---|---|---|---|
| W1 | One note a beat; the root on beat 1; stepwise diatonic or chromatic motion between chord tones; the last beat before a chord change approaches the next root by a semitone or step | Walking-bass pedagogy ("Walking Bass Lines", The Jazz Piano Site) | Teaching |
| W2 | In 3/4: root, then a step or chord tone, then the approach; where the beat is too fast for N2, walk at the bar | Applying W1 with B2 and N2 | Inference |
| W3 | Choose a walking figure when the text names going, journeying or steady motion, or for a moderate, unhurried aim; not for tender, sad or solemn lines | Word-painting rule (F3 below) and N3 | Inference |

## The bare verse and changing the figure

| # | Rule | Evidence | Strength |
|---|---|---|---|
| F1 | A bare verse (voice alone, or one held chord a bar) suits a sad or tender verse; it keeps the song's downbeat feeling without losing weight | More music meant less "feeling downbeat" (F = 47.76, R² .42) and more "feeling upbeat" (R² .43), while emotional load did not differ between a cappella and the complete song (271 pupils plus 24 adults, 4 songs; "Singing and Accompaniment Support the Processing of Song Lyrics and Change the Lyrics' Meaning", Empirical Musicology Review 15(1-2), 2020) | One study |
| F2 | Separate rhythmic activity from held harmony: a busy figure lifts the mood; held, thick harmony may deepen sadness | A harmonised texture is reported as sadder than a bare melody (a 2005 Motivation and Emotion study, second-hand), in apparent conflict with F1; this split reconciles them | Inference on conflicting studies |
| F3 | Word-painting only when the text names a continuous motion or sound; make the figure an analogy for the motion, not an imitation; keep its pattern through the song and change the harmony, not the figure | The spinning-wheel figure is a "musical analogy" whose "rhythm is quite different" from the wheel; it changes key and pitch but never its pattern ("Schubert's Lieder: Settings of Goethe's poems", OpenLearn 4.3.1) | Teaching |
| F4 | Change the figure only at a section or line boundary, never mid-line; within one aim keep the figure and change harmony or register; for a new speaker or stance keep the rhythm and change the shape; when the aim changes, change the figure type | Erlkönig's changing speakers keep the triplet basis while the figuration changes; one verse becomes "flowing major arpeggios" (Wikipedia, on the song); the hierarchy is ours | Teaching plus inference |
| F5 | At the breaking word (the design's turn or summit), stop the figure, then restart it softer and hesitant; once in a song at most | The spinning figure "stops abruptly" at the kiss and restarts quietly and hesitantly (OpenLearn); vector 33's total silence once | Teaching |
| F6 | A final line may close over a held chord or the voice alone; once | Erlkönig's closing recitative without piano "draws attention to the dramatic text" | Teaching |
| F7 | In congregational hymns: keep the harmony and pedal line unchanged until the last stanza; quiet stanzas on soft stops; word-painting "only… rarely, since a hymn is first of all the voice of the congregation"; at most one specially treated stanza plus the last | Organ master-class summary (Virgil Fox, via a secondary write-up); "Let the Organ Sing!" (Reformed Worship); vector 27 | Teaching |

Two codable descriptions for any figure, from an accompaniment-generation system: **rhythm density** (share of sixteenth-note grid steps with an onset) and **voice number** (average notes sounding together), each banded low, medium or high ("AccoMontage: Accompaniment Arrangement via Phrase Selection and Style Transfer", 857 POP909 songs, 4/4 and 2/4 only).

## Suggestions to the maintainer

- **RV37.1 Choose the figure by a fixed function: felt beat (B1, B2), then notes per beat (N1 to N3), then the melody check (N5), then the shape (Step 3), then the word check (F3, W3).** Record each choice in the design so the judge can read it.
- **RV37.2 Print each figure's rhythm density and voice number in the record,** banded low, medium, high, and check them against the aim's band (N3).
- **RV37.3 Code F4 and F5 as the rules for changing the figure;** F5 joins vector 33's once-per-song limit.
- **RV37.4 Use F1 for the bare verse in sad or tender sections,** and F7 for hymn forms.
- **RV37.5 Count before fixing bands:** OpenScore Lieder (CC0) has piano parts with tempo marks and modes; count notes per beat in the accompaniment against tempo, metre and mode, and how often the figure changes at section boundaries against mid-section. No published count exists.
- **RV37.6 Keep topic shapes (Step 3) as teaching defaults, not gates;** no listener study measured their recognition.

## Gaps

- Not found: any experiment varying accompaniment figure alone and measuring emotion; recognition rates for classical topics; any study of accompaniment holding back under a busy melody; numeric slow and fast switch points for 3/4 or 6/8 figures; counts of Alberti, block, broken or repeated-chord textures (the Mozart texture dataset counts layers only: one-voice melody 24.9% of layers, melody over a one-voice figure 7.3% of labels, harmonic layer in 84.4% of slow-movement labels against 58.2%); walking-bass step shares; craft counts for barcarolle, 12/8 gospel or hymn figures; primary film-scoring sources mapping feelings to figures.
- Not read: Ratner and Hatten directly; most of the Oxford Handbook beyond the introduction and the lament chapter; the 2005 harmonisation study (second-hand only); the 2020 study's condition means; one music-theory textbook page (permission timed out, skipped); Drake, Gros and Penel; Boltz.
- Every web source was read through a summarising tool; check against the originals before any figure enters a rule. No Hymnary.org, TheSession or McBride et al. data, and no audio of copyrighted songs, were used. Notes (outside the repository): `/home/claude/research_notes/A figure that fits the sense/` (`topics_and_emotion.md`, `rate_tempo_metre.md`, `sparse_and_change.md`).
