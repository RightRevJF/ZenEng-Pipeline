# Research vector 51: music chosen from the words

29 November 2026. Chosen by this window under the standing instruction. It serves the maintainer's 14:16 rule ("The next proof is on lyrics the engine has not seen") and the design proposer (`songs/DESIGN_PROPOSER.md`), which drafts a design from a lyric.

This vector asks how a lyric's own words should choose its metre, line span, pickup, tempo, mode and register, by mechanism, with no reference to any song. Research only; nothing in the engine was touched. Builds on vectors 22 (tune and text pairing), 26 (tempo by metre), 32 (D3: reading the turn), 36 (D7: words on notes) and 44 (N2). Items are numbered RV51.k.

Strength marks: **measured** (full text, or most of it), **abstract** (measured, read only in abstract or secondhand), **theory**, **inference**.

## For Jason

When people speak in time to a beat, their stresses settle at halves and thirds of the beat and nowhere between, even when asked to aim elsewhere. That is the best evidence that a stress interval divides in two or in three. So a lyric with one light syllable between stresses wants duple time, and two light syllables want triple. A mix of one and two fits a compound metre like 6/8, which holds either in a beat. Folk verse is overwhelmingly built on lines of four beats, with three-beat lines implying a silent fourth.

For the feeling, the words carry valence (happy or sad) better than the music's audio does, so the lyric is a good guide to mode. Tempo mostly sets how stirred a song feels, mode how bright or dark, and the two combine almost independently. At slow tempi mode decides the feeling most, and major at a slow tempo is the setting that most often gives the bittersweet, happy-and-sad mix. Sad songs are liked because they move people, and being moved carries all of that liking. Register is a weak cue to feeling, so the singer's comfort should set it.

## The mechanisms

