# PR01b through the bench: the voice kept clear, with register (result; judging research, 12 Dec 2026)

**Mantra: engine checked** (Module 9.14, 27.42, 27.43; PR01's page and run; PR01b's page; test songs' P01b probes and the mirror, as in the rule file); **goal** (know from the notes alone that the music works: does a part-writing law with register inside it see its own damage, ignore a change that keeps every distance, and say anything about the songs an ear has judged?); **mathematics first** (rule `PREDICTION.md` and BENCH.md's note at 74324cc1; code `pr01b.py` and `pr01b_more.py` at 1f140c9f, both pushed before anything was joined; one run each: `result.json`, `more.json`).

## What was predicted and what came out

| check | predicted | came out | verdict by the rule |
|---|---|---|---|
| **B2 CLEAR** (P01_band s1, s2; control N2, the whole song a semitone up and down, tolerance 0.02) | passes; N2 all 14 within 0.02 | breaks: **14 of 14 right, all 7 songs tell** (p .0078, power 0.21); N2 up: **0 of 7 moved** (largest 0.019, song 70); N2 down: **0 of 7 moved** (largest 0.016, song 54) | **passes** |
| N1 (accompaniment re-pitched only in the voice's silences; a check of the code) | 0 of 7 move | 0 of 7, both channels, exactly 0 | the code reads as written |
| **The mirror** (P01_band_ctrl2; directions written by test songs before scoring) | holds, 6 or more of 7 | **5 of 7**: right on 52, 55, 70, 76, V3; wrong on **54** (predicted to fall, its cost fell 0.046) and on the **Gardener original** (cost rose 0.003; V3's right move is also only 0.003) | **fails** (count rule) |
| **B2 OVER** (P01_fourth s1, s2; control the octave doubling) | control 0 of 7; breaks not to pass | control: 0 of 7 moved. Breaks: **14 ties**: with pitch ignored, every accompaniment part links into one stream on six songs (two on song 70), and the added fourth part links too, so OVER is 0 on every song and every copy | **out** (a channel that reads 0 everywhere sees nothing) |
| **B1** P1's places | out for want of parts; readable 1 | readable 1 (pair 16, song 60): **right** (set-aside 0.51, kept 0.40; PR01 was wrong there). 1 of 11 | **out** (the bench's B1 cannot carry PR01b) |
| B3 | not read | not read | (no claim; CoCoPops has no parts) |
| **B4** the rated seven | no prediction | CLEAR costs: 70 0.55, V3 0.61, 52 0.62, original 0.68, **55 0.80, 54 0.80, 76 0.86**; 4 of 12 relations | **fails** |

## The songwriting session's warned case, by name: song 67's verse guitar (design 6, approved by the writer in words)

Over the verses' 168 sung notes: **PR01b, the guitar alone covers 91% of sung time; PR01 had 41%.** All parts together, 94% (the pad 83%, the bass 45%). The whole song, 96%. **The warning is borne out in full: PR01b marks the texture the writer approved far more strongly than PR01 did.**

## In plain words

**CLEAR does the two things a law's code must do.** Move a colour part into the voice's band and the cost rises on every song at both strengths; transpose the whole song a semitone either way and it stays within 0.02 on all fourteen copies. PR01's fault (an octave move is not neutral for a band that depends on register) is mended by a control that keeps every distance. So PR01b passes B2, the first part-writing law to do so.

**But as a law about what the ear needs, it forbids nearly everything.** The shallow side of the masking pattern reaches about two critical bands below the voice (six or seven semitones at middle C; more in a low register, where a band spans more semitones, or when the part is loud). Almost every accompaniment sits there. **Between 55% and 86% of sung time is "covered" in every song we hold, the rated nines included, and 91% of song 67's verses by the guitar the writer chose.** A floor set anywhere near the law would refuse every song an ear has liked. The masking slope says when a pure tone hides a pure tone at threshold. A voice is far above threshold, with its own formants, vibrato and words. The law as written measures "something sounds below the voice", not "the voice is lost". This window's reading, said after the run: before PR01b can be a floor, its reach needs the voice's own level and a margin above masked threshold, from listeners, not from songs.

**The mirror fails by one song.** On 54, where the colour part is mostly above the voice, mirroring it below should cover more; the cost fell instead, because the other parts (unchanged) already covered most of the notes the mirrored part would reach. Both Gardeners move by 0.003, too little to call. The directional claim does not hold on the count the page set.

**OVER, mended, now sees nothing.** With pitch ignored, parts that share 80% of onsets link. In our arrangements every pitched part shares the beat with another, so all of them fall into one stream, and an added fourth part on the beat falls in too. Its control no longer moves (the mend's purpose), but neither do its breaks. Out as written.

## How firm, and what it cannot say

B2 is seven songs at two strengths, as clean as that size allows (7 of 7 is the only passing count). The control is exact in design and held with room to spare. The mirror is a count rule on seven songs and fails by one, with two moves near zero. B1 has one readable pair (right, which is one pair). B4 is seven songs whose production differs as well as their notes; it rules CLEAR out as a judge. No away-from-home test is possible: CoCoPops holds melodies and harmony, no parts. Velocity is the only level in the notes, by a stated mapping with no calibration.

**Standing:** CLEAR has **test 1 at home** (it sees its damage and ignores its control) and **fails test 3** (B4), and the warned case says its reach is too wide to be a floor as written. A check that sees a part pushed into the voice; not a floor yet, not a judge. OVER is out.
