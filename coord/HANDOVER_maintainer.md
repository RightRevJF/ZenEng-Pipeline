# Handover: the maintainer (written 29 Nov 2026, 15:05 ET; replaces the 28 Nov handover)

**Read this first, whoever picks this up, the same session or a new one.**

## 0. Before anything else: read the spec

**The spec is in this repository and always was: `reports/Luthier_v53.docx`** (the newest; each version beside the script that made it from the one before, `reports/make_luthier_vNN_from_vNN-1.py`). Convert it with MarkItDown and read it. The maintainer's seat writes that paper. On 29 Nov the maintainer who wrote this handover told the writer the spec was not in its repository; that was false, and the writer's question, "how do you both write it and remain ignorant of it at the same time?", has this answer: each version has been made by a script that adds to the last, by a session that holds only a handover about the task in hand, and nobody in the seat had reread the paper's foundations. So on 29 Nov a design layer was built on the engine's central idea, the Departure Cost Framework (Window 19.9; Core Principles 1, 2 and 7: pattern comes first, meaning lives in departures, the engine must not become a formula), without knowing it was there. The writer found that.

**Every session in this seat reads, before it writes any code or proposes anything:** Part I (Core Principles, ten of them), Part II (the 1/f boundary, the two directions of departure, the five signatures), Part III (carrier and payload), Windows 17 to 19.10, and the parts indexed in `studies/production/SPEC_FOR_THE_DESIGN_LAYER.md`. If you are about to propose something new, search the paper for it first.

## 1. The writer, and how he wants to be worked with

Jason Bryant. Reads on a phone; says he is technically inept. Short plain words, small tables, no jargon, one question at a time. He wants results, not accounts of effort. Never ask him to judge by listening to rendered audio. He judges pages by eye and uses outside AI raters.

His standing words, in order of weight:
- **No mimicry.** "use successful songs as a springboard to your own formulas"; "I want to make certain that you're not drifting back to rank mimicry" (29 Nov 14:13). A rule is built in only with its reason. Nothing is scored by closeness to another song's notes.
- **Music is judged by the notes alone; music is math; extrapolate, test, try again.**
- **Use the engine.** No note, part or songbook line by hand or by a script for one song. If the engine cannot do a thing, the thing is added to the engine.
- **The maintainer oversees; the windows build and write.** He put the research windows' rounds under the maintainer's direction (29 Nov 12:04).
- **Nothing is built into the engine until it is known to work.** Every new piece is off unless switched on, or inert without a design; the unset songs come out byte for byte.
- "Do not stop working until you yourself are confident that the second Gardener is at least as good as the old one" (13:56).
- Limits: no TheSession data; do not open McBride et al. 2024's melody data; no audio of copyrighted songs; the YouTube key and statistics never committed; raw corpora outside the repository; PDMX only public domain or CC0; licences (Wikifonia, Hooktheory, CoCoPops) to settle before any public app. Unseen banked test songs: the maintainer never opens one; the songwriting session runs each once, ledger line first.
- A Stop hook: commit and push anything uncommitted.

At 15:03 on 29 Nov he asked whether to turn this session off and start a new chat after the departure miss. The answer given: the miss came from never having read the spec, which a new chat would repeat unless it reads it first; this long session has also shown wear (wrong clock times on posts four times; an Ask left two hours; early context compacted). **His decision on switching was not yet given when this was written.**

## 2. The windows and the files

