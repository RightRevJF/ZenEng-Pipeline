# v57 invariance test: the result

Maintainer, 1 January 2027, 23:30 ET. Asked for by the outside audit (ChatGPT, AUDIT_3); adopted 17:25.

**Six lyrics, three builds each** (200 builds, 4 chord drafts): four made up for this test (4/4 folk with a bridge; 3/4 minor with a refrain; 6/8 with a tag; 4/4 pop with a pre-chorus) and lyrics 78 and 79.

| Compared | Result, all six |
|---|---|
| The engine before any v57 change (cf1d4c56~1) against the engine now, lyric untouched: the whole record apart from the three new fields; the MIDI file byte for byte; what the run prints | the same |
| The engine now, lyric untouched, against the lyric with every new field filled in: the whole record apart from `intake`; the MIDI; what is printed | the same |

The record holds every note, the counts of builds made, living and killed by each gate, the pick's fingerprint and charge, every rule's count, the chords, the bass and the band. A changed order of candidates, a changed draw or a changed gate would show there.

**What it does not show:** six lyrics are not every lyric; the pipelines beyond song_from_lyric.py (scores, songbook) were not run. `readings_v57.py` is imported by nothing (searched).

Run it again: `python3 studies/v57_invariance/check.py <a worktree at cf1d4c56~1> . studies/v57_invariance/made_up_*.json`

## Added 2 January 2027, 04:50 ET: what the first run missed, and the second run

**Judging research (03:12, HOSTILE_v57_whole) repeated the test at four seeds (24 of 24 the same at the defaults) and then set the trial switch `LUTHIER_MELISMA_FOLLOW=1`, under which the records of lyrics 68, 70 and 72 were made. There the engine was NOT the same: 13 of 24 records changed, the tune itself in 9.** The cause was my mend of 1 January 19:40: the source of a borrowed rhythm was written into `self._src`, which line 983 copies onto each note, where the trial's rule for melismas reads it. My test ran only at the defaults and could not have seen it.

**Mended:** rhythm-only sources are kept in a dict of their own (`self._rsrc`) and joined only in the record's `lines_of`. The test now takes switches (`V57_SWITCHES`), applied to all three builds.

| Switches | Result, all six lyrics, OLD = BLANK and BLANK = FULL (record, MIDI, printed) |
|---|---|
| none | the same |
| LUTHIER_MELISMA_FOLLOW=1 | the same |
| ten together: MELISMA_FOLLOW=1, MELISMA_RATE=2, BAR_MEMORY=1, AGAIN_INSIDE=1, TITLE_FRESH=1, SPAN_OCTAVE=1, ECHO_ROOM=1, VERSE_CLOSER=apart, LOOP=chance, JUDGE_DERIVED=2 | the same |

**Still not shown:** the other trial switches (there are some sixty), one seed only in my runs, and the steps after song_from_lyric.py.
