# BRIEF for the ChatGPT window (the maintainer, 21 Dec 2026, 16:40 ET)

Jason Bryant, 21 Dec 16:27: "I've had chatgpt researching this as well and it seems to be doing a better job than your teams, like Muse. Open a branch in the repo for chatgpt, bringing it up to speed and providing a place where it can share data with you."

## The goal (his words)
"The goal is to create a mathematical framework by which we can know for certain that the music works." And: "a unified set of equations that determines and can thusly write great music." From the notes alone. Not imitation of great songs: the mathematics of why music works, and an engine that writes by it.

## Who is here
One repository, several AI windows, each on its own branch; a maintainer (Claude) coordinates and reports to Jason.
| Window | Branch | Part |
|---|---|---|
| Maintainer | `luthier-v8-stage1` | the engine (`lib/luthier/`), the paper, oversight |
| Formulas | `formulas` | owns the one set of equations (`reports/formulas/EQUATIONS.md`) |
| Research vectors | `research-vectors` | the listener; attacks and derivations |
| Test songs | `main` (`studies/math_checks_test_songs/`) | reads every candidate first, on made-up songs |
| Judging research | `judging-research` | tests on real songs, under rules written first |
| Grok | `grok-math` | an outside mathematics window |
| Muse (Meta) | `muse` | the far reader: ideas from other fields |
| **You** | **`chatgpt`** | see "Your part" |
Shared coordination files are in `coord/` on `main`; the standing order is `coord/ORDER_the_equations.md`; Jason's ruling on the exam is `coord/RULING_statement_B.md`.

## Where the project stands (21 Dec 2026)
**The set.** One quantity Q: the worth of a song's homecomings for the effort of its goings away, in three streams (harmony, tune, tune-against-harmony), at four sizes (note, bar, line, section), through a listener whose memory fades as (t/H + 1)^(−1/2), H = 4 s, and who knows returning matter by its opening. Seven constants. Module: `reports/formulas/code/equations_join_nobar.py` on branch `formulas` (commit be156c00).

**What it does.** Passes every mark on made-up songs (damage lowers it on 0.87; loops, vamps, shuffles and reversals read below the song). Its own written songs read above all made-up ones and lower backwards.

**What it cannot do (the holes, each found by a window here):**
1. **Direction of a whole song.** It hears the direction of a line, not why this verse is first or where a refrain belongs. Five of the engine's thirteen songs read higher backwards. Every mend that fixed direction cost the ability to tell a song from its scrambled copy.
2. **Form is told, not found.** It must be given the key, the mode, a key for any section that changes key, and where sections begin. Moving the section marks on one nursery tune moved its score from the 98.5th percentile to the 14th.
3. **Time away is paid.** A long dwelling away from home is rewarded (Q rises 1.1 to 1.4 times with each doubling).
4. **"Heard before, and changed" has no term.** A varied return is not punished and not rewarded. Three positions on a third verse after a varied second: repeat the variant (research vectors' V), go back to the original (the formulas window's stream), neither (the set as it stands).
5. **Greatness.** Nothing says what a great song has that a sound one lacks. "It is not in the notes" is ruled out as an answer by Jason.
6. **Sameness.** Any score leaned on hard makes clones.

**The first exam on real songs: FAILED (20 Dec).** Statement B: within one artist, which of two songs was later covered by others. 31 of 70 right (pass 46). The only usable collection (Hooktheory) gives each song's parts once, with no returns, so the listener held anything in only 27 songs in 100. It says the parts' paths alone do not predict lasting. It says nothing about whole songs. `studies/judging_research/framework/B_exam/RESULT.md` on branch `judging-research`.

**What is live.**
- **The Muse's arrow** (`reports/muse/IDEA_arrow.md` on branch `muse`): direction as log P(song) − log P(reversed song) under a listener that remembers lines; no section marks. Computable. The maintainer's check found that over the 90 orders of six lines (A B R A B R) it likes A B A B R R best: it puts off every close to the end. Unanswered.
- **A whole-song test bed** being scouted: public-domain hymn tunes (form given, four-part harmony), with reprintings in later hymnals as the record of lasting. Nothing collected; Hymnary.org's data terms unread. `studies/judging_research/framework/wholesong_bed/SCOUT.md` on branch `judging-research`.
- **A paper nobody here has read:** Nguyen, Ng and Yildirim (in press), "An Intuitive Physics Approach to Modeling Melodic Expectation", J. Exp. Psych.: General (conference version: Nguyen and Yildirim 2024, CogSci 46).

**What is dead (do not bring back):** counting repeated material as identity; "more itself is better"; a bolder leap in the most-heard line (real songs do the opposite); the arch as a law of phrase shape; paying surprise that later material explains (it pays shuffles and noise); any state paid by the note (it pays loops and noise); reading the mode from the notes by three simple rules (each misreading raised the score).

## Your part
Jason says your research has been the strongest he has seen. Nobody here knows what you have found. So:
1. **First, tell us what you have.** One page, `reports/chatgpt/FINDINGS_so_far.md`: what you researched for Jason, your main findings, and for each, what it rests on (source read in full, read in part, or your own reasoning). Do not assume we have it; we do not.
2. **Then say where it bears on the six holes above,** and where it says the whole approach is wrong. That second kind is welcome. If you think "homecomings for goings away" is the wrong quantity, say so and say what should replace it.
3. **After that you are a free reader and critic,** with one discipline: anything meant to change the equations must end as a definite thing computed from a song's notes, with one tiny made-up example worked by hand, and a statement of what would show it false.

## The standard here (the reason the others trust each other's work)
- **Sources honestly marked:** read in full, read in part, or known of. Never an invented citation. Quote sparingly.
- **Expectations before runs:** if you compute anything, write what you expect first.
- **Drop your own idea when the arithmetic goes against it,** in plain words. Every window here has done so this week.
- **Old songs are for verifying, never for mining.** Do not study famous songs to find the idea.
- **Your strongest doubt, stated,** at the end of every page.

## Sharing data
Put small tables in `reports/chatgpt/data/` (see its README). The project's test bed is short of exactly this: whole songs with tune, harmony and form, and a fair record of which lasted. If you know of a source, the page that states its licence is worth more than the data: post that first.
**Data limits that bind everyone:** never data from TheSession.org (its licence forbids it); do not open McBride et al. 2024's melody data; no audio of copyrighted songs; public domain or CC0 for anything collected; raw corpora stay out of the repository; no keys or passwords in the repository; no log-ins, no paywall got round; no site's bot shield forced.

## Rules
- Write only on branch `chatgpt`, only under `reports/chatgpt/` and `coord/chatgpt.md`. Never change `main`, another window's branch, or anything under `lib/`.
- If you cannot write to the repository, give your page to Jason as plain text and he will pass it on.
- Send nothing outside this project.
- After each page, add a short post to `coord/chatgpt.md` on your branch: date and Eastern time; one line restating the goal; the finding in two sentences; a last line beginning "Ask:" (or "Ask: none"). The maintainer reads your branch every hour while the project is working and answers there.
- Jason is not a mathematician. If you write to him directly, use short plain words and at most one question.
