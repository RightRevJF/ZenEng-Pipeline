# Research vector 12: learning a style from little data, and staying original

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV12.k. Builds on vectors 5 and 9 in this folder. Not legal advice.

## For Jason

A few hundred songs is enough to build a working style model of the kind the engine uses: the standard melody models were first built and tested on 91 to 566 melodies per style, and one trained on just 95 chorales matched listeners' expectations closely. The sensible plan for 3/4 and 6/8 is to learn pitch habits from all the songs the project has, in any metre, and rhythm habits from each metre on its own, since the pitch habits largely carry across and the rhythm ones do not. The real risk with small data is copying: one well-known computer composer, trained too long, produced passages that matched its training music almost exactly, so the engine needs an originality check against its own training songs before any song leaves it. Simple melody-matching measures agree with past court decisions about 70 to 90 percent of the time, but only on 17 to 40 cases, and the popular "seven notes" or "four bars" rules have no source at all. Any song meant for sale should still have a person, and if needed a lawyer, look at anything the check flags.

## Why this vector

Real 3/4 and 6/8 songs with labels number in the hundreds (the chords-by-section report on `chords-by-section`), against tens of thousands in 4/4. The engine's judges and writers depend on style models built from those songs. This vector asks how much data such models need, what can be borrowed from 4/4, and how to make sure the engine does not reproduce the songs it learned from.

Labels: MEASURED, THEORY, OUR INFERENCE. Every source was read through a summarising fetch tool, a few as abstracts or second-hand (marked); check figures against the originals before they enter a rule. The shared search budget ran out during this round, so several named sources were not reached (listed under Gaps). Notes (outside the repository): `/home/claude/research_notes/Small data and originality/` (`markov_data_needs.md`, `transfer_small_data.md`, `originality.md`).

## What the evidence says

