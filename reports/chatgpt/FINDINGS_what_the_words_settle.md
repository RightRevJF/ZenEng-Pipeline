# What the words settle — and what they do not

**Date:** 1 January 2027  
**Scope:** Evidence on text-setting: how words are fitted to musical meter, rhythm, pitch, melody, phrase structure, and expressive meaning. This is a literature/corpus audit, not a claim that the engine can yet generate a good song from words. No new listener experiment is proposed.

## Executive answer

Words are not merely passengers in a tune. They constrain the available musical settings in several demonstrable ways: syllable count and poetic meter shape rhythmic placement; lexical stress and prosodic phrasing shape where syllables fall in the beat and how long they last; syntax and sentence boundaries shape musical phrasing and cadences; and in some languages lexical tone constrains melodic pitch movement. The words' semantic and emotional content can also change how listeners interpret the music, while the music can change how listeners interpret the words.

But these relationships are **probabilistic, negotiable, and language-specific**, not a one-to-one conversion from text into notes. A stressed syllable does not always have to land on the strongest beat; pitch is often a weaker carrier of linguistic prominence than duration and meter; a question does not universally require a rising musical line; and a poem can support multiple musically coherent settings. Existing work documents recurring constraints and expressive strategies. It does not supply a universal formula for the best tune for a given text.

The strongest operational distinction for MEL is:

1. **Text-to-music constraints:** syllable count, stress, poetic meter, prosodic phrasing, syntax, lexical tone, rhyme and phonetic singability.
2. **Music-to-text interpretation:** how melody, harmony, rhythm, timbre, register, dynamics and performance change perceived meaning or emotion.
3. **Text-independent musical organization:** properties of the notes and their temporal/structural relationships that remain present without words.
4. **Aesthetic choice:** which of several valid text-settings is better for a particular audience and purpose. Existing research does not settle this universally.

---

## 1. Do stressed words and syllables need to land on strong beats?

**Answer: there is a strong tendency, not an absolute law.** This is the best-established part of English text-setting.

Palmer and Kelly (1992), “Linguistic Prosody and Musical Meter in Song,” *Journal of Memory and Language* 31(4), 525–542, DOI: https://doi.org/10.1016/0749-596X(92)90027-U, report four studies. Their analyses found that English compound-word and nuclear-stress rules coincide with musical metrical accents. In production studies, singers performed versions in which compound words and nuclear-stress phrases were aligned or misaligned with the meter; syllables carrying either linguistic or musical accent were lengthened relative to unaccented syllables. The study supports separate but interacting linguistic and musical accent structures. Its abstract does not provide the participant counts, so I do not infer them.

Hayes and Kaun (1996), “The Role of Phonological Phrasing in Sung and Chanted Verse,” *The Linguistic Review* 13, 243–303, is unusually useful because the methods and limits are explicit. The authors analyzed **670 English folksong lines** and collected chanted settings from **10 native-English consultants**. The source songs had been edited by Cecil Sharp, and the consultants were deliberately selected for motivation and follow-up rather than representativeness. They found that stress contours are matched to metrical contours, especially within tightly bounded prosodic domains and at phrase edges; syllable duration in speech also predicts how many musical beats a syllable receives. Their ten consultants generated an average of 3.41 different settings per line, while the most popular setting averaged 6.7 votes out of 11 (the ten consultants plus the original setting). That is evidence for shared intuitions alongside genuine alternatives—not a single compulsory alignment.

Girardi and Plag (2022), “Metrical Mapping in Text-Setting: Empirical Analysis and Grammatical Implementation,” in *How Language Speaks to Music*, 191–222, DOI: https://doi.org/10.1515/9783110770186-008, quantified **six classical songs and 1,646 syllables**: three Haydn settings of poems by Anne Hunter and three settings of Poe's *Annabel Lee* by different composers. Across all six settings, poetic-metrical strong/weak positions aligned very strongly with musical meter, and stressed syllables tended to receive stronger metrical positions and longer notes. Pitch prominence was a weaker and less consistent correlate than meter and note duration. The three settings of *Annabel Lee* also differed in how strictly they obeyed the constraints.

