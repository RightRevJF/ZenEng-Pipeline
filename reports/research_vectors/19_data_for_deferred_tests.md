# Research vector 19: data and tools for the tests the plan put off

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV19.k. This vector goes back over section 5 of `17_test_plan.md` ("Dropped or deferred") and looks for the data or tools each deferred item was waiting on.

## For Jason

The 6/8 floor of 0.40 no longer has to wait. A free collection of 19th-century art songs (OpenScore Lieder, CC0) has 335 English songs with every syllable written under its note, about 45 of them in 6/8 and 73 in 3/4, and with the Open Hymnal that is enough for a first count of stressed syllables on strong beats in triple time. A large Dutch folk-song collection already marks word stress and beat strength on every note, with about 1,850 songs in 6/8, but its licence allows research only. No free, computer-readable copy of the Genevan or Sacred Harp tunes exists, though a list of the 554 Sacred Harp songs with their metres does, and fasola.org says it will share its song-leading records if asked, which is your call. No tool reads the rise and fall of spoken English from text with checked accuracy, but an open speech model with a licence fit for a paid app (Kokoro) predicts a pitch curve from text before it makes any sound, and that curve could stand in for one. The only data with instruments on separate parts and verse and chorus marked comes from Lakh MIDI and has no licence file, so it stays research-only until its authors say otherwise.

## Why this vector

Vectors 1 to 18 produced 159 measures. The plan in vector 17 put about sixteen of them aside because the data or tools were missing. Several of those touch the project's centre: stress on beats in 3/4 and 6/8 (RV4.4), melody against speech (RV10.1, RV10.2), the build of an arrangement by section (RV6.5 to RV6.8), and which hymn tunes last (RV11.6, RV11.7, RV11.9). This vector asks whether the missing pieces now exist under usable licences.

Labels: MEASURED (counted this session from an index or metadata, or read in a file), THEORY (stated by a source), OUR INFERENCE. Web pages were read through a summarising fetch tool; licence files, READMEs and indexes were read word for word from shallow clones. Counts were metadata only (time-signature tags, lyric presence, section-marker text); no melody, chord or stress was analysed. Several pages were blocked by permission timeouts (listed under Gaps). Notes (outside the repository): `/home/claude/research_notes/Data for deferred tests/` (`lyric_aligned.md`, `hymn_data.md`, `prosody_tools_and_arrangements.md`).

## What the evidence says

### 1. Words under notes in 3/4 and 6/8 (for RV4.4)

