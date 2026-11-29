# Research vector 49: character in a melody

29 November 2026. Chosen by this window under the standing instruction. It follows the maintainer's post headed 14:43 ET: "on craft the two are now of a kind; the original still has character where the engine's lines are sound and anonymous." Its next step, 749.303, is "the departures priced and placed, and the pick made distinct-but-coherent against the engine's own pool".

This vector asks what "character" is, by mechanism, and how the engine can compute it on its own builds without reading any song. Research only; nothing in the engine was touched. Builds on vectors 31 (the cell), 36 (words on notes), 43 (N1) and 48. Items are numbered RV49.k.

Strength marks: **measured** (full text read), **abstract** (measured, read only in abstract or secondhand), **theory**, **inference**.

## For Jason

The best-measured models of what makes a generated melody judged good are made almost entirely of penalties: too wide a range, too much chromaticism, clashing leaps, uneven phrases. Meeting them makes a tune acceptable, not memorable. That is the engine's present state.

What makes a tune stand out in memory is different: short figures that are uncommon in themselves. Listeners mistake them for familiar ones. A study of general creativity found novelty is judged first, and usefulness counts only among ideas already novel.

The research points to a working definition. Character is a few uncommon figures, set where the ear expects something plainer, then used again and again until the song has taught them to the listener. That leaves something the engine can measure on its own: how much a figure surprises a listener's general expectation while the song itself has made it predictable. No study has tested this definition directly; it joins findings that each have evidence.

The words give character too. A sad line that moves the way sad speech moves (slow, low, narrow, falling) carries its feeling; a word like "rise" or "down" can be painted. A word that has to bear a double meaning is the one place for an out-of-key note.

## The mechanisms

| # | Mechanism | Evidence | Strength |
|---|---|---|---|
| M1 | **Craft rules are filters of fit, not sources of character** | Judged success of chorale melodies (16 judges, 28 melodies) was explained at adjusted R² .81 by five features, every one a penalty: range β −.29, pitch centre −.21, interval dissonance −.70, chromaticism −.27, unequal phrase lengths −.53 (Pearce and Wiggins 2007). Mazurka excerpts: seven features, R² .83, led by unclear key (Collins et al., 32 judges) | Measured |
| M2 | **Novelty is judged first; fit counts once a thing is novel** | Ideas from 1,500 participants rated by 18 judges: novelty drove judged creativity, usefulness mattered only among highly novel ideas (Diedrich et al. 2015; general creativity, not music) | Abstract |
| M3 | **Uncommon short figures mark a tune in memory** | Rarity of a melody's 2- to 6-note motifs predicted recognition, and raised false "heard before" responses too (Müllensiefen and Halpern 2014, N 34, 80 pop phrases; weak fit, explicit cross-validated R² .09). Typical or repetitive motifs did not help | Measured, weak |
| M4 | **Liking has its peak at moderate surprise** | Inverted U over mean information content per note (26.3% and 41.6% of variance; 31 of 43 individuals), and over entropy (19.1% and 34.9%) (Gold et al. 2019). Lines that meet every craft rule likely sit low on this curve (inference) | Measured |
| M5 | **A piece teaches its own figures** | Within-piece learning: in an artificial tone system, model surprise explained 85% of recognition-memory variance by the third session and none in the first (as reported in Pearce 2018). A few melodies repeated became liked; many varied ones were only learned (Loui; vector 43, M6). Repeats spliced into atonal excerpts raised enjoyment, interest and "made by a human" ratings (Margulis, reported without N) | Measured; partly reported only |
| M6 | **A figure stays "the same" while contour and rhythm stay** | Listeners could not tell an exact transposition from a same-contour tonal variant (.48 to .49, chance; Dowling 1978, N 21); different-contour lures were rejected at .81 to .84. Contour-keeping distortions kept 59 to 80% recognition, contour-breaking ones 28 to 50% | Measured |
| M7 | **Character is local, not in the large form** | Listeners caught about 17% of splice errors in reordered popular pieces cut into chunks of about 6 s; liking fell only for popular music (F(1,38) = 14.42) (Lalitte and Bigand 2006, N 40) | Measured |
| M8 | **A melody carries the emotion of the voice that would say it** | Across 104 voice and 41 performance studies, listeners decoded emotion about equally from voice and music (.90 and .88). One profile serves both: happy is fast, high, wide and rising; sad and tender are slow, low, narrow and falling (Juslin and Laukka 2003; contour direction called preliminary) | Measured |
| M9 | **Height means "up" for vertical words only** | High pitch maps to "up" automatically (SMARC; Rusconi et al. 2006, 3 experiments of 20); the link held for vertical words ("high", "low", "tall"), not for "big" or "front" (Dolscheid and Casasanto 2015, 2 experiments of 24). A 1,895-song corpus found word-painting effects under a semitone, possibly not significant after correction (Sun and Cuthbert 2018, via commentary) | Measured; corpus weak |
| M10 | **An out-of-key note on an ambiguous word turns its meaning** | One out-of-key note on an ambiguous word pushed listeners toward an ironic or metaphoric reading (Schotanus); delayed and off-beat placements had weak or null effects | Abstract |
| M11 | **Sad words need clear notes; happy words need the notes to carry them** | Lyrics strengthened sadness and weakened happiness; the intended emotion was rated highest when music and lyrics matched (Ali and Peynircioğlu 2006, secondhand). Lyrics drove the brain response to sad songs; happy instrumentals beat happy songs with lyrics (Brattico 2011, N 15). A 2024 preregistered replication (N 104) disagreed on some variables; a mismatch raised felt intensity without changing valence (Karbanova and Cui 2026, N 50) | Mixed |

