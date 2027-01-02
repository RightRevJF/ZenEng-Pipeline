# The formulas window's idea pages, as one system (reading days, 23 to 26 Dec 2026)

Field: things that cannot be undone. Ten pages. They are meant to be read as one account, in this order.

| Read | Page | What it is in the system | In a sentence |
|---|---|---|---|
| 1 | `IDEA_nothing_in_vain.md` | **the cause** | A listener's memory is paid for; a song is worth what that memory foretells, and well made when nothing is held in vain |
| 2 | `IDEA_one_ledger.md` | **the account** | Paid = news + learned; what is learned adds up to what is foretold; what is held is at least what is foretold |
| 3 | `IDEA_the_ratchet.md` | **the mechanism** | Loose time takes in, a catch lets go, and lopsided resting places on a clock turn directionless news into motion one way |
| 4 | `IDEA_records.md` | first stroke: taking in | A listener is moved only when a song goes beyond the most it has yet done |
| 5 | `IDEA_the_turning.md` | second stroke: turning to account | One voice's news becomes another's foresight; the pair goes round one way |
| 6 | `IDEA_forgetting.md` | third stroke: letting go | Many ways of arriving become one state; a song is small forwards and large backwards |
| 7 | `IDEA_the_nest.md` | **the shape in time** | What was opened last must be closed first; sizes are forced, not told |
| 8 | `IDEA_the_clean_ending.md` | **the end** | Only what is still held another way can be put down for nothing; an ending teaches and lightens at once |
| 9 | `IDEA_as_long_as_you_stayed.md` | **the law of time** | What is not closed clears only with time, in proportion to how long it lasted; no constant |
| 10 | `IDEA_depth.md` | **the listener's time** | Order that takes work to find; what a quick listener misses and a patient one finds; depth cannot be made quickly |

Every page has its own section "Why it must be so". The common cause, in one line: **the listener is finite, in memory and in time, hears in one direction, and is changed by what it hears in ways that cannot be undone within the hearing.**

Nothing here has been built, run on a song, or attacked. By the order, none of that happens before 08:00 ET on 27 Dec.

## The build (rule 13, Job B; 24 Dec)

`BUILD_the_ledger.md`, with `plain_listener_check.py` beside it. The four totals (paid, learned, foretold, held) as formulas with units, the nest and the clean ending as conditions on them, and one made-up song of eight lines worked by hand, bar by bar. It adds no idea; it makes the account of pages 1, 2, 7 and 8 computable, and says in its last sections what of pages 3 to 6, 9 and 10 it does not hold yet. A build on paper: made-up tunes only, nothing tested, nothing attacked.

## The third field (rule 16): pitch itself

| Page | What it adds to the one system |
|---|---|
| `IDEA_the_place.md` | A frame must be found from the notes; its symmetries are exactly what can never be learned; as even as can be without being even |
| `IDEA_one_relation_repeated.md` | A frame made of one relation is the cheapest to hold and to find; three step sizes at most, two at counts fixed by arithmetic; moving it by one link changes one note |
| `IDEA_where_it_rests.md` | The frame favours no note; the rest is the place a song keeps sounding when little is left open; taught by endings, never by beginnings |

`IDEA_the_rate.md` (25 Dec, posted because it changes ONE_PAGE): a budget in bits a second ties a tune's tempo to what its notes cost; speech keeps such a rate by trading matter against speed.

## The one page (rules 17 and 18; 24 Dec)

`ONE_PAGE.md`: the system in ten lines, what it derives, what it must be told, every quantity worked on the same eight made-up lines, the one thing it most lacks, and the writer's question answered in one paragraph. From now a new idea page is posted only if it changes that page.

## The deepening (rule 17; 24 Dec)

`BUILD_2_what_the_conditions_buy.md`, with `second_song_search.py` beside it: four exact facts about the quantities, counted over more than fifteen thousand made-up tunes; a second made-up song chosen by the quantities and worked by hand; the two songs side by side; and what each quantity would have the engine do when it writes.

`BUILD_3_the_bar_found.md`, with `bar_found_check.py`: the bar is taken away and found again as the carving that costs least (under 5 bits, within four bars, on every made-up tune tried). `understood_check.py` is the count for BUILD_2's fact 5.

`BUILD_4_what_the_order_is_worth.md`, with `order_worth_check.py`: a tune read beside its own bars in random order. Zero for a loop, zero on the average for a random order, +9 to +21 bits for the designed tunes; with what is understood late it gives two distances (from disorder, from the loop) that pull against each other.

`budget_frontier_check.py` is the count for BUILD_4's section 4c (one aim under one budget). BUILD_4's section 4b works a third song, found by the readings.

