# Research vectors: the ideas folder (map for the 27th)

**Start with `ONE_PAGE.md`:** the system in ten lines, every number quoted from an output below. **The questions left for the 27th are in `OPEN_QUESTIONS.md`.**

**To rebuild every output:** `sh run_all.sh`. It runs each script and rewrites its `.txt`. Made-up songs only; nothing is fitted.

## Reading-day pages (ORDER_the_reading), one cause each
- **First field (ends of groups):** IDEA_end_weight, IDEA_reset, IDEA_strict_end (holds the one cause), IDEA_short_last (a caution: understanding, not a rule).
- **Second field (cutting the stream):** IDEA_error_boundary, IDEA_doorway, IDEA_evidence_adds.
- **Third field (time):**
  - IDEA_braking;
  - IDEA_the_beat_band;
  - IDEA_the_breath_before (marked a LEAD, not an idea).
- **Fourth field (compression):** IDEA_span_after_compression, IDEA_the_template, IDEA_the_redescription.
- **Fifth field (children finding units):** IDEA_the_learned_cue, IDEA_the_rhythm_class, IDEA_the_learned_categories.
- **Sixth field (oscillators):** IDEA_the_attending_oscillator. Paused by rule 17.

## Job B: the one cause made mathematics
| Page | Script → output | What it holds |
|---|---|---|
| JOB_B_open_load | `open_load.py` → `open_load.txt` | When each line's end is certain; s(t), H, Ω, peak, U; the arrow (song 1) |
| ONE_PAGE (table) | `one_page_check.py` → `one_page_check.txt` | Every ONE_PAGE quantity on songs 1, 2, 3a, 3b |
| JOB_B_second_song | (the same) | Song 2; what each quantity would have the engine check on a draft |
| JOB_B_third_song | (the same) | Swaying timing: σ and z |
| JOB_B_exactness | `kinds_by_modes.py` → `kinds_by_modes.txt` | Kinds as peaks at the ear's blur h; the unit chosen without a threshold |
| JOB_B_the_ear | `the_ear_check.py` → `the_ear_check.txt` | The rest from the open load; pitch priced by test songs' K₀ |
| JOB_B_the_frame | `the_frame_check.py` → `the_frame_check.txt` | Pitch classes found from cents (major, and seven equal steps) |
| JOB_B_the_beat | `the_beat_check.py` → `the_beat_check.txt` | The beat found from seconds at 60, 120 and 180 bpm |
| (end to end) | `pipeline.py` → `pipeline.txt` | Seconds and cents in, the whole table out (written line cuts) |
| JOB_B_found_lines | `the_lines_check.py`, `found_lines.py` → `.txt` | Line ends found from signs on the notes, and every quantity on the found cuts |
| JOB_B_the_return | `the_return.py` → `the_return.txt` | The return as an end-sign; formulas' even song read in full |
| JOB_B_the_blur | `kinds_by_modes.py` (at h = 0.05) | The blur for lengths against the literature: a category width, not discrimination |
| JOB_B_shared_song | `shared_song.py` (others' scripts read-only from /tmp) | Test songs' and formulas' listeners on my song 1; mine on test songs' song |
| JOB_B_constants | (all scripts) | Each named constant: sourced, derived or still named |
| JOB_B_fourth_song | `one_page_check.py` (song 4) | Two levels of return: inner figures and whole lines together |
| JOB_B_formulas_songs | `shared_song.py` (part 4) | Formulas' three songs: where my rest and theirs part, and why |
| (the arrow) | `arrow_check.py` | A palindrome gives exactly 1; every song's arrow on written and found cuts |
| JOB_B_rate | `one_page_check.py` (the rate line) | Bits a second, line by line: a join with formulas' IDEA_the_rate |
| JOB_B_online_signs | `online_signs.py` | Each end-sign's weight learned line by line; a gap between silence in the open load and the learned chance |
| (audit) | `audit_one_page.py` (run last by run_all.sh) | Every number ONE_PAGE quotes, checked against the outputs |
| JOB_B_instrument_join | `instrument_join.sh` (formulas' instrument read-only) | Formulas' instrument on my songs: agree on song 1, part on 2 and 4 |
| JOB_B_fifth_song | `online_signs.py` (song 5, three ways) | The end-sign changes halfway: absences, present only, and a third way |
| JOB_B_commit_by_chance | `commit_by_chance.py` | The commit rule read by the learned chance: more held early, where signs are still being learned |
| JOB_B_joint_read | `joint_read.py` (my found ends into formulas' read_lines.py) | The two systems as one command: 3 of 4 agree |
| (one command) | `listen.py "<tune>"` (same tune format as formulas' read_lines.py; lines found unless --told) | My side of the summary's step 1; reproduces ONE_PAGE (audited) |
| JOB_B_one_instrument | `one_instrument.py` (told only sound) | THE ONE INSTRUMENT: my ends handed to formulas' ledger, both readings side by side, every difference marked |
| JOB_B_inner_figures | `one_page_check.py` (the inner pass) | The nest inside a line, from found figures |
| JOB_B_one_way_frame | `one_way_frame.py` (songs 6 and 7) | The frame read one-way: song 7's return lost when a class arrives between |
| JOB_B_return_cents | `the_return_cents.py` | The return by intervals in cents: one-way, frame-free; song 4's moved figure not a return |
| JOB_B_return_cents | `return_cents_downstream.py` | Song 4 cut three ways; every quantity read on each |
| JOB_B_return_cents | `the_return_cents_noise.py` | A singer's error: steps hold to ±30 cents, raw cents fail by ±30 |
| JOB_B_return_cents | `the_return_snapped.py` | Classes fixed where first heard do not mend it; running means at R 50 partly do |
| JOB_B_return_cents | `the_return_revised.py` | The one cause applied to the return: wins on both rows to ±30 cents |
| JOB_B_return_cents | `long_sign_revisions.py`, `long_sign_pulse.py` | "Long" by median, by mode, and against the found beat (song 2: 18 → 5 revisions) |
| JOB_B_return_cents | `the_cut_after.py` | The revised return and the beat joined: the cut for after the reading |
| JOB_B_return_cents | `the_cut_after_tempo.py` | A ±10% drift breaks the rigid-grid beat (songs 1 and 5) |
| JOB_B_return_cents | `the_beat_window.py`, `the_beat_window_sung.py` | The beat tracked (level from gaps, speed from 8 notes): 23 of 24 under drift; nothing lost to pitch error |
| OPEN_QUESTIONS 4 | `kind_width_drift.py` | h = 0.25 gives the written kinds under every drift; 0.1 to 0.4 is the working band |
| OPEN_QUESTIONS 3 | `commit_by_margin.py` | The margin rule holds most line ends open; it fits the beat level, not ends |
| OPEN_QUESTIONS 8 | `ear_and_account.py` | The ear's saving and the account's: agree on the three songs with most to save; ρ 0.60 on 6 |
| OPEN_QUESTIONS 7 | `paid_and_held.py` | Paid and held, line by line: near independent |
| OPEN_QUESTIONS 11 | `the_open_level.py` | The beat's level carried open, read both ways: 24 of 24; open only in song 2 |

## Where ONE_PAGE's table comes from
- **Spans and unit; σ and z; kinds; sign; ends and stanzas; H, Ω, peak, U, λ; rules; account; arrow:** `one_page_check.txt`, song 1.
- **The frame:** `the_frame_check.txt`.
- **The rest and the ear's cost a note:** `the_ear_check.txt` (from steps) and `the_frame_check.txt` (from cents: 4.54 bits).
- **The account priced by the ear (65.6 of 94.1 bits):** `the_ear_check.txt`.

## Debate and older work
In reports/research_vectors/: debate/ (23 Dec, closed), variation/ and time_away/ (19 Dec), momentum/.