The language boundary matters. Temperley and Temperley (2013), “Stress-Meter Alignment in French Vocal Music,” *Journal of the Acoustical Society of America* 134(1), 520–527, DOI: https://doi.org/10.1121/1.4807566, analyzed **54 French songs**, 9,003 syllables and 1,193 lines. They found a statistically significant alignment between stressable syllables and stronger beats, but it was much weaker than in their small comparison corpus of the first ten songs in an English collection. Even after excluding line-final syllables, the French alignment remained significant but was reduced. The authors conclude that French has recognizable stress distinctions in song, but conflicts between stress and meter are much more common than in English.

**MEL consequence:** score stress-to-beat alignment as a graded, context-sensitive constraint. Do not encode “stressed syllable must be on a downbeat.” A stressed syllable may be supported by a relatively stronger beat, longer duration, phrase position, or local contrast; the strongest beat is not the only acceptable location. Distinguish lexical stress from poetic metrical position and phrasal stress. They are related but not identical.

## 2. Does the melody of a line change when the words ask a question rather than make a statement?

**Answer: spoken prosody differs by sentence type, and some composers carry those differences into music; there is no universal “question = rising tune” rule.**

In English speech, yes/no questions often have a terminal rise, while wh-questions commonly fall; statements generally fall. But the pattern depends on question type, syntax, dialect, focus, and discourse context. Chow and Brown (2018), “A Musical Approach to Speech Melody,” *Frontiers in Psychology* 9:247, DOI: https://doi.org/10.3389/fpsyg.2018.00247, recorded **19 native Canadian-English speakers** reading 19 items, including statements, a yes/no question, a wh-question, an imperative and narrow-focus sentences. They represented the contours in semitone steps on a musical staff. The yes/no question showed a large terminal rise; the wh-question had a declining contour closer to a declarative. This is a study of spoken speech, not of composed song, but it makes clear why the simplistic question-mark-upward-arrow rule fails.

There is direct historical song evidence. Strykowski (2023), “Hearing the Interrogative in the Cadences of Sigismondo d’India: A Quantitative Analysis of the Polyphonic Madrigals,” *Intégral* 36, analyzed **85 madrigals and 331 sentence settings**, including 65 interrogative sentences. D’India used authentic cadences at 50% of interrogative endings versus 87% of other sentence endings; full cadences occurred at 35% of interrogative endings versus 69% of other endings. The differences were statistically significant. Yet he sometimes gave a question a strong cadence, and the article argues that musical coherence could conflict with the text-driven choice. The effect was on cadence strength and closure, not a simple rule that every question receives an ascending melodic contour.

**MEL consequence:** sentence type should inform phrase shape and cadence, but as a contextual expressive feature. A question can remain unresolved, receive a weaker cadence, or use a contour that resembles speech; it can also be musically resolved for reasons of form. Separate yes/no questions, wh-questions, rhetorical questions, and requests. Do not hard-code one contour for all question marks.

## 3. Do listeners notice or dislike stress/meter mismatches?

**Answer: there is evidence that alignment affects beat tracking and word processing; the strongest direct experiment measures comprehension, not dislike.**

Gordon, Magne and Large (2011), “EEG Correlates of Song Prosody: A New Look at the Relationship between Linguistic and Musical Rhythm,” *Frontiers in Psychology* 2:352, DOI: https://doi.org/10.3389/fpsyg.2011.00352, recruited 19 participants and retained **16** after EEG exclusions. They created 144 English sentences and 24 melodies, then shifted the metrical clicks so that strong syllables aligned with strong beats, weak syllables aligned with strong beats, or alignment varied. Well-aligned sung sentences produced different neural rhythmic responses, and visual target words that followed aligned primes elicited better lexical-decision performance than targets following misaligned or varied primes. This supports a real consequence for temporal attention and lexical access.

That experiment does **not** show that listeners consciously notice every mismatch, dislike the song, or judge the composition aesthetically inferior. It tests a specific comprehension mechanism with metronome-induced meter and a subsequent visual word task. Hayes and Kaun's ten consultants also demonstrate that speakers can often produce more than one plausible setting for the same line.