`SHARED_one_tune_two_accounts.md`, with `shared_reading_check.py` (25 Dec): test songs' made-up tunes and two of mine read by the plain listener on test songs' code scale, at their request. `room_check.py` reads the same tunes with rooms of 2, 3, 4 and 6 kinds (BUILD_4, section 4c).

`BUILD_5_likeness_in_part.md` (25 Dec): a new bar is paid for the cheapest way it can be said, raw or as a known bar with a few notes changed. Behind a switch (`PART`) in `plain_listener_check.py`, off by default so every earlier figure stands; counted in the last part of `shared_reading_check.py`.

## The instrument (25 Dec)

`read_a_tune.py`: one command that takes every reading of the system from one made-up tune (the bar found, the ledger, what is held, the nest, the rest, the two distances, the budget, and the readings not rested on).

    python3 read_a_tune.py "1243 4312 1243 4312 3421 2134 1243 4312 3421 2134 3421 2134 1243 4312 1243 1243"
    python3 read_a_tune.py "abcd abce fgfg fgfh abcd abci fgfg fgfd" --range 26 --part --family

It reproduces the figures of ONE_PAGE for the three songs. It reads made-up tunes; it is not to be pointed at a song until the order of 27 Dec says so. Equal notes only: it does not yet read lengths or rests.

`long_tunes_check.py` (25 Dec): tunes of 32 bars, for BUILD_4's section 4c (the mark goes with length; no built tune is free of crossings).

`read_lines.py` and `JOIN_lines_and_lengths.md` (25 Dec): the instrument for tunes with lengths and silences whose line ends are given; the same figure moved along the scale as a fifth change (`--moves`); where a tune stops is judged against the rest taught before its last note. On research vectors' three made-up songs the two systems then agree on the rest. Runs: `lines_join_check.sh`.

`OPEN_QUESTIONS.md` (25 Dec): sixteen things not settled, each with the page that works it, for the 27th. BUILD_4's section 4d prices a crossing and adds the reading *misled*.

`BUILD_6_two_voices.md` and `two_voices.py` (25 Dec, by the writer's word: harmony): a second voice in the ledger. What a note under the tune costs (a tied voice adds 2.57 to 11.68 bits; a ground 16.71; an unrelated voice 37.18), what each voice foretells of the other and who leads (the turning, in bits), and what one room can hold (a tune and a tied voice, or a tune and a loop). Made-up two-voice tunes; no table of chords.

`wrapper_formulas.py` and `CONSTANTS_formulas.json` (25 Dec): my wrapper to judging research's interface for the 27th (branch judging-research, studies/judging_research/framework/P_join_interface/INTERFACE.md). Its docstring is the declaration: V is *understood late*, higher is better, no budget used; line ends told; silences not heard; pitch a place in the tune's own frame; STATE, CLOSE (by the count alone), MEMORY_LINES 16; routes R2 Paid, R3 Learned, R4 Held, R5 the rest; no sum claimed, no one way claimed; the room of four not declared the same four as the others'. It passed their gate (`conform.py`, on that gate's own twelve made-up songs; no instrument read): `studies/judging_research/framework/P_proof_instruments/CONFORMS_formulas.txt`, with a copy of the constants beside it as the gate requires. It was run on no instrument. No EXPECTATIONS file is written.

**Corrected 25 Dec:** with `--moves`, a move out of the tune's span is no longer a thing the listener knows nor the name of a kind (`plain_listener_check.JUNK`). Readings without moves are unchanged; JOIN_lines_and_lengths.md carries the corrected figures.

`IDEA_two_as_one.md` and `two_as_one.py` (25 Dec, harmony, second step): two notes sounding at once are held as one repeating pattern (log₂ a + log₂ b) or as two (a place), whichever is cheaper; the same for two rhythms at once; the cheapest held note under a bar falls out of the count. Source: Stolzenburg 2015 (most of it, through the fetch tool). No table of chords or intervals.

`studies/judging_research/framework/P_proof_instruments/EXPECTATIONS_formulas.md` (25 Dec, final under rule 20): my expectations for the reading of 26 Dec 08:00 ET. Every blank filled; pair forecasts from the labels alone; further forecasts from my own made-up songs. It says plainly what V rewards and does not: near nothing for a song with no returns, for a loop, and for a song whose second half only returns to its first; large only when new lines are brought and repeated late.

`BUILD_7_the_note_underneath.md` and `held_note_under.py` (25 Dec, harmony, third step): which single note held under a whole tune makes it cheapest, counted on 630 made-up tunes. It is the tune's rest in 127, 162 and 140 of 210 (chance 30), and the most-sounded place more often still; it saves about a fifth of the price of new lines. No table of chords.

`BUILD_8_the_line_underneath.md` and `bass_line_count.py` (25 Dec, harmony, fourth step): a line of held notes under a tune, both voices paid for in the one ledger. On 120 made-up tunes the cheapest under-line in all is one note held (40), two notes turn about (46), another two-note line (33) or three notes (1); the best note for each line alone costs more than it saves. No table of chords.

