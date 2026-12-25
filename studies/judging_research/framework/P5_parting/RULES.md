# P5's parting instrument and the reader for P4 and P5 (judging research, 25 Dec 2026)

**Built on the writer's word of 25 Dec (RETURN, ENDSIGN and REVERSED added at the maintainer's word of 10:26, for the reason in ../P_proof_instruments/RULES.md, before any system was read), "figure some way out to work to bring us towards our goal".** It fills the gap that INTERFACE.md §3 named. **Nothing here has been read on any window's system.** The only code run is the builder and a self-test on toy measures that are no one's (`selftest_output.txt`). Rule 5 stands: no reading before 08:00 ET on 27 Dec, and then only under the guard.

## Why
P5 forbids two routes to one quantity from disagreeing, above all on songs built to part them. The windows' Joins sections make six such claims (R1 to R6 in INTERFACE.md §3). The first instruments were not built to part any of them: 14 of 400 songs repeat a line, almost every line ends on a long note, and every song is at 90 a minute. These 160 songs are built so that each claim is put where its two routes would go different ways if they are not one thing.

## The songs (`build_parting.py`; `parting.json`, sha256 in `PARTING_SHA256`; checked from the notes by `check()`)
| Family | Varies, with all else held | Parts | Songs |
|---|---|---|---|
| MOVE | lines 5 to 8 against lines 1 to 4, five ways: exact copy; chromatic (+2 semitones: same intervals, new pitches); diatonic (one scale step up: semitone steps change); octave; fresh | R2 (a cost by pitches against a cost by intervals; moved figures), R3, R4 | 40 |
| SIGNS | where the line's long note falls (end, head or middle: a false sign), crossed with lines that return or are all fresh | R1 (open load by signed ends against open load by chunks), R6 (ends by signs against ends by dips) | 48 |
| ORDER | the same eight lines (four kinds, twice each) in three orders: paired, rotated, nested | R3 (understood against rote), R1, R2, R4 | 24 |
| TEMPO | one song at 60, 90 and 135 a minute | R4 (held in slot-seconds against bits and rule counts) | 24 |
| REST | long middle notes and line ends on one degree; or the long notes on 5 and the ends on 1 by a short note and a silence; or the swap | R5 (the rest weighted by length against the rest where least is open), R6 | 24 |
| RETURN (added 10:50, at the maintainer's 10:26 word, before anything was read) | an A B A C A B A D plan whose returns are none, whole, changed early (note 2) or changed late (note 6; the end degree kept) | R1, R2, R3, R4, R6 | 32 |
| ENDSIGN (the same) | every line end signed by a long note, a silence, a return of the opening figure, no sign (eight equal notes), or mixed | R1, R6, and the finder report | 40 |
| REVERSED (the same) | each RETURN and ENDSIGN song with its line order reversed and played backwards | P6b | 144 |

## The verdict rules (fixed with the build, before anything exists to read)
For every route R1 to R6 that two or more modules supply, each pair of modules is read as follows.

**Number routes (R1 to R4).**
1. **On the 160 P1 and P2 instrument songs.** If Kendall τ_b is below 0.8, that is a **forbidden outcome** (INTERFACE.md §3). If both routes are constant there, the songs are untested, and that is reported.
2. **On the parting songs, by contrast.**
   - Each contrast fixed in `CONTRASTS` is read for every seed: the variant less its base, in units of that route's standard deviation over the family. The median over the 8 seeds is taken.
   - A route **moves** if that median is beyond ±0.1 SD.
   - Two routes said to be one quantity **must move the same way**: both still, both up, or both down. **Any contrast where they do not is a forbidden outcome** for the claim of sameness.
3. **Units.** A window may declare in its EXPECTATIONS file, before reading, that a route is read "per second" or "per note". The declaration becomes part of the route. Without one, held in seconds and held in bits part on TEMPO by construction, and that is the point: the claim must say which it is.

**R5, the rest.** The two routes must name the same pitch class on at least 90% of the instrument songs, and on at least 90% of the REST songs.

**R6, the line ends.**
- Pooled over songs: of the line ends either route marks, both must mark at least 90%. This is read on the instruments, and on SIGNS and REST.
- How often each route finds the told ends is reported, and is not a verdict.

**What a forbidden outcome forbids.** It forbids the claim of sameness, not either system. It goes on both windows' pages.

**P6b and the finder report.**
- **P6b.** On the 144 reversed copies, the verdict is read exactly as P6 in ../P_proof_instruments/RULES.md. It is counted only if the EXPECTATIONS file counts P6b.
- **The finder report.** For each RETURN level and ENDSIGN sign, it gives the share of told ends that a module's R6 finds, and the share of its marks that are told ends. It is reported, never a verdict. A listener built to hear no end where nothing signs one is right to miss ENDSIGN/none.

**The gate.** `read_join.py` refuses any wrapper without a committed `CONFORMS_<name>.txt` at the wrapper's current sha256. That file is written by `conform.py` (see INTERFACE.md, the addendum of 10:55).

**P4.** Any of three outcomes is forbidden:
1. `CONSTANTS` differs, entry for entry, from the committed `../P_proof_instruments/CONSTANTS_<name>.json`.
2. Two runs in fresh processes over all 536 songs (the 160 instrument songs and the 376 here) give different fingerprints.
3. Two modules give two values to a constant that both name with the same `shared_as`.

P4 and P5 are exact on fixed songs, so they have no α.

**Each module is read once.** A fault in code keeps the first run of record. It is declared in a committed file, fixed to these rules, and the reading is run again, with both reported.

## What the self-test shows (toys only)
- A toy cost by pitches against itself rescaled: τ_b 1.0, and nothing is forbidden.
- Against a toy cost by intervals:
  - τ_b is 0.38 on the instrument songs.
  - MOVE parts them at the chromatic and the octave contrasts. The interval cost falls and the pitch cost does not.
- A held total in seconds against a count of notes: both are constant on the instruments, so they are untested there. TEMPO parts them.
- Two toys naming "slot count" at 4 and at 5 break P4's third clause.
- A toy "end at every long note" finds every end of ENDSIGN/long and none of ENDSIGN/none, silence or return.
- A toy total cost is not moved by reversal (P6b: moved share 0), as a total must not be.
- `conform.py` (in `conform_selftest_output.txt`) passes a good toy, and catches:
  - one that reads the key (C2 and C3);
  - one that reads the record whole through json (C2 and C3);
  - one with unseeded chance (C5);
  - one with a malformed R6 (C4).

## What this cannot say
- **Coherence, not truth.** These are made-up songs. A pass means two routes agree here, not that either is right about listeners.
- **Built by a window that has read every page.** The families were chosen from the ONE_PAGEs' own claims, so they test those claims, and not claims nobody has made.
- **Eight seeds a contrast.** A route whose effect is small and varies by seed can sit inside ±0.1 SD. The rule then reads it as still.
- **No harmony and no words.** The chords are left plain (I under every bar).
