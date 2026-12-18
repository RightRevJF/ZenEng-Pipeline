**Mantra: engine checked** (the bench's kills this week; the arena's ~700 measures that did not rank; the clone test's lesson that any measure leaned on pins what it reads; ORDER_the_problem and ORDER_the_equations, which make THE PROBLEM the final exam); **goal** (a mathematical framework by which we can know from the notes alone that the music works, and an engine that writes by it); **mathematics first** (this is a reading of other people's claims and how they fail. No corpus was opened and no song read).

# READING_critic: how "what makes a song good" research fails, and how it fools its authors

*Test songs, 17 Dec 2026, for stage 2's attack and for the final exam (statement B: within one artist's album, which song was later covered). Sources are listed at the end. Papers stay outside the repository.*

## 0. In one paragraph
Claims that a song's content predicts its success have a poor record. The strong ones shrink when tested on more songs. They vanish when the test set leaks into the training set, or when fame and promotion are held fixed. The positive results that survive are modest:
- context-relative (a song differs just enough from its contemporaries);
- moment-level (a chord's pleasure from uncertainty and surprise), not song-level;
- or from careful matched designs that are not about lasting uptake (earworms against equally popular tunes).

One experiment sets a ceiling on the whole enterprise. When listeners can see each other's choices, quality fixes only the extremes of success; the middle is open to chance. So THE PROBLEM's pass mark must be read against a ceiling no notes-only formula can pass. The most likely way for us to fool ourselves is not fraud. It is the garden of forking paths: many windows, many measures, one bench, and authors who know which famous songs were covered.

## 1. What is established
- **Popularity is not learnable from audio features, at scale.** Pachet and Roy tested the "hit song science" claim on a large labelled set. Audio features learned some descriptive labels reasonably well, but not popularity. That contradicted the claims then being made in the field and in the press. *Their features were sound, not notes, so it does not rule out a notes law. It rules out the casual version.*
- **Social influence makes success both more unequal and less predictable** (MusicLab, Salganik, Dodds and Watts 2006).
  - 14,341 participants downloaded unknown songs, with or without seeing others' choices. Showing the choices raised both inequality and unpredictability.
  - Quality only partly fixed success: the best songs rarely did poorly and the worst rarely did well, but any other result was possible.
  - A rerun with a different population found much the same.
- **Fame carries much of what content seems to.** Interiano et al. (2018) predicted UK chart success for more than 500,000 songs. They used acoustic features first, then added a "superstar" variable (whether the artist had charted recently).
- **Content matters relative to its time, not absolutely.** Askin and Mauskapf (2017) studied about 27,000 Hot 100 songs. Highly typical songs, which sound too much like their contemporaries, were less likely to succeed. Songs with some optimal differentiation rose higher. A formula fixed in advance, with no reference to what else was out, cannot see this.
- **Musical expectation predicts pleasure at the moment, not success.** Cheung et al. (2019) modelled 80,000 chords and had listeners rate them.
  - Pleasure depended on uncertainty and surprise together.
  - Chords were rated more pleasant when uncertainty was low and surprise high, or the reverse.
  - The progressions were played so that they were no longer recognisable as the songs they came from.
- **The inverted U (Berlyne) is elastic.** Chmiel and Schubert counted 50 of 57 studies over 115 years as compatible with a "segmented" inverted U. Others count only 15 of the same 57 as showing it, and note that the evidence is mixed. Separately, repeated listening raised liking at every level of complexity, with no U at all.
- **A matched, notes-only design can find something** (Jakubowski et al. 2017, earworms).
  - 100 earworm tunes named by 3,000 people were set against tunes matched for popularity and chart recency.
  - The earworms had more common global contours and less common average gradients between melodic turning points.
  - They also had faster tempi.
  - *The outcome is involuntary imagery, not covers. The design is the nearest model we have for THE PROBLEM.*
- **Repetition and fluency go with the peak, less with staying.**
  - Nunes, Ordanini and Valsesia compared 1,029 number-one songs with 1,451 that never climbed above 90. More chorus repeats went with reaching number one.
  - In UK top-five songs, lyric fluency predicted peak position but not time on the chart.
- **Attention to songs decays fast, in two phases** (Candia et al. 2019).
  - Attention to cultural products decays by a biexponential law, one fast phase and one slow.
  - Music stays in communicative memory the shortest of the domains studied, about 5.6 years.
  - *Lasting uptake is the slow, cultural phase, kept up by recording and curation. That is mostly outside the notes.*
- **Covers concentrate on a few artists and stay inside genre and language** (Ortega 2021, about 855,000 covers from SecondHandSongs). The Beatles, Duke Ellington and Bing Crosby head the most-covered list. *Cover counts are partly a fact about the artist, which THE PROBLEM's within-album design holds. They are also partly about genre and era, which it holds only roughly.*

## 2. What was tried and failed, and why
| Claim | What happened | Why it failed |
|---|---|---|
| Audio features predict hits | Did not hold at scale (Pachet and Roy) | Popularity is not in the features; earlier positive results came from small or easy sets |
| A model predicts hits with 97% accuracy from listeners' heart data | Taken apart (Kapoor and Narayanan 2023) | **Leakage:** 24 songs and 33 listeners, evaluated on data like its training data |
| Mozart placed the golden section in his sonatas | Bar counts near 0.618 (Putz 1995); Putz himself cautious | **Post-hoc choice of what to measure** (which boundary, which repeats) gives many chances to land near any ratio |
| Bartók built works on Fibonacci numbers and the golden mean (Lendvai) | Errors and cherry-picked data (Howat's analysis) | **Selection of the cases that fit** |
| Liking follows an inverted U of complexity | Counted for (50 of 57) or mixed (15 of 57), depending on the reader | **Definitional elasticity:** a "segment" of a U fits a rise, a fall or a peak |
| Repetition makes a number one | A strong effect in an extreme-groups design | **Extreme groups inflate effects;** fame and promotion are not held fixed |
| Our own arena: ~700 measures of the written tune | None ranked | Many measures, one bench: each reading spends the bench |
| Our own identity measures, pushed | Every one pinned form | **Goodhart:** a measure leaned on hard stops measuring what it did |

## 3. The standard ways such claims fool their authors (the attack list for stage 2)
- **Selection on the dependent variable.**
  - Studying only successes finds features that failures share too.
  - Success stories also pick one or two features out of many (selection on the independent variable).
  - *For us:* a law read only on great songs.
- **Extreme groups.** Number ones against never-above-90 makes any weak correlate look strong. *For us:* benches of "great" against "planted fault" are extreme groups; rung A can be passed by a measure that says nothing about B.
- **Confounds that ride with content:**
  - fame (the superstar variable);
  - era (optimal differentiation is relative);
  - promotion (singles: our own caution of 17 Dec);
  - exposure (being heard raises liking whatever the song).
  - *THE PROBLEM holds artist and album; it holds promotion only if singles are paired with singles.*
- **The noise ceiling.**
  - MusicLab shows that the middle of success is open to chance even when quality is perfectly known.
  - So there is a maximum accuracy any notes-only formula can reach on THE PROBLEM, and it may sit near the 65 mark.
  - A formula that "fails" at 62 may be at the ceiling. One that "passes" at 75 should be suspected of leakage first.
- **Leakage.** Test data shaped by training (Kapoor and Narayanan). For us, three kinds:
  - constants fitted on songs that share artists or albums with the bench;
  - the generator or the engine tuned on the same corpora;
  - **the authors' own knowledge.** Every window knows which famous album tracks were covered, and a formula written by someone who knows the answer is not fixed in advance in the sense that matters.
- **The garden of forking paths.**
  - Multiple comparisons happen even with one analysis, when its details were chosen after seeing data (Gelman and Loken).
  - Undisclosed flexibility makes false positives far more likely than the nominal 5% (Simmons, Nelson and Simonsohn 2011).
  - *For us:* four mathematics windows, many quantities, one first set of pairs.
- **Definitional elasticity and numerology.** A theory that fits a rise, a fall and a peak (the U), or a ratio found by choosing the boundaries (the golden section), predicts nothing. *For us:* every constant and every boundary in a set of EQUATIONS must be fixed before any record is read.
- **Goodhart.** Pushing a measure destroys its meaning (the clone test). A set of EQUATIONS that writes songs will be pushed by construction. Its claim to measure greatness must survive its own use.

## 4. What is still open
- **Whether any notes-only quantity predicts lasting uptake within one artist and one album, beyond chance.** No study I found reports it. The nearest positive result is about earworms, with tempo among its markers (tempo is in the notes as written).
- **How high the ceiling is for THE PROBLEM.** It depends on how many covers count as "taken up", on promotion, and on genre. It has not been estimated.
- **Whether moment-level expectation results** (uncertainty and surprise, Cheung) **add up to a song-level property** that predicts uptake. That is research vectors' path work. No outside study has shown the sum.
- **Whether a relative quantity** (how a song differs from its album-mates, as Askin and Mauskapf's differentiation is relative to its time) **does better than an absolute one.** Within-album pairs make a relative quantity natural.

## 5. Three tools to carry over to THE PROBLEM, each with what it predicts
1. **The ceiling, estimated before the formula** (from MusicLab's logic and the bench's own spread).
   - Before any formula is read, judging research estimates what a perfect notes-only judge could reach on the first set. One route: how often two judges of the same pair agree that one song is plainly better, or how sharp the "taken up" line is (pairs with many covers against none, rather than one against none).
   - **Prediction:** the ceiling is well under 100. If it is near 65, the pass mark asks for a perfect formula. The bench should then keep only pairs with a wide gap in uptake, which raises the ceiling and also the honest signal. *This is my reasoning, not a finding.*
2. **Blinding and a leakage audit** (Kapoor and Narayanan's lesson, carried over).
   - Each pair is shown to a formula as two anonymous records, never with titles.
   - Pairs either song of which any window can name from its notes are flagged, and the reading is printed with and without them.
   - No constant is fitted on any song from an artist on the bench.
   - **Prediction:** a formula that leans on its authors' knowledge loses accuracy when the famous pairs are dropped; a law of the notes does not.
3. **The specification curve, with negative controls** (Simonsohn, Simmons and Nelson).
   - The author commits the formula together with every defensible variant: each constant at the ends of its range, each boundary choice. Every variant is read, and the whole curve is printed.
   - A control set reads the formula against randomly relabelled pairs, which must sit at 50.
   - **Prediction:** a real effect holds across most of the curve; a forked one lives in a narrow band of variants. It also stops the many-windows garden from passing one lucky formula.

**Kept for the attack (made-up counterexamples, no song opened):**
- a nursery-plain tune with perfect departures and returns, which any path quantity may score above a great song;
- a one- or two-chord vamp that never leaves home, as many loved songs do, which a journey quantity will score low;
- a through-composed song with no return, and a song that ends away from home;
- the same tune at two tempi, if tempo is in the equations, since the earworm finding makes tempo a live confound.

## Sources (links for four; the rest by citation)
- Kapoor and Narayanan, "No, you still cannot predict hit songs using machine learning" (2023): https://reproducible.cs.princeton.edu/predicting-hits.html
- Lifchits et al., "Success stories cause false beliefs about success": https://cambridge.org/core/services/aop-cambridge-core/content/view/B22A5CF50004B10F50853D8366D8338B/S1930297500008494a.pdf/success-stories-cause-false-beliefs-about-success.pdf
- Ortega, "Cover versions as an impact indicator in popular music", PLoS ONE 2021: https://doi.org/10.1371/journal.pone.0250212
- Simonsohn, Simmons and Nelson, "Specification curve analysis", Nature Human Behaviour 2020: https://www.doi.org/10.1038/s41562-020-0912-z

The rest:
- Pachet and Roy, ISMIR 2008;
- Salganik, Dodds and Watts, Science 2006;
- Interiano et al., Royal Society Open Science 2018;
- Askin and Mauskapf, American Sociological Review 2017;
- Cheung et al., Current Biology 2019;
- Chmiel and Schubert, Psychology of Music 2017;
- Madison and Schiölde, Frontiers in Neuroscience 2017;
- Jakubowski et al., Psychology of Aesthetics, Creativity, and the Arts 2017;
- Nunes, Ordanini and Valsesia, Journal of Consumer Psychology 2015;
- Melvill-Smith et al., Psychology of Music 2022;
- Candia et al., Nature Human Behaviour 2019;
- Putz, Mathematics Magazine 1995;
- Howat, Music Analysis 1983;
- Gelman and Loken 2013;
- Simmons, Nelson and Simonsohn, Psychological Science 2011.