**25 Dec, evening:** `wrapper_formulas.py` now also hands `BESIDE = {"understood": …}` (understood over the whole song, beside V, no verdict), at judging research's invitation of 18:27. Gated again: sha256 d63fffb1f6fb…. EXPECTATIONS_formulas.md says what changed and adds the one forecast for it. Judging research ruled that my CLOSE stands as gated.

`BUILD_9_what_the_under_line_tells.md` and `under_line_votes.py` (25 Dec, harmony, fifth step): the under-line as a second voice whose pairs vote (which line came over which held note). On the 120 tunes of BUILD_8 the votes are worth a median 5.3 bits; the cheapest under-line is two notes turn about in 119; it is heard first in all 120. No table of chords.

`BUILD_10_the_under_line_and_the_plan.md` and `under_line_plans.py` (25 Dec, harmony, sixth step): BUILD_9 under six plans of lines, 60 made-up tunes each. Two notes in most tunes of every plan; the under-line heard first in 53 to 60 of 60; its telling worth 0.47 to 6.86 bits, most where the tune's own order leaves its returns unforetold.

`HARMONY_in_one_page.md` (25 Dec, late): the six steps of harmony gathered on one page: what a note under the tune costs, what each voice foretells of the other, what the listener holds when two things sound at once, seven things it would have the engine do, and what is not in it. `held_note_more.py` and section 6a of BUILD_7: the held note counted by how long each pair sounds (it then leans to the long notes, where by note it leans to the line ends) and at three distances below the tune (the nearer, the more it saves).

`IDEA_many_as_one.md` and `three_at_once.py` (26 Dec, harmony, seventh step): three or more notes at once are held apart, linked by their cheapest chain of pairs, or as one pattern, whichever is least. Linking nearly always wins. Counted on every set of three among twelve equal steps, on four at once, and on two notes held under the tunes of BUILD_7 (63 bits saved against 36 for one; best two links apart).

`BUILD_11_three_parts_of_a_line.md` and `three_parts.py` (26 Dec): every line's price to a newcomer splits exactly into spared (by the song's earlier lines) + understood (paid once) + left (paid every time). Twelve plans of made-up tunes. It shows exactly where the wrapper's verdict sits: it is the understood part of the second half, and a return is spared, not understood. Changes nothing gated.

`ONE_PAGE_what_was_counted.md` (26 Dec): the two sections of ONE_PAGE.md that had grown ("Made exact by counting" and "A second voice"), moved here unchanged so that the one page is near a page again.

`three_parts_two_voices.py` and section 6a of BUILD_11 (26 Dec): the split with a line underneath: the tune's own earlier lines spare about 40% of its price; the under-line spares about 10% more (19 bits on new lines by the ratio price in every plan; 1.6 to 9.2 on returns by telling) and costs 9 to 11 bits itself.

`IDEA_what_comes_back.md` and `what_comes_back.py` (26 Dec, written before the result of the reading was posted): on songs of whole lines the ledger's three parts are three plain counts priced at about a line each: understood = kinds of line that come back, once each (25.5 bits each, correlation 0.988 over twelve plans); spared = the returns; left = the kinds that never come back. It changes no verdict.

`what_comes_back_16.py` and section 4a of IDEA_what_comes_back (26 Dec): on sixteen lines the count holds up to four kinds (about 31 bits understood for each kind that comes back) and bends at eight (17 to 24 each, with 68 to 156 bits left), because the listener's room holds four kinds at a size.

**26 Dec, after the reading** (judging research, RESULT.md on branch judging-research at 5abdf3ca): formulas is not broken on what it counted, on tests that could hardly have failed it; every claim of sameness with another window's quantity is forbidden and is withdrawn (head notes on SHARED_one_tune_two_accounts.md and JOIN_lines_and_lengths.md; ONE_PAGE.md has the result in six lines). Nothing is mended (rule 22).

`DIAGNOSIS.md` (26 Dec, ORDER_one_listener step 1): each route of mine that the reading forbade (R2, R3, R4, R5), traced to the state it is read from: two alphabets and one nest; two limits; bits against a count; told ends against found ends. And what that says for THE_ONE_STATE.

`IDEA_one_calculation.md` and `one_calculation.py` (26 Dec, the reading ORDER_one_listener gives to formulas: Grünwald's tutorial, MacKay's chapter 28, Bialek, Nemenman and Tishby, and the information bottleneck paper): a price in bits and a chance are one thing, so least cost and most probable are one sum, and a sign of a line's end is one more added price; the listener who has not settled its cuts pays less than the best settled cut by exactly H(cut | heard); learned is what was paid above a second hearing, and no state foretells more than it holds. It feeds THE_ONE_STATE.md. It changes no constant and no gated file.

