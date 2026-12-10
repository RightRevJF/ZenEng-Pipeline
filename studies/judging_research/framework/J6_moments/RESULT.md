# J6 result: a word after a silence lifts arousal, just short of the line; nothing else counted holds (judging research, 10 Dec 2026)

Rule file `PREDICTION.md` (774345c9) and code `run.py` (ec5d8626), both pushed before any event was computed on CoCoPops or any rating read. The
code was tested only with seeded noise in place of every rating and rms value. One run, of record: `result.json`, `table.md`.

## What was read

The 100 CoCoPops Billboard songs with real-time ratings (four raters each, arousal and valence, every 500 ms; the recording's rms). 97 songs
had analysable bars (15 s on, rated). Sung syllables with known stress: 83%. Sixteen events at a bar, each against its control, response
= within-song z of arousal over that bar and the next two, demeaned within song, first hearings and size of change as covariates, errors
clustered by song. K = 16, alpha .0031. **Only three events had the power to be counted** (0.2 or more against 0.25 sd): the other thirteen
have too few events or too few songs holding both, and are readings.

## Came out

| event | predicted | came out (sd of within-song arousal) | raters same sign | verdict |
|---|---|---|---|---|
| **SILENCE_BEFORE_WORD** (D2; a stressed content syllable straight after a rest of a beat or more) | + 0.1, unsettled | **+0.098**, se .038, p .005 (1,163 event bars, 94 songs) | **4 of 4** | **unsettled** (p above .0031) |
| SILENCE_AFTER_WORD (D3) | + | −0.051 | 1 of 4 | **killed** |
| P6_EMPTYING (fewer voice onsets in the two bars before a section's peak) | + | −0.034 | 1 of 4 | **killed** |

Readings only (not counted, power under 0.2), largest first: RETURN_AFTER_CONTRAST +0.21 (p .09, 3 of 4 raters); P3 held down first +0.17 (p .03,
4 of 4); P5 the plant +0.12 (p .08); LIFT_START +0.08 (4 of 4); LOUD_STEP +0.04 on only 70 boundaries; P4 +0.02; P1 the breath −0.01; P2 the climb
−0.04; AXES_COUNT −0.02 an axis; CALL_FALLS −0.11 (0 of 4); TURN_PREPARED −0.24 on 56 bars; PEAK_TITLE_PREPARED on 10 bars; LAST_LINE_RESOLVES
(valence) −0.17 on 17 songs.

Readings beside event 1: among bars where a line starts after a rest, a stressed content word in first place against a pickup or function word:
+0.07 (se .05), the same sign. Open against closed chord before the silence (SILENCE_STATE): −0.04 (se .07), no sign of a difference.

## What it means, and how firm

- **The writer's own device has the best support of anything J6 read.** A word sung straight after a silence goes with higher arousal over the next
  two bars, in all four listeners separately, net of how much is first heard there and how much the tune changes there. It misses the declared line
  (p .005 against .0031), so it is unsettled, a lead. Research vectors found no study that tests it. The line-start reading points the same way,
  so it is not only a line start.
- **Two of the session's rules are killed as stated:** a held word followed by silence does not hold arousal up, and emptying the bars before a
  peak goes with no lift.
- **Most of the rules could not be tested at this size.** Their events are too few in 100 songs to reach power 0.2 against 0.25 sd. The return
  after contrast and the ceiling held down first read largest, and P3 has the same sign in all four raters. That makes them the next candidates for a
  corpus with more rated songs, not results.
- **Loudness steps at boundaries (E1, J3's lead):** only 70 boundaries step by a within-song sd, and they read +0.04. CoCoPops can't test it.

What it cannot say: these are 100 Billboard hits and four raters, all seen songs; ratings lag by seconds; arousal is not liking; a lead about where to
place a silence says nothing about whether a song is good. No parts, so E4 to E10 are unread.

Data: CoCoPops (CC BY-NC 4.0; Computational-Cognitive-Musicology-Lab), read outside the repository; stress from CMUdict (`cmudict` package).
