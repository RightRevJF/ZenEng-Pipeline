# The design file (`design.json` beside the lyric): proposed form

Proposed by the songwriting session, 29 Nov 2026, at the maintainer's 09:45 ask (`studies/production/PLAN_design_layer.md`). The first instance is song 32's, `songs/p32/design.json` (written by `songs/p32/design_from_p32.py` from `melody_p32.py` and `build_p32.py`).

**What it is.** What the song means, written as events the engine must honour, approved by the writer before any music, as the lyric is. The notes are the engine's. Every entry is either honoured (and the record says where) or the run stops naming the entry.

**Positions.** Sections are named as in the lyric. Lines count from 1, and so do the bars of a line. A word is named as sung, with `nth` where the line has it twice. `{"section", "line", "word"}` names one syllable (the word's stressed one). `{"section", "line", "bar_of_line"}` names one bar. Pitches are given as `{"midi", "name"}`. Line-relative times are in the metre's unit (`unit`), with negative values for pickups.

| Key | What | The engine must |
|---|---|---|
| `what_it_means` | the story, the turn, the arc, in the writer's words | (documentation; the songbook's "what it's about") |
| `aim` (approved 29 Nov; a description the record reports against, never a gate) | the emotional aim: `song`, and `by_section`, from a fixed list (tender, sad, peaceful, joyful, bittersweet, solemn, awe, hope, driving) with the writer's words beside | read as a description against attack rate and mode where measured (tender, sad, peaceful, joyful, bittersweet); awe, solemn, hope carried in words only |
| `metre`, `unit` | metre, and the unit of any line-relative times | write in it |
| `voice` | singer, type, range (low, top), `editions` (name, transpose) | keep every sung note in range; print each edition |
| `form[]` | each section in order: `kind` (verse, refrain, bridge, instrumental), `scale`, `lines` or `bars`, `chords_by_line` or `chords_by_bar`, `range` (low, cap) per section | use these chords and ranges (or, if `chords` is absent, write its own) |
| `key.start`, `key.turns[]` | the home key; each turn `at` a position, `to` a key or mode, `how`, `why` | change scale and chords at that syllable, and not before (e.g. no raised note sung earlier) |
| `tempo[]` | `from` a position: dotted quarter or quarter, `mark` | carry each change in the record and the score |
| `dynamics[]` | a mark per section (and velocity), plus `change` entries at positions | carry them in the record (the parts' levels) and the score |
| `summit` | the one top note: position, optional pitch, `once` | that syllable holds the song's highest pitch, alone (749.286) |
| `silences[]` | `who` (band, voice, named players), `at` (a bar) and/or `between: {section, line, after_word, before_word}` (a silence inside a line), `bars`, what still sounds | nobody named plays there; what is named holds; a `between` silence leaves that much time between the two words |
| `title_cell` | the line, its `shape` in words, optional `notes`; `returns[]` (where, `how`: same, in the new key, then...); `seeds[]` (lines that open on the cell and turn away) | write the cell once, then return it as listed, and seed the listed lines |
| `title_cell.contour`, `line_shapes[]` (added 29 Nov at the maintainer's ask) | a line's shape for the engine to write to: `contour: {degrees_from_first: [scale steps from the line's first sung note], shape: climb, arch or fall, peak_word, peak_syllable, peak_degree}`; `line_shapes[]` gives it for any line by section and line | write the line to that shape, its peak on that word; seeds give `keep_first` n and `then` |
| `stress[]` (added 29 Nov) | `{word, pattern: [0, 1, 0], why}` where the lexicon is wrong | set the word with that stress |
| `aimed[]` | a word and what it `lands` on (a pitch or a degree), `over` a chord, `where` in the line | that syllable lands as named |
| `designed_lines` | lines whose notes are given outright (song 32 had nine) | open question, below |
| `line_plans` | per section: which lines are the cell, seeded, designed or searched, and the searched lines' centre | (guidance for the search) |
| `harmony[]` (749.290) | harmony voices: `{voice: high, job: line}` (the words with the lead, a third to a sixth above) or `{voice: low, job: ooh}` (long notes under it); the place by `sections`/`lines`/`at`/`bars`, or `places: [...]` sung as one line; `options: {low, high}` | `lib/luthier/harmony.py` writes them (harm68's rules, any key and metre); kept apart from `players[]` so `parts.write` never sees them |
| `reading` (optional, 29 Nov; research vector D3's RV32.1) | how the design was read from the words: `{questions: {A1: answer, ...}, votes: {turn_line, key_word, high_point}, reader}` | nothing (documentation; lets a second reader's answers be compared) |
| `reading.lines[]` (added 29 Nov at the maintainer's 14:27 (3) and research vector G2) | each line's kind: `{section, line, kind}`, kind one of narration, report, reflection, title, turn, from the proposer's questions (M1 to M8, A to C) | let narration sit narrow and low, and give title, reflection and turn lines a turn of their own; read by the design route, never a gate |
| `parts_mode` (proposed, 29 Nov; research vector D5's V7) | `song` (default: moving parts stay under the voice, activity above it only in the gaps) or `hymn_lead` (the accompaniment carries the melody on top for a singing congregation) | not read yet by `parts.write`; to come with a rule file |
| `players[]` | each instrument's `jobs[]`: `sections`, `lines` or `bars`, or `at` a position, and the `job` in words from a fixed list (below) | write that part doing that job there, and nothing where its jobs say silent |

**Players' jobs (approved 29 Nov 11:50 with three changes):** each job is `{"job": <one name from the list>, "sections" | "lines" | "bars" | "at" (+ "until"), "options": {...}, "note": "words"}`. The parts writer reads only `job` and `options`; `note` is for people. Every position resolves through one shared function, `lib/luthier/design.py: where(entry, record)`, used by the melody side and the parts side alike.

**Players' jobs: the fixed list** (each a general function in the parts writer, the songwriting session's row). Each takes the record, the design and the job's own options:
- `figure`: a walking or picked pattern, named by its steps;
- `bare`: the root and fifth only, slow;
- `chord_on_beats`: right-hand or pad chords on the beats, held or repeated;
- `held_chord`: one chord a bar, no figure;
- `root_held`: one bass note a bar;
- `answer`: the line's last *n* notes, displaced (octave or interval), in the gap after the singer lands, ending by the next line;
- `sing`: another section's lines, displaced, with listed changes;
- `pad`: a held voicing, with optional added top;
- `swell` and `build`: a pad or part growing over listed bars;
- `state_cell`: the title cell played;
- `silent`: nothing;
- `hold`: one named note alone.

A job that isn't on the list stops the run until it is added (rule file first).

**`designed_lines`: decided (a), the maintainer 29 Nov 11:50.** A design names shapes and landings and the engine searches the notes, in the capability test too. The engine does not read `designed_lines[].notes` or `title_cell.notes`; they stay as the record of what a past song sang. (The question as it was put:) Song 32's verse 4, the Name's last line and refrain 3's lines 1, 3 and 5 were written note for note, not searched. The writer's rule is that the notes are the engine's. Two forms are possible:
- (a) the design may name only shapes and landings (`aimed`, `summit`, `title_cell.shape`, `line_plans`), and the engine searches the notes;
- (b) the design may also give a line's notes outright, as song 32 did.

The test "capable of the old engine" reads the same either way: every designed event of song 32 is carried. I'd propose (a) for new songs. For the capability test, it would show whether the engine's search can reach song 32's events without being handed the notes.

## `departures`: the song's departures in the Departure Cost Framework's own terms (proposed 29 Nov, at the maintainer's 14:16 item 4)

The engine already defines what a departure is, what it costs and how many a song may spend (Window 19.9; its sources and the full list are in `studies/production/SPEC_FOR_THE_DESIGN_LAYER.md`). This key carries those terms into the design. It invents nothing: each field is a field the spec already has, and each price is a row of the spec's tables.

**Why it is built this way.** Listeners have one prediction system, not one for each of harmony, melody and rhythm (19.9, the reason for the Departure Unit). A departure registers only when the listener can tell it from what was expected. So it must stand on a familiar frame (fix 80, Window 64's moderate departure), and it must not be masked by another one at the same moment (the Tradeoff Rule). A song that spends nothing delivers no payload; a song that spends everywhere has no frame left (the 1/f boundary). The design names where the spending goes, because where the song means something is the writer's to say, not the search's.

```json
"departures": {
  "type": {"primary": "Narrative", "secondary": null, "architecture": null},
  "budget": {"total": 8, "per_moment": 4, "schema_discount": null,
             "source": "Window 19.9 s3; 19.10 (no discount for Narrative)"},
  "familiar": {"profile": "fix 80 corpus profile", "class": "<the type-to-corpus map's row>",
               "bands": "middle half (25th to 75th) on every feature not chosen below"},
  "chosen": [
    {"id": "D1", "dimension": "arrangement", "what": "the band stops under the anchor word",
     "at": {"section": "...", "line": 3, "word": "..."},
     "price": 2, "row": "19.8: breaking the type's dynamic arc at a structural moment, 1 to 2",
     "discount": 0, "entries": ["silences[0]"],
     "why": "the world stops for the singer here; the voice alone makes the listener hear it"}
  ],
  "profile_departures": [
    {"feature": "range", "end": "high", "target": "75th to 95th", "why": "..."}
  ],
  "grid_breaks": [
    {"menu": "a 1-bar extension on a chorus (9 bars)", "at": {"section": "..."}, "price": 1,
     "row": "Window 37", "why": "..."}
  ],
  "plant": {"kind": "none | colour | motif | offer", "seed": {...}, "pays": {...}, "row": "11.21"},
  "hook_moment": {"at": {...}, "target": "at or near per_moment", "row": "19.9 s4 practical test"},
  "spent": {"total": 0, "by_moment": [], "left": 8}
}
```

| Field | What it is (in the framework's terms) | The engine must |
|---|---|---|
| `type` | the song type of Table A, and for a hybrid its secondary and architecture (additive, compression, transfer; 19.9 s5, Module 25) | take the budget from it; a hybrid takes the lower per-moment ceiling (the three accounting rules, v43 fix 5.7) |
| `budget` | the total and the per-moment ceiling of 19.9 s3, and the schema discount of 19.10 if the type has one; for a transfer hybrid, `before` and `after` (each its type's total, ceiling and discount) and the `transition` position, because 19.9 s5 resets the budget there | refuse a design whose `chosen` and `grid_breaks` sum over `total` |
| `familiar` | the frame the departures stand on: fix 80's corpus profile, the middle half of each melodic feature | keep every build inside the bands on every feature not named in `profile_departures` |
| `chosen[]` | each deliberate departure: `dimension` (harmonic, melodic, rhythmic, arrangement, structural), `what`, `at` (a position as elsewhere in this form), `price` (DU, from a named `row` of the spec's tables), `discount` (19.10, 0 or 1), `entries` (which other design entries carry it: a key turn, a silence, a summit, an aimed degree), `why` (what it means there) | write it at `at` and nowhere else; price every other moment of the build and keep it within the ceiling |
| `profile_departures[]` | fix 80's two or three features pushed outside the band, with the end and the target percentiles | score the build for landing in the target, not the middle |
| `grid_breaks[]` | items from Window 37's menu, 1 structural DU each | lay the form out with them; the chart and score mark them |
| `plant` | 11.21's plant: none, colour, motif or offer, with its seed and its payoff; a figure the build invents and restates (749.304) is `kind: motif` with `figure: build` | place the seed quietly where named; the payoff is the chosen departure it prepares |
| `hook_moment` | where the per-moment spend should peak (the hook, or the turn in a song whose hook is the turn) | report the spend there against the ceiling; the verses spend below it |
| `spent` | written by the engine, not the writer: the nominal DU per phrase, the total and what is left; registered DU and 11.23's flags beside it, as information | write it into the record and the test report |

**Rules that come with it, each with its reason:**
1. **A design entry that departs must be priced.** A key turn, a band silence, a summit above the passaggio, an aimed note on the 6th or 7th, a hook off the type's metric default: each costs DU by 19.5 to 19.8, so each must appear in `chosen` with its price. An unpriced departure stops the run, naming the entry. *Reason:* an unpriced departure is spent without being counted, and the ceiling no longer means anything.
2. **A required degree is not a departure** (v43 fix 5.7): landing the hook where Table A requires costs 0.
3. **Nominal DU governs** (v52 fix 1.1). Registered DU and the four flags are printed and rank nothing. *Reason:* registered DU can only be lower than nominal, so a ceiling read in it would loosen the budget by up to 2.5 times.
4. **The writer chooses the departures** (fix 80): the proposer offers them priced and the writer picks two or three. The engine does not add a departure the design does not name. *Reason:* where a song means something is the writer's; the search can only spend at random.
5. **Nothing is scored by closeness to another song.** The familiar frame is a band of the type's corpus, not one tune. *Reason:* the writer's 14:13 order; and a band is what fix 80 and Window 64 measured, never a nearest neighbour.