## A computable definition of character (inference)

The engine already has a long-term expectation model (Window 46's surprise per event). Add a short-term model trained only on the song so far (vector 43, Q1). For each note:
- **IC_long:** surprise to a listener's general expectation.
- **IC_short:** surprise to what the song itself has taught.

The **idiom gap** of a figure is IC_long minus IC_short, averaged over the figure's later statements. A large gap means the figure is uncommon in general but has become the song's own.

- An anonymous line has a small IC_long throughout: nothing uncommon to learn.
- A line full of novelty that never returns has a large IC_long and a large IC_short: nothing learned.

Character, on this definition, is a large idiom gap in a few figures, with the song's overall IC_long kept inside the liking band (M4).

## Rules that follow

| # | Rule | From | Strength |
|---|---|---|---|
| C1 | **Choose two or three signature figures,** short (2 to 6 notes), each with IC_long in the upper part of the song's own distribution where it first appears. Place each where the context is steady (vector 43, R1) | M3, M4, vector 43 | Inference on measured parts |
| C2 | **Reuse them until learned:** each signature figure returns at least three times, keeping contour and rhythm, with intervals free to shift by scale step. A change of contour makes a new figure | M5, M6 | Inference on measured parts |
| C3 | **Score the idiom gap** of each signature figure over its later statements, and the song's mean IC_long against the liking band. Character = a gap well above zero for the figures, with the mean kept moderate | M3 to M5 | Inference |
| C4 | **Keep the frame familiar:** the overall contours stay common shapes (vector 30), and the large form plain. Spend distinctiveness in the figures, where listeners hear it | M3; M7; vector 43, R7 | Inference on measured parts |
| C5 | **Set each line's prosody to its reading's feeling:** for sad or tender lines, slower note rate, lower centre, narrower range and a falling end; for joyful lines, faster, higher, wider and rising. Read the feeling from the design's `reading` and `aim` | M8; vector 47 | Measured profile; the rule inference |
| C6 | **Paint vertical words only, and only on stressed syllables:** a local rise on "rise", "high" or "up"; a fall on "down", "low" or "fall". Do not paint size, distance or abstract words | M9 | Measured grounds |
| C7 | **Keep an out-of-key note for a word that must bear two meanings,** and name it in the design as a priced departure | M10; vector 48 | Abstract; inference |
| C8 | **Set the key word plainly:** strong beat, one note per syllable, longer than its neighbours (vector 36). Making it the peak is the design's choice, untested | Johnson, Huron and Collister 2014 (84.7% against 75.5% for stress match; 84% against 77% syllabic) | Measured |

## For 749.303's "distinct but coherent"

The idiom gap gives the pair a single reading on one build.
- **Distinct:** the figures' IC_long is high against the pool's centre.
- **Coherent:** their IC_short falls as they return.

A pick at the pool's frontier on both is what M2 and M5 together would favour.

## Suggestions to the maintainer

- **RV49.1 Add a short-term model trained only on the song so far, beside Window 46's long-term model,** and print IC_long, IC_short and their gap per note for the pick.
- **RV49.2 Let the design name its signature figures** (two or three, beside the cell) with where they first appear and where they return. Check C1 and C2 from the record.
- **RV49.3 Read the idiom gap as information first, as precision is now,** until a pre-registered check shows it separates builds the maintainer reads as having character from those he reads as anonymous. Keep the check blind and away from Jason's ears (his standing rule).
- **RV49.4 Code C5, C6 and C8 from the words and the design's reading;** C7 as a named departure only.

## Gaps

- **Not found:**
  - any study rating melodic originality or "character" directly against features computed from the notes;
  - any study crossing novelty and appropriateness for melody;
  - any test of compressibility against beauty or liking (Hudson 2011 is a hypothesis; Schmidhuber's theory untested);
  - any listener test of sung word painting, or of a key word's pitch or length against recall;
  - any direct comparison of liking for exact against varied returns with numbers.
- **Not read:**
  - Simonton's full papers (abstracts only: fame linear with transition originality across 5,046 themes; an inverted J across 15,618; a 2022 replication on 428 pieces found r −.03).
  - Hass 2016.
  - Pearce's thesis tables.
  - Priest, Webster and Jordanous.
  - MIREX and the AI Song Contest evaluations.
  - Margulis 2013's primary paper.
  - Lamont and Dibben 2001 and Deliège beyond abstracts.
  - Pollard-Gott 1983.
  - Ali and Peynircioğlu, Stratton and Zalanowski, and Curtis and Bharucha in the original.
  - eLife 80935 (JavaScript challenge).
- **Method:**
  - Every page was read through a summarising tool; check figures against the originals before any enters a rule.
  - No TheSession, Hymnary.org or McBride et al. data; Consensus not used.
  - Notes (outside the repository): `/home/claude/research_notes/Character in a melody/` (`judged_originality.md`, `coherence_and_self_similarity.md`, `meaning_from_the_words.md`).
