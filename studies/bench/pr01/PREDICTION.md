# The bench's reading of PR01, the voice is the protected stream (rule file; judging research, 11 Dec 2026)

**Mantra: engine checked** (Module 9.14, Huron's voice-leading costs among the demo keyboard's and pad's own voices, no parallel fifths or octaves at cost 6.0; 27.42 the bass as a line and 27.43 the rest of the band, which count what the parts do but never read them against the voice; vector 65's MASK at a fixed ±3 semitones; all as PR01's own page names them, `reports/research_vectors/principles/PR01_the_voice_is_the_protected_stream.md`, research-vectors at f89f69a0); **goal** (know from the notes alone that the music works: this puts the first part-writing law derived from hearing through the bench's four checks, the maintainer's order of 21:09); **mathematics first** (the page's formula and prediction were written before any song was read; this file fixes how the bench computes them, before `pr01.py` or `bench2.py` has read any record, place, probe or mark).

The checks are `../BENCH.md` with its amendment of 11 Dec (probes with controls; the pin at b89fa0af), fixed for every reading.

## The reading, exactly (the page's formula; every choice the page leaves open is fixed here)

**The voice:** the record's sung lead notes (production `lead`, print-chain `melody.notes`), duration above 0. Sung harmony voices are not accompaniment and not the voice.
**The accompaniment:** as test songs' `degrade.py acc_streams()` defines it (the probes' own definition): every part with events, without "harm" in its name and with no event carrying words, plus a print-chain record's own `bass` line where it carries `midi`. **Drum parts** ("drum", "kit" or "perc" in the name) **are left out of both channels**: their numbers are drum sounds, not pitches, and the page's cues (pitch proximity, harmonicity, common motion) are pitch cues. Said now.
**The critical band at the sung pitch** (Glasberg and Moore 1990): f = 440 · 2^((p − 69)/12); ERB(f) = 24.7 (4.37 f/1000 + 1); **B(p) = 12 log2(1 + ERB(f)/f)** semitones (3.19 at middle C).
**Δ = 30 ms** in ticks at the record's first quarter tempo (`qbpm`, `bpm`, or the first `tempo` entry's quarter; 100 if none): Δ_ticks = floor(0.030 × bpm × 12 / 60). Every record we hold is at or below 166 a quarter, so Δ is 0 ticks: the same onset.

**VOICE_CLEAR.** For each sung note n and each accompaniment event a that overlaps it in time (a starts before n ends and ends after n starts), for each pitch q of a:
- **band** = |p_n − q| < B(p_n);
- **fuse** = |p_n − q| mod 12 is 0 or 7, |on_n − on_a| ≤ Δ, and parallel: the voice's next sung note moves by dv ≠ 0 and the part's next event (the pitch in it nearest q) moves by exactly dv.
- cover(n) = 1 when any such q has band or fuse.
**VOICE_CLEAR = 1 − Σ dur(n)·cover(n) / Σ dur(n)** over the sung notes read.

**STREAMS and OVER.** Two accompaniment parts **merge** into one stream when 80% or more of the onsets of the part with fewer onsets have an onset of the other within Δ whose event holds a pitch within 12 semitones of a pitch of theirs; merges are joined transitively over the whole song (not section by section: said now). STREAMS(t) = 1 (the voice) + the number of merged streams with an event sounding at tick t (on ≤ t < on + dur). **OVER = the share of sung ticks with STREAMS(t) > 3.**

## Through the bench

Two channels: **CLEAR** (cost = 1 − VOICE_CLEAR) is the reading of record for B1 and B4; **OVER** (cost = OVER) is reported on B1 and B4 and has its own B2 test.
- **Place cost** (B1): over the sung notes whose onset bar is in the place (PLACES.json's bars, 1-based inclusive, read 0-based through `oh_measures.Rec`'s bars, as the bench reads every reading). A record **with no accompaniment** is not read (cost None): the law has nothing to say there, and the bench counts that side against.
- **Song cost** (B2, B4): over all sung notes.
- **B2, probes with controls** (test songs, `studies/framework/probes/`, made at 0355ee53 from this page):
  - **CLEAR:** breaks P01_band s1 and s2 (cost must rise: VOICE_CLEAR falls); control P01_band_ctrl, ignored when the cost moves by **0.01 or less** (the page's own tolerance).
  - **OVER:** breaks P01_fourth s1 and s2 (OVER must rise); control P01_fourth_ctrl, ignored when OVER moves by **1e-9 or less** (the page says "unchanged").
  - Pairs, the song's telling, power and the verdict are BENCH.md's B2 rule; a reading that passes on its breaks but moves on more than a quarter of its controls is **out** (BENCH.md amendment).
- **B3: not read.** The page makes no claim on arousal, and CoCoPops holds no parts.
- **B4:** the song cost. The page says the law is a floor, not a rank, and makes no ordering claim; the bench reads every reading on B4 all the same (BENCH.md: no reading may be called a judge unless it orders them), so it is read and reported, and a fail here would say only that CLEAR is no judge of the rated seven, not that the law is wrong.

**Counted alpha-tests: B2 CLEAR and B2 OVER, K = 2, alpha = .025.** With 7 songs the critical count is 7 of 7 (one-sided p .0078; 6 of 7 is .0625), and the power that 80%-telling songs reach it is .8^7 = 0.21, above 0.2: counted.

## Predictions (the page's, made exact)

- **B2 CLEAR: passes.** Moving the colour part into the voice's band lowers VOICE_CLEAR on all seven songs at both strengths; the octave-down control moves it by no more than 0.01 on at least 6 of 7. Where the colour part already sat in the band in places, the control lifts VOICE_CLEAR by more than 0.01; if that happens on two or more songs the reading is out by the control rule, and the fault would be the control's design, not the law (said now).
- **B2 OVER: passes.** The added independent part raises OVER on every song where the band already runs two or more pitched streams under the voice; it **cannot** rise where the song has only one pitched accompaniment stream (one new stream makes three, not four), so a song with a single accompaniment stream fails to tell. The doubling control merges with the colour part and leaves OVER unchanged on all seven.
- **B1: out by the rule, for want of parts.** Only pair 16 (song 60, the engine's print chain with parts) has accompaniment on both sides; every other P1 record holds the voice and chords only, so both sides are unread and count against. Expected: 0 or 1 right of 11; readable pairs: 1. The page itself expected few readable pairs; this says the bench's B1 cannot carry PR01, not that PR01 fails it.
- **B4: no prediction** (the page makes none). Reported.

## What this reading cannot say

Loudness, attack and timbre are not in the notes, so a soft pad in the band and a loud guitar in the band cost the same (songwriting's 20:55 point: the verse guitar of song 67, which the writer approved, sits in the baritone's band for 41% of sung time). A pass on B2 says the code sees the law it was written for; only B1 and B4 could say the law matters to an ear, and B1 cannot carry it.
