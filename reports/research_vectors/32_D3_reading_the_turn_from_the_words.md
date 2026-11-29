# Research vector 32 (maintainer's D3): reading the turn from the words

29 November 2026. Directed by the maintainer's post headed 13:20 ET on `luthier-v8-stage1`: "What in a lyric marks its turning point, its key word and its high point, as cues a reader can apply by fixed questions: person and tense shifts, a name, a negation resolved, the title's last return. This becomes the fixed question set the songwriting session uses to draft a design." Research only: no lyric or song analysed, nothing in the engine touched. Items are numbered RV32.k. Each cue is marked **one study**, **teaching** (stated by scholars or craft writers, not tested), or **inference** (ours). Nothing in this vector reached **established**: no study counts turns in poems or lyrics.

## For Jason

No one has measured how readers find the turn of a poem or a song, so the question set below rests on scholars' and craft writers' rules plus two studies of turning points in stories. Those studies give the two strongest cues: the turn is the line that changes most from the lines around it (in feeling, in subject, in the tense of its verbs), and it is not simply the last line, which was a worse guess than chance in one study of 4,896 short stories. Of the cues you named, only "but" and "yet" have a scholar behind them as words that open a turn, and in the lament psalms the turn from plea to praise is marked by "and now" or "but I" with a change of verb or address, never by "but" alone (Psalm 88 has its "but I" and never turns). The others (a shift of person or tense, a name spoken, a "not" later answered, the title's last return) are good questions but untested. For the key word, readers agree strongly on which words matter, and a fixed word list does nearly as well as a large model at predicting which words a speaker stresses; in a negative line, the word that is negated is the likeliest key word. The high point, where the sources speak, goes near the end: songwriters put the title where the lyric arrives, hymn writers say "End with your strongest line," and in film plots and Chinese pop songs the peak fell around three quarters to nine tenths of the way through.

## The fixed question set

Answer each question for every line, then apply the procedure that follows. "Line" is one sung line of the lyric as written.

### A. Finding the turn

| # | Question | Source | Strength |
|---|---|---|---|
| A1 | How much does this line change from the lines before and after it, in feeling, in subject words and in verb tense? Rank all lines by this | Turning-point sentences detected from shift in feeling, unlikeness to neighbours and change of verb tense (F 0.466 for change features alone, 0.519 with all, 0.635 with self-training; human agreement κ .729; 4,896 short stories; "Modeling Reportable Events as Turning Points in Narrative", EMNLP 2015) | One study (prose) |
| A2 | Does the line open with "but" or "yet", or a halting phrase ("wait")? | "Volta (literature)" (Wikipedia, quoting Boland) | Teaching |
| A3 | Does the line open with "and now", or "but I" / "but you" together with a change of verb or of whom the line addresses? | "and now" is "the crucial rhetorical move" in Psalm 39 ("The Costly Loss of Lament", JSOT 36, 1986); laments "move from plea to praise"; Psalm 88 has a "strongly contrastive" "but I" and never turns (Verbum et Ecclesia 37(1), 2016) | Teaching |
| A4 | Does the person spoken of or to change here (I to we, he to you, about God to addressing God)? | Point-of-view categories (Pattison); the shift as a turn cue has no source | Inference |
| A5 | Does the tense change here, or does a past tense speak of something not yet seen? | Tense change is a turning-point feature (A1); past-tense verbs for a rescue not yet seen near the end of laments ("prophetic perfects", Melita Theologica 71/1, 2021) | One study (prose) plus teaching |
| A6 | Does this line answer a question asked earlier, resolve an earlier "not", or undercut an earlier assertion? | Theune's turn types: question and answer, concessional, ironic ("turns from making an assertion to undercutting that assertion"), from Structure & Surprise: Engaging Poetic Turns (2007), via the editor's site | Teaching |
| A7 | Does a name appear here for the first time, or a person get recognised? | Recognition is "a change from ignorance to knowledge" (Aristotle, Poetics ch. 11); recognition by name (John 20:16) has no scholarly source read | Inference on teaching |
| A8 | Does the line move from describing to stating or praying (scene to meaning)? | Theune's emblem and descriptive-meditative turns ("an organized description of an object to a meditation on" it) | Teaching |
| A9 | In a fixed form, where does the form put the turn? (sonnet: after line 8, or before the couplet; a song: the bridge, or the last verse) | Volta by form; the bridge's unrhymed line "'targets' sonically to the title" (Pattison, "Structure Creates Expectations") | Teaching |

### B. Finding the key word in a line

| # | Question | Source | Strength |
|---|---|---|---|
| B1 | Which word would lose the line's meaning if dropped? | Readers agree strongly on word importance (concordance 0.89, Switchboard transcripts; "A Corpus for Modeling Word Importance in Spoken Dialogue Transcripts", 2018) | One study (speech) |
| B2 | Which word does a fixed prominence list mark as most stressed? | A per-word lookup table predicted spoken prominence at 80.2% against 83.2% for BERT and 52% by chance ("Predicting Prosodic Prominence from Text with Pre-trained Contextualized Word Representations", 2019; audiobook speech) | One study |
| B3 | In a negative line, what is negated? That word is the likeliest key word, then the negating word | Focus of negation on the negated object or theme about 42.6% of the time, on the negating word about 25.5% (3,544 negations in news text; "*SEM 2012 Shared Task: Resolving the Scope and Focus of Negation") | One study (news) |
| B4 | Is "you" (as object) in the line? Treat it as salient | Billboard hits use more second-person words than non-hits, more so as object (Psychological Science, 2020, via summary) | One study (popularity, not structure) |
| B5 | Is the key word a concrete noun or a name? Prefer it | Professional poems use more concrete words (odds ratio 3.72; "A Computational Analysis of Style, Affect, and Imagery in Contemporary Poetry", 2012); names as key words untested | One study plus inference |

### C. Finding the high point and the close

| # | Question | Source | Strength |
|---|---|---|---|
| C1 | Where does the title (or chief phrase) first come, and where is its last return? Does the last return come after new information? | "one of the main jobs of our lyrics is to deliver the listeners to the title" (BMI, Blume); a repeated chorus after a bridge "would hit differently" (Soundfly); a last stanza that "repeats (or closely echoes) the first" is a closural cue (Poetic Closure, 1968, via summaries) | Teaching |
| C2 | Which line most needs space after it? | "put your most important lines in places that have a little space after them" (Pattison, Sound On Sound interview) | Teaching |
| C3 | What is the strongest line, and is it at or near the end? By default the high point goes in the last stanza or the last return, near its last line, unless A-questions point earlier | "End with your strongest line" (Calvin Institute tips); "the final line or couplet, the final verse is crucial" (Hymn Society GBI Bulletin 163, 1985); a sequential hymn "gathering momentum" (Yale ISM Review 1.1) | Teaching |
| C4 | As a tie-breaker only, does the candidate sit about three quarters to nine tenths of the way through? | Film-plot turning points observed at 11, 32, 51, 74 and 89% of the synopsis (99 films, "Movie Plot Analysis via Turning Point Identification", EMNLP 2019); a theory-position rule found the exact sentence 22% of the time against 41% for the best model and 64% for people; Chinese pop peaks at about 0.73 to 0.78 of song length, in the last third in 79 of 100 (audio-based, preprint) | One study each; transfer to lyrics is inference |
| C5 | Which lines carry evaluation (negatives, modals, repetition, superlatives, quoted speech)? The densest cluster just before the resolution is a high-point candidate | Labov's evaluation devices "suspend" the action before the resolution (via a course summary) | Teaching |
| C6 | Do the closing lines sum up in an unqualified statement, return to the opening, refer to an ending (death, night, rest), or break and then restore the pattern? Mark them as the close, not the turn | Closural cues in Poetic Closure (via summaries); Labov's coda "brings the narration's point of time back to the present" | Teaching |
| C7 | Do the key word's stressed syllable and the high point coincide? | "stressed notes with stressed syllables… The most important words are in the same places" (Pattison, "Perfect Match"); a hymn's text and tune climax together (vector 30, R10) | Teaching |

## Procedure for a design draft (inference, built on the questions above)

1. **Turn line.** Rank lines by A1. Add one vote for each of A2, A3, A5, A6, A7, A8 that is yes. A4 and A9 add half a vote. The top line is the turn candidate; never default to the last line (the last-sentence rule scored 0.146, below random at 0.281, in the story study). If the top two are within half a vote, choose the one A9's form position favours.
2. **Key word of the turn line and of the high-point line.** B3 first if the line is negative; otherwise B1, checked against B2; prefer B5's concrete noun or name when B1 and B2 disagree.
3. **High point.** C3's default, moved earlier only if the turn line is a recognition (A7) or answers the song's question (A6); C4 breaks ties; C7 must hold.
4. **Close.** Lines meeting C6 after the high point are the coda: they take a lower, settled setting, not the summit.
5. **Record each answer and vote in the design file,** so the engine can be checked against the reading, and the reading itself can be tested later.

## Suggestions to the maintainer

- **RV32.1 Give the songwriting session this question set as written, with each answer recorded in the design.** The questions are fixed; the procedure's weights are ours.
- **RV32.2 Code A1 (change from neighbours) as the main turn cue** where it can be computed (feeling words, shared content words, verb tense); it is the only cue with a measured basis.
- **RV32.3 Do not treat "but" alone as a turn (A3).** Require "but I" or "but you" together with a change of verb or address, or "and now".
- **RV32.4 Never default the turn to the last line,** and keep position (C4) as a tie-breaker only.
- **RV32.5 For the key word, use B3 first in negative lines, then B1 and B2.** The prominence list (B2) can be built from the Helsinki Prosody Corpus labels (vector 19; corpus CC BY 4.0, code MIT), checked against the licence before use.
- **RV32.6 Test the question set before relying on it:** on a set of public-domain hymn and song texts, two readers (or the songwriting session and the maintainer) answer the questions separately; report their agreement on the turn line and the key word, and a PREDICTION file sets the agreement needed. In the story study people agreed at κ .729 and found the exact turn 64% of the time; the question set should be judged against that.

## Gaps

- Not read: Theune's book itself (only the editor's site); Poetic Closure in full (summaries only); Westermann's Praise and Lament in the Psalms (so the "waw adversative" is not cited); Brueggemann's The Message of the Psalms; Labov and Waletzky 1967; the historical-present paper in full; Pattison's books on title placement, derived choruses and tense; Davis, Webb, Wren, Daw, Pratt Green, Duck; Routley on hymn climax; a 2016 paper on processing effort and poetic closure (bot check); several lyric-sentiment papers.
- Not found: any count of turns in lament psalms or sonnets; any computational volta detection; any measured study of whether names, person shifts or resolved negations mark a turn; any keyword-extraction study on poems or lyrics against readers; any lyric-text study of verse against chorus.
- Licences: the film-plot, prominence, negation and story data sets state no licence in their papers (the Helsinki corpus is CC BY 4.0 per vector 19).
- Every web source was read through a summarising tool; check against the originals before any figure enters a rule. No Hymnary.org or TheSession data were used. Notes (outside the repository): `/home/claude/research_notes/Reading the turn from the words/` (`volta_and_closure.md`, `computational_cues.md`, `song_and_hymn_craft.md`).