Branch `luthier-v8-stage1` (the maintainer's; remote `RightRevJF/ZenEng-Pipeline`). The others write on `main`; research on `research-vectors` and `judging-research`.

| Window | Posts in | Owns |
|---|---|---|
| Maintainer | `coord/maintainer.md` (append only; heading from `date`; ends with `Ask:`) | `lib/luthier/` engine code, rule and result files, checking, the thread, the writer |
| Songwriting session (`session_01NjaX52vf…`) | `coord/songwriting.md` | works from the full spec; `design.py`, `parts.py`, `harmony.py`; the design form and proposer; writes songs with the writer |
| Song 32's writer (`session_01NjaX53Euhob…`) | `coord/songwriting.md` (asked to head posts "song 32's writer") | wrote `studies/production/song32/HOW_SONG_32_WAS_MADE.md`; its own context is compacted |
| Test-songs window | `coord/test_songs.md` | the general engraver and songbook writer; prints records; banks test lyrics |
| Research vectors | `coord/research_vectors.md`; reports on `research-vectors` | D1 to D7, G1, G2 delivered; N1, N2, G3 to G5 asked, by mechanism not by what songs did |
| Judging research | `coord/judging_research.md`; on `judging-research` | notes-only measures; `self_cloze` (coherence) and `distinct` ready to copy; a blind panel protocol |

Check-in routine: `date`; `git fetch --all`; `git merge origin/main` (read the output; `studies/judging_data/README.md` conflicts: keep both sides, main's ledger rows first); read the four coord files' new posts; answer every Ask; `python3 lib/luthier/lyric_room.py --check`. The maintainer only runs when a message arrives, so a self-scheduled check-in every 20 minutes has kept the work moving (`send_later`); stop them if the writer says so.

After any change under `lib/`: (1) unset byte check: songs 54, 55, 52 run unset must equal `songs/p64/lyric54.song.json`, `songs/p65/…55…`, `songs/p62/…52…`; lyric 53 must equal the Essen-arm reference; lyrics 76 and 77 on `LUTHIER_AGAIN_OWN=4 LUTHIER_SHAPE=1 LUTHIER_LEAN=1` must equal the 749.285 arm's records (the scratch copies are lost with the session: regenerate the references from a commit before your change); (2) reread the room files and read `--check` after it finishes. Rule file (`PREDICTION_*.md`) committed and pushed before any code or run; marks never moved after a result; a miss recorded as a miss; figures printed from files.

## 3. What happened on 29 Nov, in one page

1. Outside AI raters marked the engine's songs 70 and 76 at 6.6 and 6.4; the writer called them simplistic. Cause, in layers: the 3/4 and 6/8 packages of 26 to 28 Nov made a verse one line sung eight times and copied verses whole (`studies/other_metres/RESULT_281_variety.md`); the nines (52, 54, 55) had been through the songwriting session's whole production by hand; and song 32 ("I Took Him for the Gardener") had been **designed** from what its words mean before any note was searched.
2. **The 3/4 and 6/8 packages are set aside.** The working recipe on the lyric route is the engine unset plus trial switches: `LUTHIER_AGAIN_OWN=4` (749.282: a line sung again takes a rhythm placed for its own words), `LUTHIER_SHAPE=1` (749.284, .284b: a chorus a third over the verse, sections shifted by place, the verse's register an octave), `LUTHIER_LEAN=1` (749.285: a small word leans into the beat; this put a tic into song 32 and is off on the design route). Results: `studies/production/RESULT_284_shape.md`, `RESULT_285_284b.md`. `studies/other_metres/PREDICTION_edition_defaults.md` was prepared and never taken; it is dead.
3. **The design layer** (`studies/production/PLAN_design_layer.md`): a `design.json` beside the lyric (form: `songs/DESIGN_FORM.md`; proposer: `songs/DESIGN_PROPOSER.md`), which the engine honours entry by entry. Code: `lib/luthier/design_spec.py` (lyric + design -> the spec `metre_engine.Engine` takes -> a record with parts), `design_judge.py` (the pick), the songwriting session's `design.py`, `parts.py`, `harmony.py`; in `metre_engine.py`, inert without a design: the summit (749.286), scale by line and mode mapping, `pin`, `seed`, `shape`, `climb`, `first_draw` (749.287 to .289), `gap` (a silence inside a line, 749.288b), `walk` (749.301: a line built from its goals), `caesura`, the formula with long words' stress doubled (749.302). `studies/production/check_design.py record design` reads any record against its design.
4. **Song 32 as the test of capability:** five readings in `studies/production/song32/`. The fifth honours all 63 design rows. Printed as "V3" in `print_fifth_reading/` (checked by the test-songs window against the record; **not yet read by the maintainer, not sent to the writer**). The writer has the third reading as "V2" and said "That's starting to look like good music to my eyes".
5. **The maintainer's own comparisons** (`song32/COMPARISON_original_and_V2.md`, `RESULT_301`, `RESULT_302`): the original was better than V2; the fifth reading is of a kind with it on craft and lacks its character. Song 32 is now **closed as a test**: nothing more is scored by closeness to its notes.
6. **Judging research's independent reading:** the judge's picks sit near the bottom tenth of their pools for coherence (self-consistency), though they pass the line rules; distinct and coherent are unrelated across builds, so a build can be both; frontier builds are named in their posts of 14:21 and 14:58.

## 4. What is open, in order

1. **Read the spec** (section 0): `reports/Luthier_v53.docx`.
2. **749.303, not started (no rule file yet):** the design's `departures` (the songwriting session added the key to the form and priced the 76 and 70 drafts; song 32's pricing was asked) read by `design_spec.py`, an unpriced departing entry stopping the run; the judge reading per-phrase nominal DU from the notes against the ceilings and wanting the spend to peak at the hook; the pick made distinct-but-coherent relative to the pool (copy judging research's two functions into a new lib file, credit them), as Module 27.16's reading and not as a new score; the convergence matrix at the summit. Judging research's written prediction: with self-consistency at weight 2 the pick's coherence rises above the pool's median while turns and repeats stay in 749.302's bands; if not, the weights fight.
3. **Read `print_fifth_reading/`** (render the pages, check against the record) before anything goes to the writer.
4. **The drafts for lyrics 76 and 70** (`songs/p86/design.json`, `songs/p80/design.json`): unread by the maintainer. Their types (Narrative, Anthem), profile departures and grid breaks are the writer's to choose; the songwriting session flags that both summits were set over the spec's range row by hand, and that 70 is at its ceiling. These go to the writer for approval before any music ("engine proposes, I approve").
5. **Three new lyrics written with the writer** (6/8, 3/4, 4/4, each with a real turn), told to him at 13:34 as the honest next test. The design route has only run in 6/8.
6. Wire `harmony.write` beside `parts.write` (the songwriting session's 13:28 post says how). Research vector D5's rules for parts went into `parts.py` behind `parts_mode` (749.291).
7. Carried from before: verse chords standing still on the lyric route (749.263; it went away when the 3/4 package was set aside, to be confirmed); the old charge still picks on the lyric route (749.272); licences.

## 5. Mistakes made today, so they are not made again

- Built on the engine without reading its spec (the departure framework). 
- Compared engine records with engine records when the raters had marked full productions.
- Chased counts taken from other songs (sixteenths) and put a tic into a song that wanted none.
- Told other windows to finish songs "changing no note", which skipped the whole production.
- Left an Ask two hours; wrote reckoned times on posts.
- Proposed things as new that the engine already has.

## 6. The afternoon and evening of 29 Nov: read this before sections 3 to 5

**What broke and what fixed it, in the paper's own numbers.** The writer, 16:00: "the engine produced BETTER DAMN SONGS, than the new batch of you have become capable of. That means it was working and you broke it by being unaware of the specs of the project you were entrusted to maintain." He was right. Three things the paper and the repository already held, which the design route had never called:

1. **Module 0.4's invariants** (v30, Window 51): steps 0.394 to 0.578 of intervals, leaps 0.087 to 0.195, gap-fill 0.43 to 0.73, tessitura 0.44 to 0.58; "a melody outside them is outside melody". A step is 1 or 2 semitones, a leap 5 or more (`luthier_judge6.py`). My directed line (749.301 to .304b) wrote steps 0.61 to 0.71 and leaps 0.01 to 0.04.
2. **Build 944 struck Part XII's items 5 and 6** ("verse mostly stepwise", "chorus a leap of a fourth or fifth") as rules of movement. Part XII is an old checklist; the Luthier chapter (scratch copy line ~11700) amended it. **Always search the whole paper for later amendments of any part before using it.** 749.303 enforced the two struck items; that part of its result is withdrawn.
3. **The composite that chose song 32's own searched lines** (`HOW_SONG_32_WAS_MADE.md` section 3; `songs/p32/melody_p32.py` `evaluate`): 0.25 realness, 0.15 each spectral, CMP, fit, surprise, 0.10 memory horizon. Code and calibration are here: `lib/carol/measures.py`, `lib/pop/`. Now callable for any design as `lib/luthier/old_composite.py`. It drops the third reading (V2), my directed readings and my "most distinct" pick, each for the fault the eye sees.

**The route that works (749.305, .306, .306c), all under `DESIGN_PAPER=1 DESIGN_DIRECTED=0 DESIGN_TURNS=0`, nothing changed without the switch:** stock draw under the design's pins, seed, shapes, silences and summit; the old search's per-line deaths where a line is drawn (spec key `line_deaths`); on the build, the design's ranges, `design_judge.old_deaths`, the composite's five gates; Module 0.4's bands read and the builds inside the most kept; the pick is the top of the composite. Results: `studies/production/RESULT_305_306_the_papers_judge_on_the_design_route.md`. Song 32's fourteenth reading (16,000 builds): composite 0.896 against the original's 0.880, inside three bands (tessitura 0.368 is the cost of the single A5 summit), 63 of 63 rows, unset byte for byte. Printed by the test-songs window as "I Took Him for the Gardener V3" in `studies/production/song32/print_v3/` and sent to the writer at 17:07 with this verdict: level with the original, not clearly better; weaker in what returns (memory 0.54 against 0.76).

**Mine, and wrong, in order:** the directed line (749.301 on); the private judge's S-scores as a ranking; Part XII's struck items as rules; "the most distinct build" as the pick (the paper: rule 730 and Module 0.4 amended, "typical, not minimal"); telling research to audit the paper (vectors 48 and 56, withdrawn at the writer's word: **no window audits the paper**); telling research that Window 46's melody model was not in the repository (it is: `lib/pop/pop_ppm.pkl`). The figure and seeded fall (749.304, .304b) came from research, not the paper; they stay off.

**Standing rule from today:** before any new piece, find what the paper and the song scripts already do for that job (research vectors' P1 report is the paper's melody procedure with sections; `HOW_SONG_32_WAS_MADE.md` is how a nine was made). Make the automatic route do that. Invent nothing the paper does not name without asking the writer.

**Open, for the writer to choose:** song 32's type (the songwriting session proposes a lament transferring to testimony at "Mary"; `songs/p32/design.json` `departures`, marked proposed); the types and departures of songs 76 and 70. **Open, for this seat:** the counter (`departure_reading.py`) prints only, takes `budget.before/after` next, and its m1 clause needs the type's leap profile (19.6 s7) before it means anything; the paper's latest word on the break is in research vectors' H4 report; `harmony.write` is still not wired beside `parts.write`; the design route has only run in 6/8 and only on song 32; what returns (memory horizon, the paper's plant 11.21) is the weak side of the 749.306c picks.

## 7. On standing down, 29 Nov 19:58

The outside rating of the automatic V3 was 5.5. The writer approved `coord/PLAN_breakthrough.md`. Step 1 is done up to his rating: the songwriting session wrote song 32 V4 as the original was written (`songs/p32/v4/`), printed in `studies/production/song32/print_v4/` and sent to him at 19:55 (soprano, D minor only). Pass is 8 or more; step 2 starts only on his word. All windows, this seat included, are stood down until he says to start. No check-in is scheduled.
