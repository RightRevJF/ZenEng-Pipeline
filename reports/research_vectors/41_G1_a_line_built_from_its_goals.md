# Research vector 41 (maintainer's G1): a line built from its goals

29 November 2026. Directed by the maintainer's post headed 14:05 ET on `luthier-v8-stage1`. The task, verbatim: "a line built from its goals. Theories and tested models in which a melody is a few structural notes joined by passing and neighbour notes … I want: how to choose the structural notes of a line from its chords and its words, and the rules for filling between them, with numbers where they exist." It serves 749.301 (anchor notes first, then filled by step).

Research plus one desk count: the 15 lines of song 32 that exist as data (`songs/p32/song32_notes.json`), against V2's same lines (`third_reading.song.json`). Nothing in the engine was touched. Builds on vectors 30 (D1: peak and shape rules), 31 (the cell), 36 (words on notes) and 39 (the last note). Items are numbered RV41.k. Strength marks: **established**, **one study**, **teaching**, **our count**, **inference**.

## For Jason

The best evidence comes in two parts.

**The skeleton.** In a study of about 2,900 melodies, a generator that picked its main notes first by rhythm (strong beats, long notes on strong beats) and only then chose their pitches by key beat every other method tried, though it still fell short of human tunes. Music theory's rules for which note in a group is the "head" point the same way: strong beat first, then consonance with the chord, then position. A cadenced phrase has about four or five such notes.

**The fill.** An unsettled note is heard as a decoration only if a settled note a step away follows it, usually at once. Listeners mark a line down more the longer it leaves a note hanging. Lines also have momentum. After a step, folk tunes go on in the same direction 71% of the time and hymn tunes 63%, but chart pop only 43 to 48%. That last figure is the difference between a line that walks somewhere and one that wanders.

On the 15 lines of your Gardener that exist as data, the original goes on after a step 64% of the time, in the hymn and folk band. The engine's V2 goes on only 50% of the time, in the pop band. V2 also has 15 leaps of a fourth or more against the original's 9, and over half of V2's sit mid-line, while two-thirds of the original's sit at a line's edge. So the maintainer's eye and these counts agree.

## The procedure

A line is built in four steps. Each rule says how code would check it.

### Step 1. Where the anchors go (from metre and words)