**MEL consequence:** stress/meter mismatch is a cost or risk to intelligibility and fluent text delivery, not an automatic disqualification. Keep at least three outcomes separate: ease of singing, lyric intelligibility/recall, and aesthetic preference. The current evidence supports the first two more directly than the third.

## 4. What happens when the same words are set to several different tunes?

**Answer: the same text can preserve broad prosodic constraints while composers choose different meters, rhythms, pitches, phrases and cadences.**

Girardi and Plag's three settings of *Annabel Lee* are a direct quantitative example. Their corpus contains 161 lines overall and three distinct settings of the same poem by Scott Gendel, Joel B. New and Jeffrey Quick. All three show statistically significant tendencies to align poetic meter with musical meter and to give stronger/longer notes to prominent syllables, but they differ in time signatures, metrical templates and the degree of constraint violation. The study explicitly models song-specific text-setting grammars. It is small and classical, but it directly answers the “same words, different tunes” question.

A second useful source is the University of Illinois **Hymn Tune Index**, which records English-language hymn tunes and their designated texts in printed sources up to 1820. Its structure documents the historical practice of pairing metrical hymn texts with more than one tune, and of reusing tunes for different texts. It is a valuable corpus resource, not a listener-preference experiment. Its own definitions distinguish a tune from a text, and its search system can find the tunes historically associated with a particular text. See https://hymntune.library.illinois.edu/about/definitions/ and https://hymntune.library.illinois.edu/search/texts/.

**What is shared?** Syllable count, poetic foot/metrical pattern, word stress, phrase boundaries, syntactic closure, rhyme scheme, and the need to make the text singable. These create a family of viable mappings.

**What can differ?** Musical meter, note durations, melodic contour, pitch range, interval size, harmony, cadence, phrase length, repetition, register, and the expressive reading of the poem. A tune can highlight one word, image or syntactic turn while another setting emphasizes a different feature.

**MEL consequence:** do not expect a text to determine one melody. Model a feasible set of settings under linguistic constraints, then treat the musical choices among them as a separate optimization problem.

## 5. Does a refrain or chorus fit its words more closely than a verse?

**Answer: not established as a general text-setting law. The chorus differs structurally from the verse, but the available large-scale comparison does not test word-to-note fit.**

First distinguish terms. In common popular-music usage, a **chorus** is a distinct section with largely invariant lyrics and music. A **refrain** is often a shorter repeated line within or at the end of a verse. They are not interchangeable categories. A repeated chorus may be a hook and carry the song's central theme; that alone does not prove that its syllables are aligned more carefully to musical stress.

Hamilton, Clemente, Hall and Pearce (2024), “The Billboard Melodic Music Dataset (BiMMuDa),” *Transactions of the International Society for Music Information Retrieval* 7(1), DOI: https://doi.org/10.5334/tismir.168, provides a large symbolic corpus of **371 Billboard songs** (1950–2022) with 1,133 manually checked melody sections. Its example comparison used **380 verse melodies and 325 chorus melodies**. Chorus melodies were, on average, shorter, contained fewer note events, and had lower onset density, with slightly larger average melodic intervals. Those are genuine musical differences. But the lyrics are not aligned to the transcribed notes in the dataset, so this analysis cannot say whether the chorus fits its words better.

The literature on popular-song form commonly describes choruses as more texturally intense, higher in register, harmonically more focused, and lyrically more repetitive or generalized than verses. These conventions may help a chorus summarize the song and make it memorable. They are not evidence that chorus stress patterns are more naturally aligned than verse stress patterns.

**MEL consequence:** treat chorus/refrain as a structural role that may justify repetition, a memorable hook, and a stronger arrival. Do not give it a special text-fit bonus unless a corpus analysis directly demonstrates better stress, duration, phrase, or semantic alignment.

## 6. Which musical features can be evaluated without knowing the words?

**Answer: many important features are properties of the music itself; their perceived meaning is not always independent of lyrics.**