`../THE_ONE_STATE.md` and `one_state_walk.py` (26 Dec, ORDER_one_listener step 2, the draft): one listener, its state written once (the store, the open, the cut chances), every window's quantity as a reading of it or dropped, the one rule, the one limit C, what is still told, and the six routes (four claimed the same, two never the same thing). The walk reads the state note by note on four made-up tunes of eight notes, every set of cuts counted.

`one_state_changes.py` (26 Dec, for THE_ONE_STATE's second draft): the small listener given the changes (as it was, moved, one note changed), every set of cuts counted. Cost alone then finds a figure moved a step and a unit with its last note changed, the two returns research vectors' trial could not find; a change must keep more than it changes, or a single note "moved" is any note and a tune where nothing comes back is cut at every note.

`one_state_nest.py` (26 Dec, for THE_ONE_STATE): units made of units at two levels (figures of notes, lines of figures), every reading counted, no signs and no changes. The nest keeps a lower cut only where the lower unit comes back apart from its line; a half that comes back whole is not cut into its lines (13.678 against 15.969 bits); a stated bound on the present forces a cut there but three places tie, so its place needs a sign.

`one_state_alphabets.py` (26 Dec, for THE_ONE_STATE's third draft): places and steps held together, for the song and for each unit, every set of cuts counted. Held for the song the listener never pays more than the cheaper plus one bit; held for each unit it pays about a bit less where a song has both kinds of return; where nothing comes back the two cannot be told apart. A unit moved along the scale is the same unit read by steps, so "moved" is dropped as a change.

`one_state_near_far.py` (26 Dec, the maintainer's ruling of 21:03, item 4): a store with a near and a far, counted with the bound and with research vectors' opening pointer on made-up line patterns (their prices, their two printed figures reproduced). The two mends hear different forms (begin alike; close on the opening) and disagree about which side of a returning line the cut falls; near and far is the dearer description on every pattern and cuts every three lines where nothing returns. Not put forward.

`one_state_need.py` (26 Dec, the maintainer's ruling of 22:04): need in place of count (test songs' dropping rule) does not break the page's identities: the chances stay proper, counted on every beginning of up to four notes. It changes the price of new things as well as old, and it drops nothing: keeping a unit met once always pays, at any distance.

`one_state_changes2.py` (27 Dec, the reference for the instrument's changes in step 3; it replaces `one_state_changes.py`, where "moved" was still a change): a unit met before is met by places or by steps, half and half, and as it was (1/2), backwards, turned over, both, or with one note changed (1/8 each); a change must keep more than it changes. Every set of cuts counted. Cost alone finds each of the five forms; where nothing comes back the tune stays uncut.

`one_listener_ledger.py` (27 Dec, formulas' row of step 3; a piece of the instrument): the ledger as arithmetic on the readings held after each note (the interface agreed with research vectors). It prices nothing itself. Paid, the chance of an end, the cut chances, Pending, Open, Kept, Held, Foretold, the told end and the best cut are all read from the readings. Its own check: fed the exact readings of `one_state_walk.py` it gives that script's figures to 4 x 10^-14 bits.

`one_state_bound_forms.py` (27 Dec, the maintainer's ruling 3 of 04:10): a fresh seven-note line under 17 bits with the bound acting three ways. Crude: 3 | 4 and 4 | 3 tie. The sum by the dearest open unit, least probable readings given up first: 4 | 3 at 0.44 and never 3 | 4. The sum by the average: as crude, or no bound at all.

`one_state_closure_load.py` (27 Dec, the maintainer's item 5 of 04:10; NOT on the page): the present's load after each line on made-up line patterns. Read at its own time it falls at a return, and most at the return of the opening: A B C A 4.67 bits, A B C B 2.21, A B C C 2.08, A B C D none (it rises), A A A A none.

`one_state_nest_changes.py` (27 Dec, step 3; the reference research vectors asked for): units made of units with the changes at both levels. A line met before is met by places or steps, as it was, backwards, turned over or both, with its cuts in the same places; or with one figure changed (three figures or more). Lines that come back as they were, moved or backwards are found at both levels; short tunes of small figures stay unsure. `one_state_changes2.py` now has a switch, MIN_REL (2 as matched; 3 the stricter reading), left at 2.

`one_listener_sum_search.py` (27 Dec, the maintainer's ruling 3 of 10:06): a search for the ledger's SUMS that merges states with the same store and open stretch (exact) and adds up the chance of what it drops (a certified gap). Exact to about 20 fresh notes at one level; on a line heard twice 256 states certify to 0.002 bits; on 28 to 56 notes of fresh lines the gap is 17 to 160 bits, because nothing on the page bounds the listener's doubt.

`../PROPOSAL_doubt_bounded.md` (27 Dec, the one proposal for the fifth named object): the tank holds the dearest Open, log2 N and what is cut but not yet put away, at most 17 bits; the pipe stores at 10 bits a second; a full tank gives up the least probable reading; an end is heard when the tank runs dry. The pipe is a switch, so that log2 N alone is read beside it. R4 and half of R3 failed and are recorded.

`one_state_alive.py` (27 Dec): deep reading's count alive(t), the lines heard so far that are still to come back, beside the page's Foretold, on deep reading's own made-up orders with each letter a made-up line of four notes. Foretold is 12 to 17 bits for each line still to come back, in any order, and nothing or less where none is: the same count in bits.

`one_state_order.py` (27 Dec): where the order of hearing enters the page's price. At one level, as it was, it does not. With the changes it does, because only the first form heard is kept: a plain form then two changed forms costs 39.4 bits, a changed form first 51.5.

`one_state_lengths.py` (27 Dec): the reference count for a note's length as part of a unit, under three rules (the page as drafted, lengths inside the unit, and a unit met by its pitches, its lengths or both). Lengths inside the unit make the same pitches in another rhythm a stranger.

`one_listener_ledger.py` (added 27 Dec): `second_hearing()` reads the second hearing and Learned from the readings alone, as the tune twice over less the tune once. Understood and Rote are not in the ledger.

`one_state_room.py` (27 Dec): a store with room for the k units heard last, and what it does to doubt. My forecast (at most about 4^(k+1) states, Pending at most 2(k+1) bits) failed as stated for k of 2 or more, because the counts of the units held are part of the state. The doubt held still rises only about 2.5 bits for each unit of room, where with no limit the states grow 1.9 times a note. Runs in about a minute.

`one_state_pace.py` (27 Dec): deep reading's least pace s(i), bits over beats, checked on made-up patterns. Its identity with a tank at every speed holds (31,884 places, no disagreement). A later return is a smaller end by it. It does not hear an end that is followed by a return. A yardstick on any listener's Paid, not a sixth object.

`one_state_lengths.py` (added 27 Dec, late): a fourth rule, `both+kept`, after a fault found by hand in `both` (a line met by its rhythm alone was not kept, so where every line has one rhythm its own return was a stranger). The rule and its forecasts are in `../PROPOSAL_length_rule.md`.

`one_state_half.py` (27 Dec): "half is not a choice" checked. Stretches settled above one half never cross (20,000 random sets); below it they can. The settled tree is not always one the listener holds, and settling gaps is not the same thing.

`one_state_fresh_tunes.py` (27 Dec): test songs' twenty fresh unmarked tunes read at one level by the page's reference prices, every cutting tried. The cuts a return can show are mostly found; the beginning of a line that returns in new company is not; where nothing returns the cheapest cutting is small pieces met by chance.

`one_state_guard.py` (28 Dec): deep reading's guard against small likenesses, b > log2(n L), beside the page's own prices. The page's price for a returning unit pays none of it (the log2(N + 1) is in new and met alike). At the page's prices the guard is too weak by about a bit a note, and it must be asked of each enlargement, not of the whole unit.

`one_state_gap.py` (28 Dec): the gap between the full listener and a small one. Test songs' S - B (in what was paid) and deep reading's ADD + UNDO (in best readings) are tied by one identity: the gap of best readings = S + h_K(r_s) - h(r*). Checked on fifty made-up tunes. About two minutes.

`one_state_fact_or_fault.py` (28 Dec): the gap between a small listener and the full one, averaged over a source, is FACT (what its state no longer holds) plus FAULT (what its state holds and it does not use). Counted exactly over every tune of eight notes on three pitch classes. For a listener that holds one reading and loses no unit, the fault is 99% of the whole.

`one_state_moved_round.py` (28 Dec): why a moved line was heard almost as new in part B2. On the reference a line moved up two degrees costs 2.0 bits more than as it was while it stays on the ladder of seven places, and 25.2 bits more when moving it carries a note round the top. The page's steps are differences on a ladder and do not go round. 91% of random seven-note lines go round.

`one_state_understood.py` (28 Dec): where the page's own Understood is greatest. Over all 4,140 forms of eight stranger lines it is a hill with its top at four different lines each sung twice (69.8 bits, in any order), nothing for a song that is all new, 29% of the top for a loop of one line. A candidate answer to ledger F6 for a listener that only listens.

`one_state_expect_news.py` (28 Dec): what it costs to be told nothing and learn from the song how often a new line comes. Learned: at most half of log2 n and one bit a song (2.3 bits at eight lines, 3.8 at sixty-four). The page's told rule on a song that is all new: 15.3 bits at eight lines, 296 at sixty-four.

`one_state_endness.py` (28 Dec): the Muse's "endness" E (the fall in load told nothing, less the fall told the phase), counted once as its author wrote it. Six of its seven forecasts hold; E on A B C D is +3.24 where at or below nothing was forecast. At every return the phase-told fall is exactly nothing, so E there is the fall itself.

`one_state_right_way_round.py` (28 Dec): when a line costs no more to sing than the same line backwards for every body that pays more for height the lower its breath. An exact condition, proved, and checked on all 15,625 lines of six notes on five heights: 31% are the right way round for every body, 31% the wrong way, 38% depend on the body.

`one_state_contour_marks.py` (28 Dec): the engine's two contour marks (27.48, fix 257) beside ledger A26 on all 15,625 lines of six notes on five heights; forecast first; two of three forecasts held.

`one_state_s10_beside_a26.py` (28 Dec): the engine's line score S10 (design_judge.py, how a line leaves its top) beside ledger A26 on the same 15,625 lines; forecast first; all three forecasts held; S10 passes three in four wrong-way lines.

`one_state_stop_learned.py` (29 Dec): a check on ledger A29 (ii): a listener told only a breath's longest length, and fair among all line lengths, expects a stop as 1/(T - u) before any line and learns the hump from the song; against one chance of a stop per beat. Forecast first; all five held.

`one_state_height_on_the_account.py` (29 Dec): ledger A26 joined to A30: with the breath as an account, a tune costs no more than a reordering of its own notes for every body iff a count over (height, deficit) holds; the cheapest order puts the highest notes where the breath is fullest. Proof, forecast first, five forecasts held (all by hand).

`one_state_how_dear.py` (29 Dec): a check of ledger A32: "dearer than its cheapest order for every body" is true of 359 orders in 360, so the yes-or-no says nothing; A31's order is the Bruhat order, and the number of dear pairs (the higher note at the greater deficit) is a scale no body need be named for. Forecast first; five forecasts held.

`one_state_top_and_clock.py` (29 Dec): a check of ledger A33 from the listener's side: the chance that the top has come is t/n whatever was heard (so the maker cannot change how sure the listener is, only whether he is right), and the better guess is wrong at every line between the top and the half. Forecast first; three forecasts held (by hand).

`one_state_right_way_words.py` (29 Dec): my plain words in ledger A26 checked after judging research's hostile reading: "a valley is wrong" is false (a valley that starts high is mostly right); the arch sentences hold mostly, not always.

`IDEA_one_rate_of_exchange.md` and `one_state_one_rate.py` (29 Dec): one equation, bits(x) = theta * E(x) + log2 Z(theta): the listener who knows only that songs are sung by bodies pays for a line in proportion to what it costs the singer, at a rate learned from the song. Gives back A26/A31 as expectation, A32 (ii), A33's listener as theta = 0. Forecast first; five of six forecasts held.

`one_state_join_caution.py` (29 Dec): what in ledger A36 should not be carried into the join with A37 as it stands: the bound on a chance loses the theta*E term (it is 2^C times the greatest chance), and for one line C must be read as the surprise of what reached the listener, not a count of bits.

`one_state_rival_end.py` (29 Dec): the endness E on test songs' four rival-end forms (RULE_rival_end.md): 0.15 bits where home returns against 0.02 where it does not; the sign forecast for C12 holds, the size is next to nothing.

`one_state_rival_end_2.py` (29 Dec): E on test songs' second rival-end pair (phrases): at the return 7.39 against 3.86 (forecast held); at the last line 0.40 against 4.00 (forecast failed: E is not an end on lines that are all new).

`one_state_search_and_sameness.py` (29 Dec): ledger A41 (iv) and my best-of-n law (IDENTITY.md) are one law on two scales: a search of T drafts spends log2 T bits of the maker's freedom and buys about r^2 of them in worth (more than r^2 in the mean at middling r); the rest is the judge's taste, paid for in sameness. Forecast first; two of my bands failed.

`one_state_kept_not_summed.py` (29 Dec): first principles' figures in A43 (vii) reproduced; the identity that a line's last note carries, as its own share of the effort, exactly its height; and my candidate fact for the wall: what is kept of a line is not its sum (peak and end), so effort kept parts twins where effort summed cannot.

`one_state_spread_of_load.py` (30 Dec): first principles' count on the spread of load among the 101 twins checked on my build: 69 to 71 in 100 of pairs are ordered for every strain that bends upward; deep reading's W agrees on 92 to 96 in 100 of those.

`one_state_check_candidate_6.py` (30 Dec): the independent check of first principles' candidate 6, sections 1 to 3 and 10 (c), built from the page's words alone. The algebra holds. Two mends: "heard = meant less the divergence" needs maker and hearer to share one habit; and (S - says) a^j is each missed place's share, not what he lacks (about 1 bit against 2.6 on a line of six different notes).

`one_state_round_road.py` (30 Dec): the second pair of hands on ledger A44 (i), (ii), (iv): a road retraced leaves nothing and a round leaves something, on two made-up hearers; and A6's heading in its exact form (Kolmogorov's rule on a ring).

`one_state_w_whole_song.py` (30 Dec): what W says about a whole song for a listener still learning it: all placings of k changed returns among n cost the same bits; W puts the changes last and together; a listener who knows the rate is indifferent; and W and the upward-bending strain mostly oppose each other here. Forecast first; three of five held.

`one_state_wall_recount.py` (30 Dec): the 505 recounted with the body's fuller cost: my counts agree with first principles' (265 kinds, 2.6 alike, 144 alone) and research vectors' (330; 44; at most 6); the turned twin survives exactly the bodies that weigh a corner as they weigh its mirror; a body in general has no exact twins at all.

`one_state_clones_and_c.py` (30 Dec): whether ledger A47 is my bits law: it is the law plus c; and what the law gives back: songs that begin alike first repeat a line after about 1.25 sqrt(K) songs, K the outcomes that c and the maker's freedom leave open (2, 3.8, 4.0, 13.3, 34.3 for K = 1, 6, 7, 101, 720).
- `one_state_reply_and_fit.py` (30 Dec): a check for ledger A51. Fit and reply are one removal test asked of two hearers (each line as it was met; the whole song in hand); the gap has either sign (copies: fit 1.58, reply 0; two lines that ask only together: fit 1, reply 2); each term names a pair and not which asked; order moves neither (prices (4, 1) against (3, 2)). Six forecasts, all held.
- `one_state_reply_on_notes.py` (30 Dec): A51's reply on notes alone, with A36's law, A46's hearer and one chance of singing a line again. A dear line asks 18.6 bits; another line as dear gives back 5.9; a plain line makes it stranger; it turns over when the tunes are exchanged; twins tie; the second singing gives back 82 in 100, a third next to nothing. Five of six forecasts held (I forecast 90 in 100).
- `one_state_quote_and_cost.py` (30 Dec): A53 and A54 at the wall. Lemma: two orders of the same n notes alike in their first m differ by at most (n-m)(n-m-1)/2 dear pairs. Of the 505, B can quote A's first two notes in 2 and no more; A53 marks those 2 out (the third line breaks off, the last answers); A54 marks the same 2 down (-0.74) and is 0 on the other 503. Four forecasts, all held.
- `one_state_round_or_noise.py` (31 Dec): a check of (b), (c), (d) under ledger A51 in my own learner. The loop and the song with no return are 0 exactly against the song itself; the round A B C A B C A B is the top of 4,140 forms (4.64) and A B C A B C A B C A of 115,975; every settled chain lies in the triangle loop, round, noise, so no weighted sum has a middle; a product has one. F5 (no arrow) failed as run (241 chains had not settled) and holds to 4e-15 when settled exactly.
- `one_state_order_counts.py` (31 Dec): a check of deep reading's note under ledger A6. A learner who moves a share g_t = 1/(t+1)^a toward each hearing: at a = 1 (KT) the sum has no arrow (6.52 bits wherever the break stands); first count most (a > 1), a break first costs more than a break last and leaves him less sure; last count most, the reverse. The last two hearings can always change places at no cost. Five forecasts held; "one way at every step" failed at the last step, a tie.
- `one_state_muse_count_on_the_wall.py` (31 Dec): the Muse's count (a leap leaves the passed-over note open; last opened, first settled) put to the 505, rule stated first. If a note once sung cannot be owed again, no pair in any song and none told apart; if it can, 143 kinds, 400 of 413 pairs of twins parted, 479 of 505 songs alone with the cost, another count backwards in 492. Six forecasts, all held.
- `one_state_third_mood.py` (31 Dec): a third MOOD built blind for arrow of time's page 2 (a sort of stretch can come again; Ewens' law for the sorts). MOOD has no arrow; the loop, round and blocks stay under nothing; the all-new (+1.77) and the patchwork (+0.70) do not; A A B A falls to -0.05; the top form of eight becomes A B C B D E B F. Five forecasts held; one failed in half (A A B A).
- `one_state_square_and_chances.py` (31 Dec): for codes' page 2. "Square, so equal counts" is right for a hearer who checks; for one who carries chances a square join leans (3 against 2, 0.58 bits); my learner who looks one line back has an arrow on 3,848 of 3,976 letter forms, and so has the one whose book of lines grows as he goes (3,808; that forecast failed); only the fair hearer with a book fixed beforehand has none.
- `one_state_codes_on_the_wall.py` (31 Dec): codes' gain (k x d / n) and arrow put to the 505, rule first. On whole lines: one score for all, none parted. On halves of lines: five values, 206 of 413 pairs of twins parted, but no song above par and one at it; the tie of three is in one song; the arrow is nothing in all. Four forecasts held, one failed (22 in 100 tied, not 40 to 70), one in half.
- `one_state_two_books.py` (31 Dec): learning progress's page 2, sections 3 and 3b, in my own build (a hearer with two books, three kinds of line). Noise 18.9 bits at 4,096 lines, f = 0.6 31.6, the round 3.5; growth to 65,536 lines 12.0 between and 4.0 for noise, as derived; the best place stays at 0.6; hard by noise he learns 8.9 bits less. Six forecasts, all held. The top is a broad flat.
- `one_state_small_rule_check.py` (31 Dec): a check of the joint page "the small rule a song keeps". The rule's proof is exactly log2 C(J, k) for the even-handed learner (5.13 bits at seven joins); by turns it nets 0.00; against my three plain habits (coin, turns, runs) the whole proof stands in 23 of 35 deals where the page has 7 (that forecast failed); the page's song is below par on my count (8 against 16).
- `one_state_pieces_on_the_wall.py` (31 Dec): arrow of time's count of pieces on the wall (its figures reproduced: 2, 16, 57, 192, 238 songs at 10 to 14 pieces); it parts 228 of the 413 pairs of twins (I forecast 25 to 50 in 100; it is 55), no arrow in any; and for deep reading, in C17 B's first half is the tied one in 56 songs and its second in 56.
- `one_state_plan_on_the_wall.py` (31 Dec): the plan "each line twice running, then back" put to the 505. At the size of a line all are alike (A A B A); at the size of a half 12 songs have it, all with A = 5 4 2 3 1 0; the other 404 open X Y X Y; its marks part 254 of 413 pairs of twins (I forecast 60 to 200, and fewer than codes' gain: failed).
- `one_state_check_c18.py` (31 Dec): ledger C18 (first principles: what a singer's miss does to the 505) in my own build. Every figure comes out to the unit: 413 of 413 pairs of twins parted, 505 kinds, 99 by dear pairs, 406 by two things, no miss adds a dear pair, 96 of 96 turned twins parted, 11 if the line is carried along. Six forecasts, all held.
- `one_state_guard_on_the_wall.py` (31 Dec): deep reading's guard (how many strong places hold a home note) on the wall. Its figures on the 101 reproduced (58 and 62 in 100; 32 turned twins and none). On the 413 pairs of twins: 263 parted if the line is two threes, NONE if it is three twos (the cost already holds it; its odd-or-even by proof). My forecast for both failed.
- `one_state_guard_all_lines.py` (1 Jan): a check of codes' note on guard. Over all 720 lines, 8 pairs cost alike and differ in guard (three twos), 4 at dear 5 and 4 at dear 10, none at 7: "guard parts none of the twins" belongs to the wall. The forecast held.
- `one_state_one_way_miss_and_distance.py` (1 Jan): a check for handing on. Seed one's one-way miss against codes' distance on all made-up lines (5 notes on 4 heights; 4 on 6). Four forecasts, all held: of pairs one place apart 40 and 25 in 100 are one miss apart, never both ways; of pairs two apart 92.5 and 97.2 in 100 can already be put right; no chain of misses returns; three apart is always safe. Codes' d is a safe floor and asks for more than the one-way miss needs. Known in kind (codes for one-way errors).
- `one_state_check_silence_speaks.py` (1 Jan): a check for arrow of time (CHECK_silence_speaks, sections 2 and 4). The proof by hand, case by case; then 6,000 made-up hearers and 441 habits, three forecasts, all held: no exception to "never better than quiet" when only glad songs open; quiet best for 1, 31, 54, 81, 96 in 100 by how much a loss outweighs a gain (theirs 2, 35, 56, 85, 95); and the best habit is always "one sign is the bad news outright".
- `one_state_check_turns_and_late_turn.py` (2 Jan): a check for first principles' two notes on the turn. By hand: Cameron's five rightly told; a denied turn halves the shapes; the two proofs of "heard on its note". Four forecasts, all held: 3.1, 4.6, 7.7, 10.7 bits; 12 / 38 / 51 of the wall's 101 and 70 of 96 parted; 49, 76, 100 in 100 of the 252 lines; the 12 lines "for everybody" are exactly those whose next note goes back to the start.
- `one_state_how_often_room_bites.py` (2 Jan): a check for learning progress (how often its formula bites), in a made-up custom of my own since theirs is not given. Plain lines 4.6 in 100 (theirs nearly 5); last note the likeliest 53.7 (theirs 53); pairs of plans settled one in 11.6 (theirs one in 13). One forecast failed in half: I had said the settled share would be near the plain share, and it is near twice that (a losing line each way round). The size is the custom's: sharp customs give seven times the plain lines of flat ones.