| # | Rule | Evidence | Strength |
|---|---|---|---|
| A1 | Anchors fall on the line's strong beats (6/8: beats 1 and 4; 3/4: beat 1; 4/4: beats 1 and 3) and on long notes that begin on a beat. Place anchors by rhythm first; choose their pitches second (Step 2) | WuYun (arXiv 2301.04488; Wikifonia, 2,921 pieces, 425,223 notes): the rhythm skeleton (strong beats, long notes on strong beats, held syncopations) rated 3.00 overall against 2.25 to 2.71 for five baselines, human melodies 3.57. Tonal-only and intersection skeletons rated worse. GTTM's first head rule (TSRPR1): prefer the metrically strongest event | One study plus teaching |
| A2 | Each anchor on a strong beat carries a stressed syllable wherever the words allow (vector 36's floor applies) | Stressed syllables take strong beats and longer notes: 55% of stressed-syllable notes long against 55% of unstressed short (679 lead sheets, Nichols et al., ISMIR 2009); stressed syllables average about 1.0 to 1.5 beats against 0.4 to 0.7 (Zuraw and Roca 2025, about 970 words); Hayes's folk-verse grammar matched consultants' settings 70.6% (364 lines). Setters break the match mostly to avoid long gaps between syllables | Established |
| A3 | A line has 3 to 5 anchors. Required anchors: the line's first strong beat, its last stressed syllable (the cadence anchor), any pinned note and the design's peak word. Fill to 3 to 5 with the remaining strong beats | GTTM PRPR6: a cadenced group reduces to a 4- or 5-event skeleton. Song 32's lines show 3 or 4 notes on dotted-quarter beats (our count) | Teaching plus our count |

### Step 2. The anchors' pitches (from chords and shape)

| # | Rule | Evidence | Strength |
|---|---|---|---|
| P1 | Every anchor is a chord tone of the chord sounding at its onset. Between two candidates, prefer the more stable: root, then third or fifth, then other chord tones | GTTM TSRPR2 (consonant, close to the local tonic); second species, where every downbeat is consonant; Kirlin and Jensen 2015 (SCHENKER41, 41 excerpts): chord-tone status, metrical strength and scale degree predict which notes are structural, at 63.6 to 89.9% edge accuracy against 21.7% chance. Jazz approaches land on chord tones 54%, 73% counting 6ths and 7ths (Weimar Jazz Database, 456 solos) | Established as teaching; one model |
| P2 | **Fillable gap.** Consecutive anchors with k notes between them are at most 2 × (k + 1) semitones apart, unless the design's shape asks for a leap there (Step 4) | Arithmetic from the passing-note definition: k passing notes give k + 1 steps of at most 2 semitones. In second species, with one passing note, the downbeat-to-downbeat interval "will always be a third" (Open Music Theory) | Inference from teaching |
| P3 | The anchors trace the design's shape: the peak anchor on the peak word, placed per vector 30 (R1 to R3, the shape thirds). The cadence anchor follows vector 39 (E1 on the song's last line; the refrain's open end where the design asks) | Vectors 30 and 39 | As there |
| P4 | Adjacent anchors move mostly by small amounts: 0 to 4 semitones, except into the peak | Song 32's anchor lines: F A B-flat F; A A D; A D A; D A B D (our count). A fourth or fifth between anchors occurs where the cell climbs (A to D) and is filled by step (A C D) | Our count, one song |

### Step 3. The fill (from the gap)

| # | Rule | Evidence | Strength |
|---|---|---|---|
| F1 | Choose the fill by the gap. Same pitch: a repeated note (recitation, vector 42) or a neighbour (out a step and back). Gap of 1 to 2: direct, or a lower or upper neighbour first. Gap of 3 to 4: one passing note, or a skip within the chord. Gap of 5 or more: two passing notes, or a chord skip then a step | Open Music Theory, embellishing tones and second species: passing (step, step, same direction); neighbour (step out, step back); the listed consonant fills between downbeats: passing tone, substitution, skipped passing tone, interval subdivision, change of register, delayed progression, consonant neighbour | Teaching |
| F2 | **Anchoring.** Every note that is not a chord tone is followed by a chord tone no more than 2 semitones away: the next note preferred, at most 3 notes later. No unresolved non-chord tone in a line's last beat | Bharucha's anchoring, tested by Povel and Jansen 2001: immediate resolution rated significantly better than none (F(4,76) = 24.09, p < .0001); unresolved tones rated worse the later they came (r = −.72, −.67, −.57) | One study, well measured |
| F3 | **Momentum.** After a step, the next move goes on in the same direction 60 to 75% of the time in hymn or folk style. Score it per line as a band; 40 to 50% marks a pop or wandering line | Chiu and Temperley 2024 (Music and Science): same-direction steps after steps 71% Essen, 67% classical themes, 63% Hymn Tune Index, 48% RS200, 43% Billboard; fitted inertia weight .51 folk against .02 Billboard. Song 32 original 64%, V2 50% (our count, below) | One large corpus study plus our count |
| F4 | Downward moves are a slight majority over the line (about 50 to 55%), and runs of falling steps outnumber runs of rising steps | Chiu and Temperley 2024, from their counts: two falling steps 1.25 to 2.4 times as common as two rising steps (our reading) | One study |
| F5 | Decorate the approach, not the arrival: figures go on the notes before an anchor and never on the cadence note itself | Ortiz's first way: begin and end the figure on the original note; Bovicelli: decorate the penultimate syllable; Rognoni: "Don't decorate the last note" (secondary summary) | Teaching |
| F6 | Approach an anchor from a step above more often than from below. In folk style, a third below then a step up (−3, +1) is the common under-approach, not a step below then a step up (−2, +1) | Jazz approaches descend 64% of the time (Weimar Jazz Database). Essen subsets (53 Irish, 217 German children's songs): −3 then +1 about 100 times as common as −2 then +1, while jazz has them about equal (Frieler 2019) | One corpus study |

### Step 4. Leaps

| # | Rule | Evidence | Strength |
|---|---|---|---|
| L1 | At most one leap of 5 semitones or more per line, outside lines the design marks as speech-like | Song 32: 9 such leaps in 15 lines, 3 of them in "Mary. And I said, Rabboni." (our count) | Our count, one song |
| L2 | **Leaps at the edges.** A leap of 5 or more goes into the line's first anchor (from a pickup), onto the line's last pitch (the cadence note), or across a comma. A leap mid-line, between two filled anchors, is flagged | Song 32: 6 of 9 leaps of 5 or more are a line's first move or land on its last pitch; one more crosses the comma before "and he was" (our count). V2 on the same 15 lines: 15 leaps, 8 mid-line. Folk endings: a leap down onto the final note in 13% of Essen songs (vector 39); fewer than 5% of phrases end with a leap of 7 or more (Aarden 2003) | Our count plus a corpus figure; inference as a rule |
| L3 | Recovery per vector 30 (R7, R8): after a leap, change direction; by step after 8 or more, or where the leap lands at the range's edge | Vectors 30 and 40 | Established for direction |

## Song 32 and V2, measured by these rules (our count)

Fifteen lines, the same in both, 106 moves each:

| Measure | Original | V2 |
|---|---|---|
| Same direction after a step (F3) | 0.64 (42 pairs) | 0.50 (32 pairs) |
| Changes of direction per move (repeats left out) | 0.50 | 0.60 |
| Leaps of 5 or more (L1) | 9 | 15 |
| Of those, at a line's start or landing on its last pitch (L2) | 6, plus 1 at a comma | 7 |

The original sits in the hymn band of F3; V2 sits in the pop band. This is one song, read for direction only. It is offered to the judging research window as a measure that may "see what I see by eye", not as a result.

## What the forces models add, and their limits

- **Margulis 2005** gives a full table, all set by intuition, not fitted: stability (root 6, third and fifth 5, other scale notes 4, chromatic 2) × proximity (36, 32, 25 … for 1, 2, 3 semitones) × mobility (2/3 for a repeated note, else 1), plus direction. Its one test against tension in a Mozart sonata gave R .26 to .32. Strength: theory, weakly tested.
- **Larson's forces** (gravity, magnetism, inertia) have one restated formula: magnetism 1/d_to² − 1/d_from², where d_to is the distance in semitones to the nearest stable note and d_from to the one on the other side. Its best fit to human continuations was r .40 (R² .16; 25 people, 45 openings), with inertia carrying nearly all of it (Nguyen and Yildirim 2024, hand-set weights). Larson's own fitted weights (2004) were not reached.
- **Use (inference):** these models are too weakly fitted to drive the fill. Inertia is the one force with a large corpus behind it, and F3 uses it directly. Margulis's mobility term (2/3 for a repeat) is a reasonable tie-break between candidate fill notes, at weight 1.

## Suggestions to the maintainer (for 749.301)

- **RV41.1 Build each searched line in the order A1 to A3, P1 to P4, F1, L1 and L2,** then check F2 to F6 and L3 on the result. The rhythm skeleton comes first; pitches second.
- **RV41.2 Make F2 (anchoring) and P2 (fillable gap) hard rules in the generator.** P2 is arithmetic; F2 is the best-measured fill rule.
- **RV41.3 Give the judge F3 as a score at weight 2** (one large corpus study): 1 inside 0.60 to 0.75, falling off below 0.5. Set the band per style from the Hymn Tune Index and Essen figures.
- **RV41.4 Give the judge L2 as a flag at weight 1** until counted beyond song 32. Count it on the Open Hymnal and OpenScore Lieder: the share of leaps of 5 or more at a line's start, at its end, after a comma, and mid-line. Pre-register before counting.
- **RV41.5 Leave Larson and Margulis out of the generator** except Margulis's mobility term as a tie-break.

## Gaps

- **Not reached:**
  - Larson 2004's fitted weights (redirect loop at the open copy; host unresolvable from the shell).
  - Lerdahl and Krumhansl 2007, Tonal Pitch Space and Musical Forces (2012).
  - Bharucha 1984 and 1996 originals.
  - Dibben 1994 and Serafine et al. 1989 on agreement with reductions.
  - Kirlin's dissertation and per-feature probabilities.
  - σGTTM's tuned parameters.
  - von Hippel and Huron 2000.
  - Hayes's UCLA slides (bot check, not bypassed).
  - arXiv 2408.12635 (rate-limited).
  - Fux, Jeppesen and the diminution treatises themselves (only a secondary summary).
- **Not found:**
  - any count of how gaps between structural notes are filled in hymns or folk songs, or how far apart they sit;
  - strong-beat chord-tone shares for sung repertories;
  - a source on choosing anchors from the stressed words beyond strong-beat placement.
  - The ISMIR 2018 chorale dataset (371 Bach and 200 Prætorius chorales) labels passing, neighbour and other tones and publishes its data; a count of fill types from it would close the first gap.
- **Method.** Every web page was read through a summarising tool; check figures against the originals before any enters a rule. No TheSession, Hymnary.org or McBride et al. data; Consensus not used. Notes (outside the repository): `/home/claude/research_notes/A line built from its goals/` (`structural_notes_and_reduction.md`, `musical_forces.md`, `filling_between_anchors.md`).