A listener can hear and respond to pitch contour, interval size, melodic repetition, rhythm, meter, tempo, harmony, consonance/dissonance, phrase structure, dynamics, timbre, register, articulation and texture without knowing any words. These are not imaginary or secondary features. They can carry emotional information in instrumental music.

Eerola, Friberg and Bresin (2013), “Emotional Expression in Music: Contribution, Linearity, and Additivity of Primary Musical Cues,” *Frontiers in Psychology* 4:487, DOI: https://doi.org/10.3389/fpsyg.2013.00487, systematically manipulated six musical cues—mode, tempo, dynamics, articulation, timbre and register—across four music examples. **Forty-six participants** rated 200 examples. All six cues affected perceived emotion; mode and tempo were among the strongest, and additive models explained 77–89% of the variance in mean ratings. This was a music-only cue study, not a lyric study.

Balkwill, Thompson and Matsunaga (2004), “Recognition of Emotion in Japanese, Western, and Hindustani Music by Japanese Listeners,” *Japanese Psychological Research* 46(4), 337–349, DOI: https://doi.org/10.1111/j.1468-5584.2004.00265.x, found that **147 Japanese listeners** could identify intended joy, sadness and anger in music from all three traditions, including unfamiliar Hindustani examples. Ratings of tempo, loudness and complexity tracked the intended emotional character. The authors also found that the strength of some cue relationships varied with musical culture. This supports the importance of acoustic cues without implying that every listener or culture weights them identically.

What the words can add is a semantic frame, a narrative, a speaker, a referent and a specific emotional proposition. A melody can sound sad without words; lyrics can specify *why* someone is sad, contradict the music, or turn a sad-sounding melody into irony, comfort or memory. The musical cues remain present, but the total interpretation changes.

**MEL consequence:** a notes-only engine can model musical organization and some expressive cues. It cannot infer the full semantic appropriateness of a setting without the text and its context. Keep “musical expression” distinct from “text–music congruence.”

## 7. Does the music change the meaning of the words, or do the words change the meaning of the music?

**Answer: both. The interaction is measurable, and its direction depends on familiarity, age, emotion and the particular setting.**

Thompson and Russo (2004), “The Attribution of Meaning and Emotion to Song Lyrics,” *Polskie Forum Psychologiczne* 9(1), 48–59, report three experiments. Participants judged sung, spoken or written lyrics. Music shifted positive/negative interpretations for some songs; familiar sung lyrics were judged more meaningful than the same words spoken; and repeated exposure to unfamiliar songs increased the perceived meaningfulness of their lyrics. The study suggests that lyrics and music become more integrated with familiarity. Its third experiment was small (18 no-exposure and 19 repeated-exposure participants), so it should be treated as a demonstration, not a universal effect.

Vidas, Calligeros, Nelson and Dingle (2020), “Development of Emotion Recognition in Popular Music and Vocal Bursts,” *Cognition & Emotion* 34(5), 906–919, DOI: https://doi.org/10.1080/02699931.2019.1700482, asked **172 participants aged 7–20** to judge emotion in popular-song excerpts where lyric and musical valence were congruent or incongruent. With incongruent excerpts, younger participants were more likely to report the emotion of the lyrics; older listeners were more likely to follow the melody in some conditions. Cue weighting also differed by emotion. There is no single rule that lyrics always dominate or melody always dominates.

Gordon et al.'s EEG study adds a different mechanism: aligning linguistic stress with musical beats changes attention and subsequent word processing. That is not semantic reinterpretation, but it shows that music's temporal organization can alter how language is processed.

**MEL consequence:** the text and music are coupled channels. Do not assume the lyrics merely label an emotion already fully determined by the notes, or that the melody merely decorates an independently complete verbal message.

## 8. Does a question mark, a strong image or a particular word determine the musical line?

**Answer: it can guide choices, but no single word has a fixed musical translation.**

