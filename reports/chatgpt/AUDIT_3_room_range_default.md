# Audit 3: the default room range

*1 January 2027. Source audit of the default inserted by fixes 991/992. Read-only review: no engine code changed, no song was opened or run.*

## Verdict

**The exact range B-flat 3 to D5 has a traceable source as a practitioner recommendation. It is not established as a convention of hymnal editors, and it is not supported as a comfortable shared range for most congregational singers.** The present code comment overstates the provenance. The range should not be silently inserted as though it were the room's actual shared range.

## What the source actually says

1. Greg Scheer's *The Art of Worship: A Musician's Guide to Leading Modern Worship* (Baker, 2006), p. 61, is cited by Paul Ryan's Reformed Worship article “Highs and Lows of Singing” as suggesting B-flat 3 to D5 as a comfortable congregational range. That is a named worship-practice recommendation. It is a legitimate source for saying **“Scheer's suggested rule of thumb”**; it is not a survey of hymnal editors or a measured population standard.
2. Ryan adds that the range “corresponds with the chosen keys for most hymns and songs published in recent hymnals.” This is his own observation in the article. He gives no sampling frame, hymnal list, frequency count, or editor survey. It cannot establish a convention among hymnal editors.
3. Other practitioner guidance does not converge on one range: examples include A3–D5 and other proposed boundaries. These are useful local heuristics, not a single settled Western-song standard.

## What empirical evidence says

Kuhn, Wachhaus, Moore and Pantle (1979) surveyed 597 undergraduate non-music majors and measured comfortable vocal-range limits. The accessible article abstract confirms the sample and purpose. Ryan's article reports the study's range proportions: 98% comfortably sang B-flat 3–G4; 84% G3–B4; 75% G-flat 3–C5; and 50% E-flat 3–E-flat 5. On those reported results, B-flat 3–D5 is not a range that can be described as comfortably shared by most of that sample: D5 lies above the reported upper boundary for 75% of them. The study is not a representative contemporary congregation, so it does not settle the correct range for every room either. It does, however, make a universal or majority-comfort claim especially unsafe.

## Does the implementation change the music?

I inspected `lib/luthier/song_from_lyric.py` on `luthier-v8-stage1`.

- `intake(L)` is called when the song record is assembled.
- The function records `sung_by`, `room_range`, `says`, `turns_at`, and intake notes.
- The function's own docstring says the fields are recorded only. The function returns the metadata; the range is not passed to the tune-generation or selection logic in this path.
- If a section is marked `all` or `both` and the writer supplies no `room_range`, the current code inserts MIDI [58, 74] (B-flat 3 to D5) and labels its source “a convention of hymnal editors”.

**Current effect:** this is not a gate, score, filter, or note-changing operation in the inspected code path. It does, however, create an asserted value in the song record where the writer supplied none. That is a metadata false-positive, and a later user or code path could mistake the fallback for an actual range supplied by the room. “No sound change” does not make an inaccurate record harmless.

## Recommendation

1. **Do not call B-flat 3–D5 “the hymnal editors' convention.”** The traceable source is Scheer's single practitioner recommendation as cited by Ryan; the “most recent hymnals” claim is Ryan's observation, not an editor survey.
2. **Do not silently assign it as the room's shared range.** Ask the writer for the actual shared range whenever a section is marked `all` or `both`. If it is unknown, record it as unknown / not supplied.
3. If a named starting point is useful, offer **“Scheer (2006) practitioner rule of thumb: B-flat 3–D5”** as an explicitly chosen optional preset, not as a default fact and not as an empirical norm. Keep the empirical Kuhn range separate, with its population and limitations stated.
4. Keep the intake metadata out of gates, scores and note selection unless a later, separately approved change is tested.

## Source ledger

- Scheer, Greg. *The Art of Worship: A Musician's Guide to Leading Modern Worship*. Baker Books, 2006, p. 61. Google Books record: https://books.google.com/books?id=0xiimwIMxtEC
- Ryan, Paul. “Highs and Lows of Singing.” *Reformed Worship*. Attributes B-flat 3–D5 to Scheer, then discusses its own observation about recent hymnals and the Kuhn study: https://reformedworship.org/resource/highs-and-lows-singing
- Kuhn, Terry Lee, Gustav Wachhaus, Randall S. Moore, and James E. Pantle. “Undergraduate Nonmusic Major Vocal Ranges.” *Journal of Research in Music Education* 27(2), 1979, 68–75. DOI: https://doi.org/10.2307/3344893. Abstract and sample description: https://journals.sagepub.com/doi/10.2307/3344893
- Nichols, Brian E., and Juniper Liu. “Update: Applications of Research in Music Education” (2021/2022 PDF), summarizing Kuhn et al.'s comfortable range data and limits: https://pel.psu.edu/files/2022/02/NicholsLiu2021.pdf

## Bottom line

**A source can be named, but it does not support the claim as currently written.** Keep the source attribution only if the range is an optional, explicitly chosen practitioner preset. Otherwise ask for the actual room range and record “unknown” when none is supplied. No notes, songs, or tests were changed.