| Source | What it holds | 3/4 | 6/8 | 12/8 | Licence (quoted or stated) | Paid app? | Label |
|---|---|---|---|---|---|---|---|
| [OpenScore Lieder](https://github.com/OpenScore/Lieder), English subset | 335 English art and parlour songs (of 1,462), MusicXML with `<lyric>` on every voice note | 73 opening, 61 single-metre | 45 opening, 35 single-metre | 2 opening, 1 single-metre | "These scores are released under Creative Commons Zero (CC0)" | Yes | MEASURED (counts from index and files); licence THEORY |
| Open Hymnal (held) | 301 ABC hymn settings, words under notes | 48 | 6 | 0 | Public domain (not re-checked this round) | Yes, if confirmed | MEASURED |
| Meertens Tune Collections MTC-FS-INST-2.0 (held) | 18,109 Dutch folk songs, 8,961 with lyrics; every note carries `lyrics`, `wordstress`, `beatstrength`, `timesignature`, `phoneme`, `melismastate` | 826 single-metre with lyrics | 1,857 single-metre with lyrics | 15 | CC BY-NC-SA 3.0 (local licence file) | No, research only | MEASURED |
| MTC-ANN-2.0.1 (held) | 360 annotated songs, probably overlapping FS-INST | 47 | 90 | — | As above | No | MEASURED |
| Hooktheory raw (held) | Lyrics field exists, but only 86 of 26,175 clips hold text, by line, not under notes | 2 clips with text in meter code (3,1) | 1 in (6,1) | 0 | CC BY-NC-SA 3.0 | No | MEASURED; meter-code mapping unconfirmed |
| [DALI](https://github.com/gabolsgabs/DALI) | 5,358 tracks, notes and text aligned to audio time; no bars or time signatures | — | — | — | CC BY-NC-SA 4.0, on request | No | THEORY |
| Yu et al. lyrics–melody set (Lakh-derived) | 12,197 songs, syllable per note, "does not contain bar information" | — | — | — | Code MIT; data licence "will be updated" | Unclear | THEORY |
| TeleMelody / SongMASS | 4/4 only | 0 | 0 | 0 | Not released | No | THEORY |
| PDMX | `has_lyrics`, `n_lyrics` columns; no time-signature column | not counted | not counted | — | CC BY 4.0; 12.29% licence conflicts | Yes, no-conflict subset | THEORY |
| [CMU Pronouncing Dictionary](http://www.speech.cs.cmu.edu/cgi-bin/cmudict) | Stress marks per word, the stress source | — | — | — | "completely unrestricted" for research or commercial use | Yes | THEORY |

OUR INFERENCE: OpenScore Lieder plus Open Hymnal give roughly 41 to 51 English songs in 6/8 and 109 to 121 in 3/4, all usable in a paid app. That supports a small first count of stressed syllables on strong beats in triple time. 12/8 stays at one or two songs. MTC is the large cross-check with stress already coded, but in Dutch and research-only. Lieder are art songs with piano, not hymns or pop, so a figure from them is a figure for that style.

### 2. Hymn tunes as notes, and which ones lasted (for RV11.6, RV11.7, RV11.9)

| Source | What it holds | Count | Licence | Paid app? | Label |
|---|---|---|---|---|---|
| Genevan Psalter melodies ([genevanpsalter.com](https://www.genevanpsalter.com)) | The tunes themselves; no confirmed notation files | 126 melodies (site); 125 (Wursten, Schotanus) | "All the music of the Genevan psalter is in the Public Domain." | Yes, if we encode them | THEORY |
| CPDL Goudimel psalter (Biebricher edition) | One 60-page score | — | "Copyright: Personal" (not CPDL's open licence) | Ask editor | THEORY |
| edjw/Sacred-Harp-datasets (GitHub) | Index of the 1991 and 2025 Denson books, built from fasola.org indexes; no notes | 1991: 554 rows (3/4 41, 6/8 27, 6/4 48; 407 dated 1930 or earlier). 2025: 590 rows (3/4 41, 6/8 23; 403 dated 1930 or earlier) | No licence file | Ask | MEASURED |
| fasola.org lead statistics and minutes | Per-song leading counts 1995–2025; yearly minutes as PDFs | — | "Copyright © 1995-2025 Sacred Harp Musical Heritage Association"; site says it will "make the raw data available" on request | Ask | THEORY |
| Will Fitzgerald's 2002 convention counts (entish.org) | Per-song leading counts | about 557 rows | CC BY 1.0 | Yes | THEORY |
| shapenote.net | Notation files (.mus, perhaps MusicXML) | — | No licence statement | Ask | THEORY |
| CCEL Hymnary | Hymn files | not counted | "free to use in any manner: download, copy, modify, use, distribute, publish, and perform" | Yes | THEORY |
| Cyber Hymnal / NetHymnal | Bulk ZIPs of "our public domain MIDI files" | — | Commercial use not stated | Unclear | THEORY |
| Kelley's Cyber Hymnal corpus | 1,582 MIDI, about 15,000 chords | — | No licence; not shared | No | THEORY |
| Mutopia hymns | LilyPond and MIDI | at least 10 | CC BY-SA, CC BY, public domain, MutopiaBSD | Yes, with attribution | THEORY |
| kulp/eog (Echoes of Grace) | 392 LilyPond files | 392 | Maintainer disclaims copyright; some tunes may still be copyrighted | Check per tune | THEORY |
| English Hymnal 1906, Hymns Ancient & Modern | Scans only (IMSLP); a transcription project is login-gated | 744 hymns (EH) | Public domain scans | Encode ourselves | THEORY |
| LDS hymn usage (hymnstats.joeystanley.com) | Usage counts across meetings | 111,308 meetings, 3,297 wards (site's own summary says "over 25,000", a conflict) | "Copyright 2024, Joey Stanley"; data not in repo | No | THEORY |

THEORY (US law, not checked here): works published in 1930 or earlier are public domain in 2026. The Denson books are copyrighted as compilations, so notes for the old songs should come from public-domain printings (for example the 1911 edition), not from the 1991 book.

OUR INFERENCE: no open table of tune frequency across hymnals exists outside Hymnary and the Hymn Tune Index. The one test that needs no permission is Sacred Harp: outcome from Fitzgerald's CC BY 2002 counts, joined on song number to the edjw index, notes encoded from public-domain scans of the pre-1931 songs. A second outcome is free: which 1991 songs were dropped from the 2025 book. The full 31 years of lead counts would need fasola.org's raw data on request.

### 3. Spoken pitch from text (for RV10.1, RV10.2)

| Tool | What it gives | Accuracy against human labels | Licence | Offline | Paid app? | Label |
|---|---|---|---|---|---|---|
| [Kokoro-82M](https://github.com/hexgrad/kokoro) | Predicts a pitch curve (`F0_pred`) and durations from text before audio is made (`kokoro/model.py`) | Not reported | Code "Apache License Version 2.0"; README says "Apache-licensed weights" | Yes, 82M parameters | Yes (weights and phonemizer licence still to check) | MEASURED (code); THEORY (weights) |
| [StyleTTS2](https://github.com/yl4579/StyleTTS2) | Same pitch predictor | Not reported | MIT | Yes | Yes | MEASURED |
| FastSpeech2 (ming024) | `pitch_predictor` | Not reported | MIT | Yes | Yes | MEASURED |
| [Helsinki Prosody Corpus and predictor](https://github.com/Helsinki-NLP/prosody) | Prominence 0/1/2 per word (not per syllable, no direction); train it yourself | BERT 83.2% two-way, 68.6% three-way, against a per-word majority baseline of 80.2%; labels are themselves automatic | Code MIT; corpus CC BY 4.0 | Yes | Yes | THEORY (accuracy); MEASURED (code licence) |
| AuToBI | Pitch accents and phrase boundaries; needs audio and word timings | Accent 73.5%, boundary 90.8%, tested on a different corpus from training | Apache 2.0 | Yes | Yes | THEORY (accuracy) |
| Wavelet Prosody Toolkit; CREPE | Prominence from audio; pitch from audio | — | MIT; MIT | Yes | Yes | MEASURED |
| Parselmouth (Praat); eSpeak NG; Piper (new) | Pitch from audio; rule-based speech | — | GPL-3.0 | Yes | Awkward (separate program only) | MEASURED |
| Coqui TTS; MaryTTS; Festival | Speech with intonation | — | MPL 2.0; LGPL-3.0; permissive Edinburgh licence | Yes | Yes, with care | MEASURED |

OUR INFERENCE: nothing gives a checked per-syllable rise or fall from English text. The best route is Kokoro's predicted pitch curve, averaged over each syllable's predicted duration into rise, fall or level. Before any rule rests on it, the curve should be checked against a small set of human-labelled sentences (for example ToBI-labelled speech), and that check is itself a study with its own PREDICTION file.

### 4. Instruments on separate parts, with sections marked (for RV6.5 to RV6.8)

| Source | What it holds | Count | Licence | Paid app? | Label |
|---|---|---|---|---|---|
| Segmented Lakh MIDI Subset (SLMS; arXiv 2509.16566) | Section markers keyed to Lakh MIDI file IDs; annotations only | 6,134 loose, 6,048 strict; 5,148 with "verse" or "chorus/refrain" marker text; verse 5,009, chorus 3,541, intro 1,306, outro 675, bridge 653, solo 575, pre-chorus 106; median 9 markers per file | No LICENSE file; README asks only for citation | Ask authors | MEASURED |
| SLMS bar lengths | Rough metre from bar lengths | mostly 4-beat 3,678; mostly 3-beat (3/4 or 6/8, can't be told apart) 1,438; mostly 2-beat 842 | — | — | MEASURED; the 23% three-beat share looks high for pop and needs checking against the MIDI |
| [Lakh MIDI](https://colinraffel.com/projects/lmd/) | 176,581 files (45,129 matched) | — | "distributed with a CC-BY 4.0 license"; files scraped from the web, attribution "not feasible"; a mirror says CC BY-NC-SA 4.0 | Risky | THEORY |
| Slakh2100 | 2,100 Lakh songs, separate MIDI and audio per instrument, no sections | 2,100 | CC BY 4.0 (inherits Lakh's problem) | Risky | THEORY |
| PDMX; SPDMX | Many multi-part scores (`n_tracks`); SPDMX 88,403 multitrack songs; no sections | — | CC BY 4.0 | Yes (no-conflict subset) | THEORY |
| POP909 | Melody, sub-melody, piano only | 909: 3/4 28, 6/8 23, 9/8 1 | MIT | Yes | MEASURED |
| MusicNet | 330 classical recordings, MIDI | 330 | CC BY 4.0 | Yes | THEORY |
| Symbolic Orchestral Database; MetaMIDI; GiantMIDI-Piano | — | — | No licence; research-only "will not share nor distribute"; disclaimer only | No | THEORY / MEASURED |

OUR INFERENCE: SLMS on Lakh is the only source that fits RV6.5 to RV6.8 as written. It can carry research counts now; nothing from it should enter a paid Luthier until the SLMS authors grant a licence and Lakh's underlying rights are settled. PDMX's multi-part scores could give a licence-clean texture count, but they would need section labels added by rule (for example, repeated-material detection), which is a method choice the maintainer should make.

## Suggestions to the maintainer

- **RV19.1 Move RV4.4 from deferred to Bundle E, small sample.** Count stressed-syllable-on-strong-beat rates in 3/4 and 6/8 on OpenScore Lieder (English, CC0) plus Open Hymnal, with CMU dictionary stress. Before the join, state in the PREDICTION file the number of songs per metre (about 41 to 51 in 6/8, 109 to 121 in 3/4) and the smallest difference from 0.40 that can be detected at that size. Keep the 0.40 floor until the result is in.
- **RV19.2 Use MTC as a research-only cross-check for RV4.4.** Its `wordstress` and `beatstrength` fields are already note by note, with about 1,850 single-metre 6/8 songs. A rule may be suggested by it but must be confirmed on the CC0 English set before it ships (the plan's licence rule).
- **RV19.3 Split the Lieder vocal line from the piano by part, and use only songs that stay in one time signature.** The counts above come from tags across all parts; the PREDICTION file should name the part-selection rule.
- **RV19.4 Start the hymn-survival test on Sacred Harp, with no permissions needed.** Outcome: Fitzgerald's CC BY 2002 leading counts. Second outcome: dropped from the 1991 book in 2025, yes or no. Join on song number to the edjw index. Notes: encode the pre-1931 songs from public-domain printings, never from the 1991 book.
- **RV19.5 Decide whether to ask fasola.org for its raw lead data, and whether to ask edjw for a licence on the index.** Both are one email each. This is Jason's call; no one has been contacted.
- **RV19.6 Encode the 125 Genevan melodies by hand from a public-domain printing,** if the Genevan test (RV11.6) is still wanted. The tunes are public domain; no open machine-readable copy was found. About 125 short tunes is a modest encoding job, and the popularity figures in Schotanus et al. would need asking for.
- **RV19.7 Before RV10.1 or RV10.2 is revived, run a check study of Kokoro's predicted pitch against human-labelled speech.** Pass level and the agreement needed (for example, rise-or-fall agreement per syllable at least as good as AuToBI's 73.5% accent detection) go in the PREDICTION file first. If it fails, RV10.1 and RV10.2 stay deferred.
- **RV19.8 Allow SLMS on Lakh for research counts on RV6.5 to RV6.8 only, and ask the SLMS authors for a data licence.** Check the 1,438 three-beat files against their MIDI time signatures before using that share for anything.
- **RV19.9 Treat CCEL Hymnary as the most permissive hymn source found, and count its tunes and formats next.** Its terms allow any use; the tune count and file types were not checked this round.
- **RV19.10 Add the new sources to the plan's data table with their licences, and keep research-only sources (MTC, Hooktheory, DALI, Lakh, SLMS) marked as such** so no rule is shipped on them alone.

## Gaps

- Pages blocked by permission timeouts: the NUS-48E paper, mutopiaproject.org/legal.html, the CPDL "About" page, the edjw blog post, Gutenberg ebook 18444. The genevan-psalter GitHub organisation page gave a site error; the English Hymnal transcription project needs a login.
- Not checked: the Open Hymnal's public-domain status this round; Kokoro's weights and phonemizer licence; how MTC derives `wordstress`; the Hooktheory meter-code mapping; PDMX time-signature counts (225 MB index over the cap); CCEL Hymnary's tune count; whether genevanpsalter.com offers notation files.
- Not searched: Chinese and Japanese lyric-aligned sets, FreeMidi and other MuseScore-based sets with section labels, newer text-to-prosody predictors.
- Every web figure came through a summarising tool; licence quotes should be checked on the page before anything depends on them legally. None of this is legal advice.