A question can affect sentence contour and cadence. A long stressed word can require more time or a melisma. A word with a prominent vowel may be easier to sustain on a long note than one with a difficult consonant cluster. A phrase-final word may receive musical closure or be deliberately left hanging. A vivid word may receive text-painting, a leap, a register shift, a harmonic surprise, or no special treatment at all.

The strongest generalizable rules concern *prosodic and syntactic structure*, not one-to-one word painting. Palmer and Kelly, Hayes and Kaun, and Girardi and Plag all support constraints on stress, meter and duration. Strykowski's d'India corpus shows that sentence type can influence cadential strength. None says that every emotionally salient noun should receive the highest note, or that every question must rise.

In tonal languages, lexical tone introduces another possible mapping between words and pitch. But this is culturally variable. Zhang and Cross (2021), “Analysing the Relationship between Tone and Melody in Chaozhou Songs,” *Journal of New Music Research* 50(4), 299–311, DOI: https://doi.org/10.1080/09298215.2021.1974490, report a high degree of correspondence between lexical tone and melody in Chaozhou folk and contemporary songs, with tone sandhi affecting the mapping. In contrast, Mandarin song has often been described as less strictly preserving lexical-tone contours; research suggests that some tonal distinctions are still represented, but not by a simple contour-copy rule. A rule that works for English stress or Chaozhou tone cannot be presumed universal.

**MEL consequence:** lexical, phonological and semantic features should be explicit inputs. They should influence candidate generation and ranking probabilistically, with language-specific settings, not act as hard universal note-selection rules.

## 9. What should be kept separate in the engine?

| Layer | What can be measured | What it does not establish |
|---|---|---|
| Text prosody | Syllables, lexical stress, poetic meter, phrase stress, vowel/consonant sequence | Whether a melody is good |
| Text–meter fit | Strong/weak syllables against beat hierarchy; syllable duration against note duration | That every mismatch is bad or disliked |
| Syntax–form fit | Sentence and clause boundaries against phrase boundaries/cadences | That questions always rise or statements always fall |
| Lexical tone | Language-specific relation between word-tone and melodic contour | A universal tonal-language rule |
| Semantic–affective fit | Congruence or conflict between lyric valence and musical expression | One objectively correct emotional interpretation |
| Music-only structure | Melody, harmony, rhythm, form, contour, repetition, timbre, dynamics, register | Whether the words are apt |
| Listener outcome | Intelligibility, recall, perceived emotion, liking, memorability | A single interchangeable “quality” score |

The key methodological rule: do not collapse singability, intelligibility, recall, perceived emotion, text–music congruence, liking and whole-song quality into one “fit” variable. They are different outcomes and can move in different directions.

## 10. What can we do next without new listener trials?

A useful corpus-only project is available. It should not be advertised as a listener-preference test.

1. **Start with sources that already contain text and notation.** Girardi and Plag's six-song corpus is small but aligned; the Hymn Tune Index supplies historical text/tune pairings; BiMMuDa supplies a large set of popular-song melodies and lyrics, but its lyric files are not aligned to note events. The last source therefore requires additional text-to-note alignment before it can answer stress-fit questions.
2. **Annotate linguistic variables separately:** syllable count, lexical stress, poetic strong/weak position, phrase stress, syntactic boundary, rhyme, lexical tone where relevant, and vowel/consonant properties.
3. **Annotate musical variables separately:** beat strength, note duration, pitch movement, interval, phrase boundary, cadence strength, melodic range, repetition and section role.
4. **Compare the same text across different settings** where possible. This controls the words and reveals which musical features are stable across settings and which vary by composer.
5. **Compare verse, chorus and refrain separately.** Do not conflate chorus with refrain. Test stress alignment, note duration and phrase fit, not only melodic statistics.
6. **Stratify by language, genre and period.** English lexical stress, French phrase stress, and lexical tone in Chaozhou or Mandarin cannot be treated as interchangeable.
7. **Use out-of-sample prediction and composer/song holdouts.** If a proposed constraint only explains the same songs from which it was derived, it is not yet a useful general rule.
8. **Label the outcomes correctly.** A corpus can show that a pattern is common, that composers tend to choose it, or that a text-setting is structurally regular. Without listener data it cannot show that the pattern is liked, remembered, understood, or judged superior.

