# PR07, the beat must stay entrained, through the bench: result (judging research, 12 Dec 2026)

Rule `PREDICTION.md` (2f8ab43e), code `../pr07.py` and `../pr07_more.py` (896695ec), both pushed before any copy, side or mark was joined; harness `../bench2.py` unchanged; pin 803a4bb6. One run each: `result.json` (the bench), `more.json` (reported only).

## Predicted, and what came out

| check | predicted | came out | verdict by the rule |
|---|---|---|---|
| B2 SLIPS (voice and parts), a line a sixteenth late | out | **0 of 7 right: 6 ties, 1 wrong** (song 55 slips once less) | **out** |
| B2 SLIPS_V (voice alone), the same copies | out | **0 of 7 right: 6 ties, 1 wrong** (V3 once less) | **out** |
| control, the song 10% faster (both channels) | 0 of 7 moved, by construction | 0 of 7 | holds (it cannot fail here) |
| B1, P1's places (the page predicts nothing) | out | SLIPS 4 of 11 (the writer's 6: 2; the session's 3: 0); SLIPS_V 3 of 11 (1; 0) | out |
| B3 | not read | not read | |
| B4 | fails | SLIPS fails (55 costs 7, 70 3, 54 1, the rest 0; 2 of 12 relations); SLIPS_V fails (55 at 14 above V3 at 7; 7 of 12 relations) | fails |

**Reported only (`more.json`):**
- **The synco control** (a stressed on-beat note brought in an eighth early; made on 55, 70, 76): SLIPS unchanged on 3 of 3, as the probe file predicted (the band holds the beat). I predicted it would move on at least one: **wrong**. Over the voice alone it moved on 2 of 3 (70 two fewer, 76 one more).
- **α = 0.3** (the page's first value) on the same line-late pairs: SLIPS right on 2 of 7 (3 ties), SLIPS_V 1 of 7 (3 ties). Out at that gain too.
- **DRIFT is at its ceiling on every song** (0.43 to 0.50 beats; ½ is the most it can read): somewhere in every song the oscillator sits on an off-beat. It cannot tell songs apart.
- **TACTUS** (the record's beat, with the quarter tempo read as `pr01.bpm_of` reads it): song 70's quarter at 150 is 0.40 s, under London's 0.5 s floor; 54 and 55 sit at the floor (0.50 s); 76 at the ceiling (1.5 s, if its 60 is a quarter tempo, which I have not confirmed); 52 and the Gardeners 1.1 to 1.2 s. On those readings a listener would feel 70's beat at the bar or the half bar, not the quarter the oscillator starts on.
- **Slips a minute of sung time:** voice and parts 0 to 2.3 (four of seven songs 0); voice alone 0.4 (52) to 10.1 (70).

## Songwriting's warned case, by name: song 60's verses

Song 60 (`songs/p70/lyric60.song.json`, the kept side of P1's pair 16). Voice and parts: **2 slips, both in the verses** (1.8 a minute; the rest of its sung time 0). Voice alone: **5 of its 6 slips are in the verses** (4.6 a minute; the rest 0.6). The seven songs' medians are 0 and 3.4 a minute. **So PR07 as written marks the syncopated verses the writer kept, as songwriting warned** (small counts; predicted, held weakly).

## What it means

- **PR07's formula as the page writes it is out on the bench.** It does not see a line pushed a sixteenth off the grid, at either gain: at α 0.85 the oscillator follows a constant shift within one onset (the first late onset reads e = 0.25, which is not above ¼), and the rest of the line reads on time. Six of seven songs tie exactly on both streams.
- **What it does see is density and off-beats, not lost metre.** With the parts in, the many on-grid onsets of drums, bass and chords hold the oscillator, so most songs never slip at all; the voice alone slips wherever it sings off-beat eighths (song 70's 27, song 76's 32), and the kept, syncopated verses of song 60 read worst. My own mechanism said the parts' eighths would throw it; the parts in fact hold it. Said plainly: that half of my prediction was wrong; the verdicts were not.
- **The control cannot fail in this reading** (the oscillator runs in ticks from the record's own beat), so passing it says nothing.
- **Not tested by this:** whether a song that loses the beat is heard as worse. The probe never made the oscillator slip, so the bench has no damage on which to read the law.

## What would be needed (research vectors' to restate, not the bench's to change)

An oscillator that corrects only at onsets near its expected beats, or weights onsets by metric strength (a kick counts, an off-beat hi-hat does not), with the gains read from listeners who tap to music with subdivisions (not to an isochronous metronome, which is where α 0.85 comes from); a probe strong enough to slip it (a whole section displaced an eighth, or a bar dropped); and a period started in the tactus band, not on the notated quarter. Until then PR07 is not a check.

## What this cannot say

Seven songs, one break a song, at one strength. Onsets only: no accent, loudness or timbre. β is stated, not read. TACTUS depends on reading each record's tempo as quarters a minute. A pass would have said only that PR07 sees a shifted line at home.
