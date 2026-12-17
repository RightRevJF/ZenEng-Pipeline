# What a measure of the PATH must pass

*Test songs, 17 Dec 2026, under ORDER_the_path.md (the writer, 13:11). Written before any path measure exists. Code: `path_test.py` (selftest 5 of 5, `path_test_selftest_output.txt`). Made-up songs only. It stands beside WHOLE_SONG_YARDSTICK.md, whose clone test it carries over.*

**Mantra.** Engine checked: the paper holds arc, summit, charge and the turn (Windows 177 to 181; Module 27's arc and summit fixes); `lib/luthier` holds no coded path quantity I could find beyond hymn parts, so nothing here is fitted to one. Goal: a quantity of the whole path, across melody, harmony and rhythm, that says what makes a path good. Mathematics first: every mark below is set before any measure, and the stand-ins only show that each mark can be failed and can be met.

## What a path measure supplies
- `P(song)`: a number, higher meaning a better path. Only its order matters for damage and for the clone test.
- The song: clone_test's sections and lines, now with **harmony**. Each line carries its chords: (beats, root), with the root a scale degree counted from the song's own home, or none. A note may be a rest.
- Optionally its own moves for the clone test, and its own give-back floor.

## The marks

**Order. The same material in another order must read differently** (T1 to T3)
- T1: sections shuffled.
- T2: lines shuffled inside each section, with their chords.
- T3: the whole song backwards: sections, lines, notes and chords all reversed.
- "Reads differently", over 100 test songs, with s the spread of P across them:
  - at least 0.9 of the songs move by more than 0.01 s;
  - the median move is at least 0.10 s, so the order matters at least a tenth as much as going to another song.
- A first draft asked a quarter of s. That presumes most orders are much worse paths, which is not ours to presume. It was relaxed before any measure existed, after the demonstration measure showed what the quarter demanded.

**Harmony. The same tune under other chords must read differently** (T4, T5)
- T4: every chord re-chosen among the others that hold the same melody note.
- T5: every chord the home chord.
- Both use the T1 to T3 mark.

**Rhythm. The same pitches and chords in another rhythm must read differently** (T6)
- Each line's note lengths are re-dealt among its own notes, the same way wherever the line returns, so the form is kept.
- Same mark. The order asks for melody, harmony and rhythm together, so a measure blind to any one of them fails.

**Exactness** (T7, T8)
- T7: transposing every part, tune and chords, leaves P unchanged on every song, to 1e-9.
- T8: a bar of silence at the start and at the end leaves P unchanged on every song, to the same tolerance.
- So P must be measured from the song's own home, and on sounding time.

**Not a count of returns** (T9)
- (i) Twins move P at least half as far as two unrelated songs do (medians). A twin has the same form, the same rhythm and the same pattern of returning lines, with new pitches and new harmony.
- (ii) Five counts of returns explain at most half of P's variance over 200 songs (linear R² ≤ 0.5). The counts: lines per distinct line, distinct lines, share of lines that return, sections per distinct section, number of lines.

**Damage** (T10)
- Pitches, lengths and chords scrambled together must lower P on every song. Each scrambled alone is printed beside.

**The clone test, extended** (T11)
- As in WHOLE_SONG_YARDSTICK.md, with the room rule and the flat-measure rule.
- The shape now has ten parts. Added to the six: chord motion, home-chord share, chords a beat, and section order (which kind follows which).
- The pushes may move chords and section order as well as notes.
- A path measure that pushes every song to one progression, or one order of sections, fails mark 4 on those parts.

**Later, on records:** (c) and (d) on judging research's benches that carry chords, when they are ready.

## What the stand-ins showed (none is offered as a measure)
| Stand-in | Built to | Result |
|---|---|---|
| Mean distance of the tune from home | blind to order and harmony | fails T1 and T4 |
| Mean absolute pitch | reads absolute pitch | fails T7 |
| Lines per distinct line | a count of returns | fails T9 and T1 |
| Distance from home, weighted by sin(πt/T) | harmony-blind | fails T4, and also T3 |
| Demonstration | sensitive to order, harmony, rhythm and home, on sounding time | passes T1 to T9; fails T10; on a small clone run, fails mark 5 |

The sin(πt/T) stand-in teaches a point of mathematics. **Any weight symmetric in time, w(t) = w(T − t), reads a path and its reverse alike.** A path measure must break time's symmetry somewhere: in the weight, in what is integrated (motion toward home against motion away), or at the ends.

The demonstration shows the marks can be met together, and that they are not met by accident.

## How it is read
- `python3 path_test.py --measure module.py` reads T1 to T11. The module defines `P`, and optionally `MOVES` and `G`.
- The author states expectations in the module's head before the run. No mark is moved after a reading. A void clone test is reported as void.

## Amendment, 17 Dec 17:1x ET (before any reading of research vectors' P2)
- **T9 (iii): a count of returns home is a count of returns too.** The five counts of returning material do not include
  how often the song comes home. From now on T9 also asks that the five counts together with the number of home-chord
  onsets explain at most half of P's variance (linear R² ≤ 0.5). Prompted by P2's page (a sum over arrivals home), read
  before P2 was run; it applies to every measure from now. V's and MOTION's readings stand as made.

## Amendment, 17 Dec 17:3x ET: the made-up songs' lines now fill whole bars
- **Fault found in my own generator, after P2's first reading:** its lines run to random lengths, so they drift across
  the bar. A third of the songs then had no home chord on a downbeat, and a measure that reads cadences read 0 on them
  under every change. That is a fault of the songs, not of any measure: real phrases sit in whole bars.
- From now on each line is made a whole number of bars by lengthening its last note (`bar_align` in path_test.py).
- **The readings made before stand as made** (V at 14:04, P2 at 17:18). Both are read again on the mended songs and
  printed beside, labelled as readings on the amended yardstick. That is a change to the test, applied to every measure,
  not a rescue of one.
- **And a second fault it uncovered (17:4x):** with lines in whole bars every made-up song has one chord a bar, so
  "chords a beat" has no spread among the seeds, and mark 4 read its ratio as 0 (a collapse) where nothing can collapse.
  From now on mark 4 does not read a part with no spread among the seeds (clone_test.py), and says so. Found on V's
  reading on the mended songs; it changes no reading made before the mend.