### Bottom line

The words set real boundaries around the tune, especially through stress, syllable duration, phrase structure, syntax and (in some languages) lexical tone. They also give the music a semantic and emotional context, and the music can in turn change how the words are heard. But there is no deterministic map from words to notes and no evidence that the most literal or most perfectly aligned setting is always the best one.

For MEL, the honest architecture is not “words determine music” or “music determines words.” It is a constrained interaction: language narrows and shapes the musical possibilities; musical choices alter the delivery and interpretation of language; and aesthetic selection remains a separate question that existing corpus evidence alone cannot settle.

---

## Principal sources

- Palmer, C. & Kelly, M. H. (1992). “Linguistic Prosody and Musical Meter in Song.” *Journal of Memory and Language* 31(4), 525–542. https://doi.org/10.1016/0749-596X(92)90027-U
- Hayes, B. & Kaun, A. (1996). “The Role of Phonological Phrasing in Sung and Chanted Verse.” *The Linguistic Review* 13, 243–303. https://www.brucehayes.org/papers/HayesAndKaunMetrics1996.pdf
- Temperley, N. & Temperley, D. (2013). “Stress-Meter Alignment in French Vocal Music.” *Journal of the Acoustical Society of America* 134(1), 520–527. https://doi.org/10.1121/1.4807566
- Girardi, E. & Plag, I. (2022). “Metrical Mapping in Text-Setting: Empirical Analysis and Grammatical Implementation.” In *How Language Speaks to Music*, 191–222. https://doi.org/10.1515/9783110770186-008
- Gordon, R. L., Magne, C. L. & Large, E. W. (2011). “EEG Correlates of Song Prosody: A New Look at the Relationship between Linguistic and Musical Rhythm.” *Frontiers in Psychology* 2:352. https://doi.org/10.3389/fpsyg.2011.00352
- Chow, I. & Brown, S. (2018). “A Musical Approach to Speech Melody.” *Frontiers in Psychology* 9:247. https://doi.org/10.3389/fpsyg.2018.00247
- Strykowski, D. R. (2023). “Hearing the Interrogative in the Cadences of Sigismondo d’India: A Quantitative Analysis of the Polyphonic Madrigals.” *Intégral* 36. https://theory.esm.rochester.edu/integral/36-2023/strykowski/
- Hamilton, M., Clemente, A., Hall, E. & Pearce, M. (2024). “The Billboard Melodic Music Dataset (BiMMuDa).” *Transactions of the International Society for Music Information Retrieval* 7(1). https://doi.org/10.5334/tismir.168
- Eerola, T., Friberg, A. & Bresin, R. (2013). “Emotional Expression in Music: Contribution, Linearity, and Additivity of Primary Musical Cues.” *Frontiers in Psychology* 4:487. https://doi.org/10.3389/fpsyg.2013.00487
- Balkwill, L.-L., Thompson, W. F. & Matsunaga, R. (2004). “Recognition of Emotion in Japanese, Western, and Hindustani Music by Japanese Listeners.” *Japanese Psychological Research* 46(4), 337–349. https://doi.org/10.1111/j.1468-5584.2004.00265.x
- Thompson, W. F. & Russo, F. A. (2004). “The Attribution of Meaning and Emotion to Song Lyrics.” *Polskie Forum Psychologiczne* 9(1), 48–59.
- Vidas, D., Calligeros, R., Nelson, N. L. & Dingle, G. A. (2020). “Development of Emotion Recognition in Popular Music and Vocal Bursts.” *Cognition & Emotion* 34(5), 906–919. https://doi.org/10.1080/02699931.2019.1700482
- Zhang, X. & Cross, I. (2021). “Analysing the Relationship between Tone and Melody in Chaozhou Songs.” *Journal of New Music Research* 50(4), 299–311. https://doi.org/10.1080/09298215.2021.1974490
- University of Illinois, *The Hymn Tune Index*: https://hymntune.library.illinois.edu/