### How much data a style model needs

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Best pitch model (long-term plus short-term, PPM*, escape C, interpolated) averaged 2.479 bits per note, from 2.106 (German children's songs) to 2.681 (Chinese folk); better smoothing cut cross-entropy about 15% from a Conklin-and-Witten emulation (2.923) | 8 folk and chorale datasets | 91 to 237 melodies each | [Pearce 2005 thesis](https://core.ac.uk/download/42628558.pdf) | MEASURED | Via summariser, windowed |
| With a fixed order limit, the long-term model was best at order 2 and the short-term at order 4 to 5; entropy-weighted combination best near b = 2 | Same | Same | Same | MEASURED | Via summariser; table cells partly unreadable |
| Metre viewpoints added little to pitch prediction (about 0.007 bits); a `pulses` viewpoint is needed because bar length alone cannot tell 3/4 from 6/8 | Bach chorales | 185 | Same | MEASURED; THEORY | Via summariser |
| A model trained on 95 chorales explained 63% of listeners' entropy (R = .80); trained on 903 melodies, expectancy fits reached R = .85 and .91 | Betting and rating data | 95; 903 | [Pearce & Wiggins 2006](https://research.gold.ac.uk/1001/2/COM_2006-Pearce-Wiggins.pdf) | MEASURED | Via summariser |
| Adding the within-song model gained 0.135 bits (long-term 2.614, short-term 3.147, combined 2.479); Markov models learned faster than the neural model tested | Pearce's datasets | 2,691 to 11,056 notes each | [Cherla et al. 2015, ISMIR](https://www.ismir2015.uma.es/articles/140_Paper.pdf) | MEASURED | Via summariser |
| Memory decay improved chord prediction by about 1.5 to 1.9 bits | Billboard, jazz, Bach | 739 songs; 370 chorales | [Harrison et al. 2020, PPM-Decay](https://pmc.ncbi.nlm.nih.gov/articles/PMC7668605) | MEASURED | Via summariser |
| The MIT-licensed `ppm` R package implements PPM and PPM-Decay; IDyOM's licence was not confirmed from its wiki | Software | — | Same | MEASURED (fact) | Via summariser |

No published learning curve (bits per note against training size) with numbers was found, nor any model comparison of 3/4 or 6/8 corpora against 4/4.

### Borrowing from 4/4, and small-data training

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Tonal stability is higher on beat 1 than elsewhere, but only weakly (4.351 against 3.985); the data may be major-key 4/4 only | Classical corpus | 59,614 notes | [Prince & Schmuckler 2014](https://researchportal.murdoch.edu.au/esploro/outputs/journalArticle/The-tonal-metric-hierarchy-A-corpus-analysis/991005541603407891); EMR commentary | MEASURED | Abstract; commentary via summariser |
| Augmentation (transposition, ±5% speed, instrument shuffles) cut a Transformer's perplexity from 3.50 to 2.74; pretraining on Lakh cut it further to 2.46, with no significant gain in listener judgment | Game-music corpus | About 46 hours | [LakhNES](https://ar5iv.labs.arxiv.org/html/1907.04868) | MEASURED | Via summariser |
| Pretraining then fine-tuning beat training from scratch on most style measures, with 161 to 307 pieces per composer | Composer styles | 54 listeners | [arXiv 2506.17497](https://arxiv.org/html/2506.17497v1) | MEASURED (pretraining corpus source unnamed) | Via summariser |
| Fine-tuning on 173 songs matched best at epoch 15 of 65; later checkpoints looped | Guitar-tab corpus | 173 | [ProgGP](https://arxiv.org/html/2307.05328v1) | MEASURED | Via summariser |
| Style-targeted augmentation cut distance from a target rhythm style about 30% | Drum patterns | 256 test examples | [ClaveNet](https://par.nsf.gov/servlets/purl/10571877) | MEASURED | Via summariser |

### Copying and originality

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Originality score (1 − closest match to any training passage, after transposition and time shift): held-out real music scored 0.699; a Music Transformer fell below the human range, its worst case 48.8% at the usual stopping point and 9.9% when trained longer; a Markov model stayed inside the range | String quartets; piano performances | 71 movements; 962 performances | [Yin et al. 2022](https://eprints.whiterose.ac.uk/190005/1/Yin2022_Article_MeasuringWhenAMusicGenerationA.pdf) | MEASURED | Via summariser |
| Motifs repeated often in training are copied more; augmentation and top-k sampling reduce it | Transformer symbolic models | — | [Inaba & Inui, NeurIPS 2025](https://neurips.cc/virtual/2025/loc/san-diego/123788) | MEASURED (qualitative) | Abstract only |
| A combined melodic-similarity measure explained 92% of expert similarity ratings | Melody variants | 14 melodies, expert raters | [Müllensiefen & Frieler 2004](https://archives.ismir.net/ismir2004/paper/000178.pdf) | MEASURED | Via summariser |
| Algorithms matched court decisions 90% (18 of 20; commonness-weighted), 80% (percent melodic identity, 16 of 20) and 71 to 75% (17 and 40 cases); fitted identity cut-offs were 44.6 to 50%; lay listeners matched 49 to 58%, and lyrics alone were at chance | US and other court cases | 17 to 40 cases | [Yuan et al. 2023](https://research.gold.ac.uk/34160/1/651eb52a5f2e8.pdf); [ISMIR 2020](https://program.ismir2020.net/static/final_papers/28.pdf); [Savage et al. 2018 summary](https://www.copyrightevidence.org/wiki/index.php/Savage,_Cronin,_Müllensiefen_and_Atkinson_(2018)) | MEASURED (the 90% second-hand) | Via summariser |
| In the Sheeran appeal, the chord progression and harmonic rhythm were argued and held too commonplace; a four-note figure was held unoriginal in a 1976 case | Court opinions and commentary | — | [Second Circuit opinion](https://ww3.ca2.uscourts.gov/decisions/isysquery/90db62ac-ba87-4088-a432-d46ab3098d6e/1/doc/23-905_opn_.pdf); [UBC commentary](https://iplaw.allard.ubc.ca/2023/12/03/four-notes/) | THEORY (court's words) | Via summariser |
| No source supports a fixed note-count rule; experts say it depends; the Copyright Office treats short phrases of a few notes as not copyrightable | Law review and practice | — | [Iowa Law Review](https://ilr.law.uiowa.edu/sites/ilr.law.uiowa.edu/files/2023-03/A5_Nicolas_0.pdf) | THEORY | Partly read |
| A piano-roll similarity measure separated 1 to 8 bars of planted copying, needing a one-bar window; an audio tool detected planted copies of about 1.5 s | POP909 and Pop1K7; Spotify previews | 4,000 per level; about 120,000 | [SSIMuse](https://arxiv.org/html/2509.13658v1); [MiRA](https://arxiv.org/html/2407.14364v1) | MEASURED | Via summariser |

## Suggestions for the maintainer

- **RV12.1 Run the project's own learning curve.** Train on 25, 50, 100, 200 and all songs; test on held-out songs with 10-fold cross-validation; plot bits per note for 3/4 and 6/8 separately. Supported (enough data) if the curve flattens below about 0.02 bits per doubling before the full set.
- **RV12.2 Start from Pearce's small-data settings.** Long-term model PPM*, escape C, interpolated; short-term model escape X with update exclusion; entropy-weighted combination near b = 2. Supported if they beat order-2-limited and backoff versions on the project's songs.
- **RV12.3 Report long-term, short-term and combined separately.** Expect the combination to gain about 0.1 to 0.15 bits; a larger gain in the small 3/4 and 6/8 sets than in a pooled set would show the short-term model carrying thin data.
- **RV12.4 Pool pitch, split rhythm.** Train interval, scale-degree and contour components on all metres; train onset, duration, phrase-length and harmonic-rhythm components on each metre. Supported if the pooled pitch model is no worse than a 3/4-only one while a pooled rhythm model is clearly worse.
- **RV12.5 Back off, don't choose.** Let the 3/4 rhythm model back off to an all-metre model where its data are thin. Supported if the blend beats both on held-out songs.
- **RV12.6 Encode metre with pulses.** Link metrical position with duration so 3/4 and 6/8 contexts stay apart; do not make 3/4 data by stretching 4/4.
- **RV12.7 Treat tiny gains as unproven.** Test viewpoint gains with paired tests across folds; anything under about 0.01 bits at a few hundred songs is noise until it repeats across splits.
- **RV12.8 An originality score on every output.** Yin et al.'s score at four-bar and phrase windows against the engine's own training corpora (the highest-risk reference set), with a 95% band from held-out real songs compared with the same corpora. Report each song's worst window; flag any below the band.
- **RV12.9 A melodic screen, calibrated on the engine's own baseline.** Transposition-invariant interval n-gram matching weighted by how common each pattern is, plus percent melodic identity, plus a riff and chord-with-rhythm screen. Calibrate thresholds on planted copies and unrelated same-style pairs; do not borrow the court-fitted 45 to 50% cut-offs or any note-count rule.
- **RV12.10 People review the flags.** Every flag, and every song meant for sale or publication, goes to human review (and legal review where needed), since the algorithms match past decisions only 70 to 90% of the time on small samples and non-musical factors decide cases. Check licences before reusing GPL code; the MIT-licensed `ppm` package or the project's own code avoids the question.

## Gaps

The search budget ran out during this round, so these were not reached: Conklin and Witten 1995 in full; Pearce 2018; Hedges and Wiggins 2016; corpus comparisons of 3/4 and 4/4 pitch statistics (Essen by metre, Temperley's *Music and Probability*); MusicBERT, MuseCoco, FIGARO and Anticipatory Music Transformer small-data results; full texts of Müllensiefen and Pendzich 2009 and Cason and Müllensiefen 2012; the Skidmore, Gray and Williams opinions; reference-set licences (Lakh, POP909, Hooktheory, Essen, KernScores). One pretraining corpus (arXiv 2506.17497) has an unnamed folk source that could include TheSession material; its figures should not be used as baselines.
