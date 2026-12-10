# Probes by principle, PR01 to PR05 (test songs, station 2; 10 Dec 2026). RULE FIRST.

**Mantra:**
- **Engine checked:** Module 9.14 (Huron's costs among the band's voices), 11.23 (the ledger), the TPS rule (Window 105), Window 25 (words on the tune); the principles' own "what the paper holds" sections.
- **Goal:** each probe breaks the one thing a principle says matters, plus a control it says does not, so the bench (B2) can tell a principle that sees its own law from one that does not.
- **Mathematics first:** every probe and its predicted direction is written here, from research vectors' pages (`reports/research_vectors/principles/PR01` to `PR05`, branch research-vectors, f89f69a0), before any copy is made or read.

**The songs.** Our seven, as T1 (`run_t1.py`'s `ours()`): songs 52, 54, 55, 70, 76, the Gardener V3 and the Gardener original (both D minor, turning to D major at bar 55).

**The method.** As degrade.py:
- seeds are md5 of song, probe and strength;
- two strengths where a strength makes sense;
- each copy checked so that only the fields the probe names differ;
- copies gzipped into `probes/<song>/`;
- `MANIFEST.md` lists every copy, with what was made, partly made or not made, and why.

A probe that cannot be made on a song (no parts, no cadence, no chromatic stretch) is listed as not made, never forced.

"Accompaniment" means degrade.py's `acc_streams()`: every part with no words and no "harm" in its name, plus a print-chain record's bass line. A "colour part" is an accompaniment part that is not drums and not the bass: the one whose median pitch is nearest the voice's.

## PR01: the voice is the protected stream

| probe | what changes | strengths | predicted |
|---|---|---|---|
| **P01_band** | the colour part's events moved by whole octaves (pitch classes and rhythm kept) to sit as near the sung pitch sounding at their onset as an octave move allows (within a tritone; most within the critical band) | s1: the first sung section and every second section after it; s2: every section | VOICE_CLEAR falls |
| P01_band_ctrl | the same part moved an octave **down** (out of band) | one | VOICE_CLEAR unchanged (± 0.01) |
| **P01_fourth** | a new part, "added stream (probe)": the bar's chord tones (root, third, fifth in 48 to 59) in a rhythm no part has (dotted-eighth pulses offset by a sixteenth) | s1: every second section; s2: every section | OVER rises |
| P01_fourth_ctrl | an octave doubling of the colour part, "doubling (probe)": every event an octave above, same onsets | one | OVER unchanged |

## PR02: a surprise registers by the precision of the prediction it breaks

| probe | what changes | predicted |
|---|---|---|
| **P02_plain** | one bar's chord replaced by ♭VI of the key: the first bar after the first plain cadence (V to I, both diatonic), the bar after it; accompaniment and bass notes in that bar moved to the nearest ♭VI tone, rhythm kept; the voice untouched | R at that bar higher than in P02_chromatic |
| **P02_chromatic** | the same ♭VI placed in the first bar whose previous two bars hold a chord outside the key | (the pair's lower R) |
| P02_ctrl (shared with P05) | the whole song transposed up a whole tone: voice, parts, chords, key | R unchanged |

If a song has no out-of-key chord, P02_chromatic is not made, and the pair is unreadable on that song.

## PR03: the tune is heightened speech

| probe | what changes | predicted |
|---|---|---|
| **k5_even_rhythm s1, s2** (T1's copies, already made: `degraded/<song>/`) | rhythm made even over each line | PROSODY_FIT lower at both strengths |
| P03_ctrl | the first line of every section transposed up a whole tone, contour and rhythm kept | PROSODY_FIT unchanged (pitch enters only as z within the line) |

## PR04: felt tension is tonal distance plus melodic attraction

| probe | what changes | strengths | predicted |
|---|---|---|---|
| **P04_deceptive** | a V to I cadence's I replaced by vi: the I bar's chord set to vi, accompaniment and bass notes in it moved to the nearest vi tone, rhythm kept; the voice untouched | s1: the first V to I that ends a section (its last two bars); s2: every such cadence | RELEASE at that cadence falls |
| P04_ctrl | every accompaniment event of three or more notes revoiced: the lowest note kept, every other note moved by octaves into the octave above it (pitch classes, roots and the bass kept) | one | T(t) unchanged |

## PR05: the reward is learning progress

| probe | what changes | strengths | predicted |
|---|---|---|---|
| **P05_repeat** | the song's first 16 bars (voice, chords and parts) repeated bar for bar to fill the song's length; the form keeps its sections | s1: from the song's midpoint bar on; s2: from bar 17 on | LATE_LP falls to near zero, DEAD rises |
| **P05_shuffle** | the voice's pitches shuffled within each bar (rhythm and words kept) | s1: every second bar; s2: every bar | NOISE rises |
| P02_ctrl (shared) | the song transposed up a whole tone | one | LP by tenth unchanged |
| P05_tempo_ctrl | the record's tempo raised 10% (where it carries one) | one | LP by tenth unchanged |

**What this file does not do:** read any principle on any copy. That is the bench's (judging research, B2).