| # | Mechanism | Evidence | Strength |
|---|---|---|---|
| M1 | **A stress interval divides in two or three** | Speech cycling: 8 speakers, 8,640 tokens; targets spread evenly from 0.20 to 0.80 of the cycle, yet final stresses clustered near 1/3, 1/2 and 2/3; explained by oscillators coupled at 1:2 or 1:3 (Cummins and Port 1998, via Port's review) | Measured; theory for the account |
| M2 | **Stress and metre each lengthen a sung syllable, and misplaced stress costs understanding** | Lengthening by linguistic and by musical accent were independent (Palmer and Kelly 1992: F(1,9) = 18.0 and 23.5; F(1,11) = 86.7 and 13.4). Stress-matched words recognised 183 of 216 against 163 of 216 (Johnson, Huron and Collister 2014, N 27). Misaligned sung sentences weakened beat tracking in the EEG (p .002) and slowed word recognition (p .009) (Frontiers in Psychology 2011, N 16) | Measured |
| M3 | **Setters avoid long gaps more than mismatched stress** | Hayes 2005: the rules against three empty positions in a row and against an empty strong position rank above stress matching | Theory (a fitted grammar) |
| M4 | **Popular verse is built on four-beat lines** | Attridge: "almost all nursery rhymes, ballads, hymns, and other forms of popular verse and song" are four-beat; three-stress lines imply a silent fourth beat. Quatrain shapes 4444 (203) and 4343 (188) common, 4333 "completely out" (Hayes and MacEachern, from a teaching handout) | Theory plus a count |
| M5 | **Unstressed syllables before the first stress fill the line's opening weak positions** | 1,028 Appalachian songs: pickups fill the weak positions at the line's start; when there are too many, they take positions from the end of the previous line, which 10.4% of songs do (Hayes and MacEachern 1996). Only 1 of the 1,028 is ternary at two grid levels | Measured |
| M6 | **Tempo sets arousal first; mode sets valence; they add** | Children use tempo by age 5, mode from 6 to 8 (Dalla Bella et al. 2001, abstract). Weights: tempo partial η² .83 against mode .62 (Hunter et al. 2010, N 49); mode's unique variance .29 against tempo's .14, and for sadness .54 against .21 (Eerola et al. 2013). The two combine additively: no one of 84 interactions survived correction (Eerola 2013; Ramos et al. 2011). Mode matters more for sadness at slow tempi (Hunter 2008, F 21.91 and 10.67) | Measured; weights differ by study |
| M7 | **Fast is not the same as happy** | Faster tempo made major melodies happier and minor ones angrier (Webster and Weir 2005, via Ramos et al.) | Abstract |
| M8 | **The words carry valence better than the sound** | Lyrics alone predicted valence at R² .61 and arousal at .59; a cited audio-only study reached .58 for arousal but .28 for valence (Malheiro et al. 2018; not directly comparable, the authors say). Lyrics beat audio in 7 of 18 mood categories, audio won 1 (Hu and Downie 2010, 5,296 songs, abstract). Words sung over minor chords scored slightly lower in valence (about 6.16 against 6.28; Kolchinsky et al. 2017, 86,627 songs) | Measured |
| M9 | **Conflicting cues give mixed feeling, most of all major and slow** | Mixed happy-sad scores 0.80 against 0.57 and 1.20 against 0.86 for conflicting cues; slow tempo raised the mixing, major-slow the strong case (t 5.04) (Hunter et al. 2008, N 40 twice). Mixed perception outran mixed feeling (η² .33 against .17; Hunter 2010) | Measured |
| M10 | **Sadness is liked through being moved** | Liking and being moved r .69; being moved fully carried the link from sadness to liking (indirect effect .30, CI .25 to .34; Vuoskoski and Eerola 2017, N 308) | Measured |
| M11 | **Register is a weak cue for sadness** | Minor themes about 0.65 semitones lower after correction, "weak" (Huron 2008, 9,788 themes); register's unique variance for sadness .01, more for fear (.15) and for happy and peaceful (higher) (Eerola 2013). Lower pitch rated more pleasant in one study (Ilie and Thompson 2006, abstract), against Eerola | Measured, conflicting |

## Rules that follow (inference unless marked)

### Metre, span and pickup

| # | Rule |
|---|---|
| W1 | Count the unstressed syllables between stresses in every line of the lyric (vector 36's stress reading). If at least three-quarters of gaps are 1, set duple time. If at least three-quarters are 2, set 3/4 or 6/8. If they mix 1 and 2, set 6/8 or 12/8, where a beat holds one or two light syllables. Thresholds ours; basis M1, M5 |
| W2 | A gap of 0 (two stresses side by side) lengthens the first stressed syllable to fill its beat. A gap of 3 or more promotes one light syllable to a beat, the one with the most secondary stress. Basis M3 |
| W3 | Ternary at one level only: no metre that divides in three at two levels (as 9/8 of triplets would). Basis M5 |
| W4 | Each line gets four beats. A three-stress line gets a silent fourth, as a rest or a held note. Reject stanza shapes like 4333. Basis M4 |
| W5 | Unstressed syllables before a line's first stress are a pickup, placed at the end of the previous line's last bar, never across a stressed syllable of that line. Basis M5 |
| W6 | Where W1 to W5 would leave a strong beat empty or three light positions in a row, prefer moving a stress off its beat. A long gap costs more than a displaced stress. Basis M3 |

### Aim, tempo, mode and register

| # | Rule |
|---|---|
| F1 | Score each stanza's valence and arousal from the words (a validated word-norm lexicon such as NRC VAD, over 55,000 terms, read as an average and as the change across the stanza), alongside the design's own reading (vector 32). Basis M8 |
| F2 | Tempo from arousal; mode from valence. Low arousal: slow, and let mode decide between tender (major) and sad (minor). Negative with high arousal (protest, anger): faster and minor. Positive with high arousal: faster and major. Basis M6, M7 |
| F3 | Bittersweet (sad but hopeful): slow and major, or a minor verse turning to a major refrain at the turn. Aim at "moved", not at the most sadness. Basis M9, M10 |
| F4 | Register from the singer's comfortable range first (vector 44, V3), not from feeling. Use a rise in register to mark the turn, and low register only for dread or fear. Basis M11 |
| F5 | Place the turn where the words' valence or arousal changes most sharply across lines, and check it against the design's reading (vector 32). Basis M8 |

## Where bending has worked

- **Syncopated stress in rock:** 22.8% of stressed syllables are syncopated at the eighth-note level, 77% of them arriving early, against 0 of 602 in nineteenth-century songs (80 songs, 23,129 notes). The grid holds and the stresses lean ahead of it. For a congregational form, vector 47's R6 still applies.
- **Duple text in 6/8, set long-short,** is the safe lilt (inference; no listener test found).
- **A sad text over bright music:** the evidence is unclear. Ali and Peynircioğlu 2006 found lyrics darken happy music and deepen sad music, but a 2024 replication (N 104) disagreed on several variables. Karbanova and Cui 2026 found a mismatch raised arousal, not that it deepened feeling.

## Suggestions to the maintainer and the songwriting session

- **RV51.1 Give the design proposer W1 to W6 as the first step from a lyric:** metre, span and pickups read from the stress pattern, printed with the gap counts so the writer can see why.
- **RV51.2 Give it F1 to F5 as the second step:** a valence and arousal score per stanza, then tempo, mode, register and the turn's place, each printed with its basis. The writer's intake answers override.
- **RV51.3 Pre-register a check before using W1:** on lyrics whose metre the writer has chosen by hand, the rule's metre should match the writer's more often than a pass level set in advance.

## Gaps

- **Not found:**
  - any study giving speakers or singers texts of different foot types and recording which metre they chose;
  - any English corpus count of pickup lengths;
  - any listener comparison of one text set in duple against triple;
  - any study scoring new lyrics for feeling and testing listeners on music matched to them;
  - any controlled sad-over-happy pairing with effect sizes;
  - a usable source on the singer's cost of register by feeling.
- **Not read:**
  - Dell and Halle 2009 (paywalled).
  - Kiparsky's modular metrics (abstract).
  - Burling 1966 and Attridge in full.
  - Hayes and Kaun 1996.
  - De Castro Arrazola 2018 (abstract page).
  - Gagnon and Peretz 2003, Webster and Weir 2005, Ali and Peynircioğlu 2006, Ma et al. 2024, Ilie and Thompson 2006, Stratton and Zalanowski 1994 (abstracts or secondhand).
  - Warriner et al. 2013 (title only; three sites refused access).
  - ANEW pages.
- **Discrepancy:** Hayes's paper gives 364 lines, his web page 346.
- **Method:**
  - Every page was read through a summarising tool; check figures against the originals before any enters a rule.
  - No TheSession, Hymnary.org or McBride et al. data; Consensus not used.
  - Notes (outside the repository): `/home/claude/research_notes/Music chosen from the words/` (`metre_from_the_words.md`, `feeling_to_tempo_mode_register.md`).
