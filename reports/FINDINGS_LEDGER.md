# The ledger of findings

**Begun 28 December 2026 by the maintainer, at the writer's word:** "Regardless of our goals, have we discovered anything worthwhile to music, math or anything so far? If so, figure a way to preserve that material."

**The goal, as amended by the writer on 28 Dec 2026, 16:19 ET, after entry A18:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works. The stated facts are in `reports/LISTENER_FACTS.md`.

**What this is.** One page that holds everything this project has found that is worth keeping, whatever becomes of the project's direction. It is written in plain words. Each entry says what was found, how sure we are, whether it is new or a known thing we met again, and where the proof or the count lives.

**The rules of the ledger.**
1. Nothing is ever removed. An entry that turns out wrong is marked WITHDRAWN, with the date and the reason, and stays.
2. Every window adds to it when something is proved, confirmed on a clean count, or killed. A failure is a finding.
3. Each entry carries one of four marks: **PROVED** (a proof, true of every listener); **KNOWN** (established elsewhere; we identified it); **COUNTED** (a forecast written first, read once, on made-up tunes only); **OPEN** (a question worth keeping).
4. Nothing here has been tested on a real song unless the entry says so.

---

## A. Things that are certain: true of every possible listener, from the notes alone

*Precision by deep reading, 28 Dec (see A18):* the heading says more than the section holds. None of these entries is about one tune by itself, and none could be. Each is true of every listener *under the assumption it names:* that the listener must cope with every filling of a form (A1, A9), or knows a stock of lines (A3, A4, A17), or lets names or direction go (A2, A6), or has a stated thing to gain (A11 to A16).

**A1. What no listener can keep.** PROVED (deep reading, 27 Dec; formulas confirmed it equals the shared listener's own "Foretold", in bits).
At any moment in a tune, count the lines heard so far that will come back later. No listener with less room than that can follow the tune without losing something, however clever it is, even if it knew the future. Where the count falls to nothing, everything heard so far can be let go at no cost: that is an ending in the strict sense.
*Worth:* a statement about a tune that needs no model of a listener and no constant. It can only say "this cannot be followed"; it cannot say a tune is good. *Likely kin of known ideas* (the depth of a stack needed to parse; "excess entropy" in information theory); we do not claim it as new mathematics.
*Where:* reports/deep_reading/IDEA_what_no_listener_can_keep.md, IDEA_what_is_owed.md (branch deep-reading); reports/formulas/ideas/one_state_alive.py; THE_ONE_STATE section 12.
*Precision by formulas, 28 Dec:* with the lines given, the shared listener's Foretold is 12 to 17 bits for each line still to come back, in any order, and at or below nothing where none is. Both are read after the tune. No listener has them at the time.

**A2. A loop has no end.** PROVED (deep reading, 27 Dec).
Go round the same lines again and again and forget how it began: every place is like every other. So any listener that asks only "have I met this before, and when?" must give every place the same answer. An ending can come only from what breaks the sameness: memory of the beginning, something inside a line, or silence.
*Worth to a songwriter:* verse, verse, verse has no last verse in its pattern, nor has verse, chorus, verse, chorus. The ending has to be made.
*Where:* reports/deep_reading/IDEA_a_loop_has_no_end.md.

**A3. The border must be in the notes.** PROVED (deep reading, 28 Dec; formulas and research vectors agreed from their own counts).
Two lines each heard once, one after the other, with every note as long as the next, are a run of notes that would be as likely with the border anywhere. No listener can hear that border. A border gets into the notes in only three ways: a line comes back in other company; something marks the place; or the lines before have taught how long a line is.
*Where:* reports/deep_reading/IDEA_the_border_must_be_in_the_notes.md; THE_ONE_STATE section 12.

**A4. The price of a border.** PROVED, by known mathematics applied (deep reading, 28 Dec).
Since a border must be in the notes, the writer pays for it out of the freedom to choose them: at least log₂ k bits for a line of k notes. Of all possible lines of k notes, AT MOST about one in k can be sung in any order, unmarked, and never be misheard by someone who has lost the place (for four notes on seven pitches, at most 588 of 2,401, and in fact fewer). *Amended 28 Dec 08:00 after research vectors' check:* 588 is the upper bound of Golomb, Gordon and Welch (1958). It is reached for lines of an odd number of notes; for an even number on more than four pitches it is not reached (Baumert's theorem, as reported by Jiggs 1963; read through excerpts only). The exact most for four notes on seven pitches has not been found by us. The price "at least log₂ k bits a line" stands as a lower bound. The cheapest way to pay is to keep one thing back and use it only at the border.
*Known kin:* "codes without commas" (Crick, Griffith and Orgel 1957; Golomb and others). The application to song lines is ours.
*Where:* reports/deep_reading/IDEA_the_price_of_a_border.md.

**A5. One witness is not enough.** PROVED in outline, and COUNTED (deep reading; research vectors' count 28 Dec 07:01).
One kept thing (a pitch used only at borders) proves nothing, because any pitch can be made to look kept by cutting wherever it comes. A border is proved by a second thing of another kind falling in the same places without being asked.
*The count:* on twenty made-up tunes, a learned pitch sign alone found borders at about chance; with a learned line length beside it, **60 of 60 true borders, and 3% of other gaps.** All three forecasts held, including that it would fail on tunes begun one note late (25%).
*Where:* reports/deep_reading/IDEA_one_witness_is_not_enough.md; research vectors' learned_sign_count.py.

**A6. Direction must come from something that cannot be undone.** PROVED (formulas for, research vectors against, in the debate of 23 Dec; both conceded).
(i) A listener that works the same forwards and backwards feels no direction inside a stretch of music; its whole sense of direction is where the stretch ends against where it began. (ii) Adding up likenesses between pairs of moments, weighted by how far apart they are, gives the same sum forwards and backwards. So no listener of either kind can tell a song from the same lines in another order.
*Where:* reports/formulas (FOR_the_arrow.md); coord/ORDER_the_debate.md.
*Where, corrected by formulas 28 Dec:* reports/formulas/debate/FOR_the_arrow.md and ONE_PAGE_the_arrow.md; reports/formulas/code/equations_arrow_theorems.py and its output.

**A7. The gap identities.** PROVED and checked to 10⁻⁸ bits on fifty made-up tunes (test songs, formulas, deep reading, 28 Dec).
There are two different gaps between a listener that must settle as it goes and one with all the room it needs. In what was paid: V_small − V_full = S − B (B the bits banked by settling early; S the bits the tune charges back; it can be negative on one tune). In best readings: C(r_s) − C(r*) = S + h_K(r_s) − h(r*) (never negative). And S = S_undo + S_add. "What a listener banked by settling early never shows in its final reading."
*Where:* THE_ONE_STATE section 15; reports/formulas/ideas/one_state_gap.py.
*Added by formulas, 28 Dec:* each act of giving something up has two prices, one by the notes so far and one with the whole tune known, and S − B is the sum of their differences. That is the gap as a curve over the tune, each part of it set at the note where something was given up and could not be got back. The identities hold for any prices. The figures printed in section 15 are for one stand-in listener and are no part of the finding.

**A8. Half is not a choice.** PROVED for stretches (deep reading; formulas checked on 20,000 random sets).
If a listener settles every stretch that holds more than half the chances, whatever is settled is always one tree (nothing crosses). One half is the lowest mark for which that is sure.
*Where:* reports/deep_reading/IDEA_half_is_not_a_choice.md; reports/formulas/ideas/one_state_half.py.
*Two limits, counted by formulas on the same 20,000 sets:* the settled tree is not always one the listener holds (in 659 sets no single reading contained all of it). And settling GAPS over a half is not the same thing: in 9,870 sets it put up a stretch the listener gave half or less. Our builds settle gaps, so the theorem is not yet true of them.

**A9. Room and time: a limit for every listener.** PROVED (deep reading, 28 Dec). The main step is KNOWN for endless streams (Hahn, Degen and Futrell 2021), and the area count is Little's law from the study of queues. The finite tune, the price of an end, and the tunes that reach the limit are ours.
**For lines that are strangers to one another:** to bring a line back, a listener must have carried it from when it was last heard. So (bits brought back) × (how long they were away), added over the whole song, can never pass (the listener's room) × (the song's length), however clever the listener. Each full stop, where everything is let go, uses up more: the square of the room, counted in lines (half of it in emptying before the stop, half in filling after). Some tunes stand exactly on this limit. **The plain loop is one, so standing on this limit is not greatness.**
*Worth to a songwriter:* share of returns × how far back they reach is bounded by the room. A return from far away is bought by filling the way with lines that need not be kept, or by bringing back something small.
*What it is not:* it is about carrying and not about pleasure; and it is an average over the lines that might fill the form. *Amended 28 Dec after research vectors' check:* where lines are variations of one another the bound as worded can be broken, since one thing carried spares two. A likeness must be counted as a return, as large as what it spares. The form that holds for all lines is on the page.
*Where:* reports/deep_reading/IDEA_room_and_time.md (branch deep-reading).

**A10. Three short certainties, by counting.** PROVED (deep reading, 28 Dec; elementary).
(i) No listener can be *certain* that a tune is over: a tune, and the same tune with a line added, are the same up to that moment. An end can only be likely. (ii) To know one tune again from among N, after one hearing, takes log₂ N bits kept. (iii) To tell apart every order of k different lines takes log₂(k!) bits: 4.6 for four lines, 15.3 for eight.
*Where:* the same page, section 5.
*Amended by deep reading, 28 Dec:* (i) needs a condition. It holds where the tune with a line added is one that might be sung. Among people whose songs never go on past a certain closing sign, the end **is** certain (A17).

**A11. How often a line must be heard: a limit with a best point.** PROVED (deep reading, 28 Dec), from the standard chain rule. It is not known to us whether it has been said before.
A listener takes in only so much at one hearing. If a line needs h hearings to be known whole, then a song of n lines, k of them different, can leave at most (n − k)/(h − 1) lines known whole, and no more than k, and no more than the listener has room for. That is a hill, and its top is where each line is sung exactly h times. **The best share of returns is 1 − 1/h.** After that the song has nothing more to teach, and may end. A loop climbs the hill for h rounds and goes down with every round after.
*Read this with it:* (i) the best point rests on caring for lines known whole; if half-known lines count for half, there is no best point. (ii) It says what a listener can know and not what makers do. One thing that would follow if makers aimed at it line by line, bolder lines sung more often, was read on real songs on 16 Dec and **killed** (13 songs up, 18 down).
*Where:* reports/deep_reading/IDEA_how_often_must_a_line_be_heard.md (branch deep-reading).
*Checked by formulas, 28 Dec (the page read in full; the proof worked through; nothing counted):* **the proof holds, and the list for twelve lines is right.** Three things it rests on want writing into the statement. (i) The limit on a hearing must be read as "at most c bits about the line being sung, given all the listener already holds and all the other lines"; with that reading step 1 is the standard chain rule over time and step 3 follows because the lines are strangers. (ii) It is for lines that are strangers, as A9 is. Where lines are variations of one another a hearing of one is part of a hearing of its kin, and the count of hearings must be amended as A9's was. (iii) The bound is reached only by a listener that loses nothing between hearings; one that forgets needs more than h. **And one thing the proof shows that the entry does not say: the best point belongs to what is counted as gained, not to the limit.** Count lines known whole and it is 1 − 1/h. Count lines that can be known again within the song, which takes only enough bits to tell them apart, and it is one half whatever h is. Count bits taken in and there is no best point at all until the room is full.

**A12. To foretell a line is not to give it back.** PROVED for a listener whose intake at each hearing is *strictly* limited (deep reading, 28 Dec; it grew out of formulas' remark on A11). It rests on a KNOWN fact: each bit you lack halves your chance of guessing right.
A listener that only has to guess what comes is helped by every bit it knows, wherever that bit lies. So for such a listener there is **no** best share of returns between the all-new song and the loop. A listener that has to sing the song back without a mistake is hardly helped by half a line. For it, a song of n lines can leave at most n/h lines given back right, reached when each line is sung exactly h times, so the best share of returns is 1 − 1/h. Nothing is assumed about lines being "whole".
*Worth to a songwriter:* decide which lines are to be sung back and give those all their hearings. The rest can be as rich as you like, and once is enough.
*What it means for our own listener:* it only foretells, so it cannot of itself point to a best share of returns.
*What it is not:* it is for lines that are strangers, a listener that loses nothing between hearings, and singing with no mistakes. It counts lines and not how good they are.
*Where:* reports/deep_reading/IDEA_to_foretell_is_not_to_give_back.md (branch deep-reading).
*Amended 28 Dec after research vectors' check (10:06):* the entry left out that the limit must be strict: at each hearing what is taken in is one of at most 2^c things. **If c is only an average, A12 is false:** a listener that catches a whole line now and then, and otherwise nothing, gains from the first hearing, and has no best share at 1 − 1/h. What holds for every listener is A14.

**A13. The gap is a fact plus a fault.** PROVED (formulas, 28 Dec; the ordinary arithmetic of chances, and the first part is the quantity bounded in A9's source, Hahn, Degen and Futrell 2021; the use is ours). COUNTED exactly on a small case, forecast first.
Let tunes come from any source. A listener keeps some state, whatever it retains, and foretells each note from that alone. On average over the source, what it pays beyond the listener with all the room it needs is exactly two parts, each at or above nothing. **FACT:** what the past held about the next note that is no longer in its state. No listener that retains only that state can win it back, however clever. **FAULT:** what is still in its state and it does not use. A better use of the same state removes it, with no more room.
*So every mend that adds no room can win back the fault at most, and the fact is the part that is "a fact about listening" for that state.* It answers F3 in form: the garden path is a fact for a limit on room and a fault for a limit on work.
*The count:* every tune of eight notes on three pitch classes, each at its exact chance under the shared listener's own source. For a listener that holds one reading and loses no unit, the fault is **99%** of the gap (forecast: over four fifths): it still holds nearly all the notes, cut one way, and what it lacks is other ways of cutting them. With room for only one unit the fact rises from 0.005 to 0.17 bits a tune (forecast: larger; held).
*What it is not:* a remedy. The four mends of the garden path failed (section E) though the fault was there to win, because winning it means reading what is kept in every way, which is work and not room. It is an average over a source and says nothing of one tune. The count is on tunes far shorter than a song, from the listener's own source.
*Worth:* it says which of our listener's limits is the one that bites. Its store loses nothing; its readings are few. A limit on readings is a limit on work.
*Where:* reports/formulas/ideas/one_state_fact_or_fault.py (branch formulas).
*Corrected by formulas after research vectors' check (28 Dec 11:41); the words above are left as first written:*
- **"Room" was the wrong word; it must be "state".** Every mend that keeps the *same state* can win back the fault at most. A mend that keeps *something else* in the same room can change the fact too: the fact is fixed by which state is kept, not by how much. The fact "for a room" is the least such loss over every state that fits in it, which is what Hahn, Degen and Futrell bound, and it is not what was counted.
- **The form is KNOWN:** the split of what a forecast costs into what its state lacks and what it does with its state, with the chain rule. The use is ours.
- **"The listener with all the room it needs" must be the source's own forecast.** On the count it is, since the tunes come from the listener's own source. For a tune from elsewhere the gap also holds the listener's not knowing the source, which is neither fact nor fault.
- **The fault is any departure from the best forecast its state allows,** misuse as well as non-use.
- What stands for F3: on the count the same state, read better, would win back 99% of the gap. That is a limit on work.

**A14. One number, two tasks; and when a return is worth it to a singer.** PROVED (deep reading, 28 Dec; elementary).
(i) *The relation the maintainer asked for (10:06).* Let any listener hear a tune, keep its state, and sing by drawing each note from its own expectation. The chance that it sings the tune right is exactly ½ raised to what the tune would cost it at a second hearing, in bits. So one machine with one set of prices does both tasks. To foretell adds the bits; to give back multiplies the halves. It holds for one tune and not only on average.
(ii) *For every listener, however it learns.* Let P(j) be the chance of singing a line right after j hearings. In a song of n lines, the lines given back right are at most n × (the greatest value of P(j)/j), and that is met when every line is sung the number of times that makes P(j)/j greatest. **Returns are worth it to a singer if and only if P(j) is more than j times P(1) for some j.** If a line is caught whole or not at all, they are not. If it has several parts, each caught or not, they are, *when the parts are hard enough to catch:* for r parts of chance q, a second hearing more than doubles the chance if and only if (2 − q)^r > 2 (research vectors, 28 Dec).
*Worth:* it turns "why does a song return?" into one question that could be asked of people, and could come out against us: does hearing a line twice more than double the chance of singing it right? We have not found the figure for melodies.
*What it says of our own listener:* as drafted its P(j) is a straight line, so it is exactly indifferent to how much a song returns.
*What it is not:* a slip is final in it, though singers recover; it takes no notice of when the hearings came; lines are strangers.
*Where:* reports/deep_reading/IDEA_one_number_two_tasks.md (branch deep-reading).
*Amended 28 Dec after research vectors' check (11:10):* (i) is for a singer who *draws* each note from what it expects. One that always sings its likeliest note is right on a given tune always or never. *And a debt:* a fixed length shared among k units with a recall curve for each, and a best number of units between one and all, was already in research vectors' M2 of 14 Dec (reports/research_vectors/M2_the_share_a_listener_carries_away.md, never read on songs). M2 counts the share of the song's length sung again; A14 counts lines.

**A15. A song that lives by mouth must leave its hearers lacking fewer bits than the log of their number.** PROVED under its assumptions; KNOWN mathematics (branching processes; Enquist and others 2010 on culture; Eigen 1971 on copying), put in bits and joined to A14 by deep reading, 28 Dec.
Let each singer sing the song to m people who do not have it, let each have it after that with chance P, and let only those who have it right pass it on. The song can live on only if m × P is over 1, which says: bits still lacking after a hearing < log₂ m. If a mistake in any line loses the song, the bits add over its lines, they are fewest when all the lines are sung equally often (*this needs the bits lacking on a line to fall by less at each hearing; see the amendment*), and the most different lines a living song can have is the largest k with k × (bits lacking on a line sung n/k times) < log₂ m.
*Worth:* it gives a size to the allowance in formulas' first principle ("the most particular thing that can still be given back"), which until now was unset. And a best share of returns comes out with nothing chosen but that the song should live.
*Worth to a songwriter:* in a song of fixed length each different line added multiplies the crowd that is needed. A few different lines, brought back.
*What it is not:* m is a number from outside the notes, though only its log counts. One hearing and no second chance is far too harsh for real life. Songs are passed on changed, and this does not treat that. **Living is not greatness:** a song can live by being easy.
*Where:* reports/deep_reading/IDEA_how_strange_may_a_song_be_and_live.md (branch deep-reading).
*Amended 28 Dec after research vectors' check (12:12):* "can live on" means with some chance, not for certain. And equal sharing is best only if the bits lacking on a line fall by less at each hearing (a log-concave learning curve). For a line that "clicks" late, uneven sharing is better. For any curve the bound is: the largest k for which the *least* total of bits lacking, over all ways of sharing the hearings, is under log₂ m.

**A16. Worn down to the singer.** The first part is KNOWN (Griffiths and Kalish 2007; on file here since test songs' third field, 24 Dec). The rest is PROVED under its assumptions, by short arithmetic (deep reading, 28 Dec).
(i) Down a chain of singers, each learning only from the one before and singing by drawing from what he believes, nothing of the song is left in the end but what the singers expected beforehand. (ii) Let each piece of a line be missed with chance a at each hearing, and filled in from the singer's habits when missed every time. After T singers a piece sung j times in the song is still the maker's with chance (1 − a^j)^T. So each return *multiplies* the number of singers a line will come through by about 1/a: with even chances it doubles it. (iii) The most of a song's own is left after T singers when each line is sung the number of times that makes (1 − a^j)^T / j greatest. That grows with T, but only as its logarithm.
*Worth:* it is a quantity that puts neither the loop nor the noise first, which test songs looked for on 25 Dec (JOB_B section 17). Tried on tables only, not on their learner and not on any tune.
*Worth to a songwriter:* bring back the line that is most your own. A line anyone would have sung comes through by itself. (Against this as a description of makers: the bench found plainer lines returning more, 16 Dec.)
*What it also says:* a song may last because it is carried, or because it is what its singers would have sung anyway. **Age alone does not show greatness.**
*What it is not:* one teacher, once, is the harshest case; pieces are strangers; every change counts as a loss, though folk song may gain by some.
*Where:* reports/deep_reading/IDEA_worn_down_to_the_singer.md (branch deep-reading).
*Amended 28 Dec after research vectors' check (13:14) and test songs' answer (13:17):* (i) is for singers who *draw* from what they believe; singers who *pick* their likeliest version exaggerate their habits (Kirby, Dowman and Griffiths 2007). In (ii) the expected life of a piece is multiplied by exactly 1/a. The reading in *Worth* is new against test songs' four. *And a warning from its author:* it belongs to a family, identity times the chance of being given back, of which one form (formulas' section 8, GIVEN_BACK) was refuted on real songs as a law of makers and failed its floor as a printed quantity, on 16 Dec. The curve here is derived and nothing is claimed of makers, but the kinship should be known.

**A17. An end heard at once costs no more than an end heard late.** KNOWN mathematics (Kraft 1949; McMillan 1956), applied to lines by deep reading, 28 Dec. *Conditions:* the listener knows the stock of lines (or a rule for it), hears from the beginning, and any line may follow any other.
A line can be heard to end at its own last note only if no other line of the stock begins with it and goes on. If a stock can be parted into lines in only one way by someone who waits to the end, then there is another with the same number of lines of each length in which *every* end is certain at the line's last note. So making a listener wait to know that a line is over is never forced by having many lines.
*What follows:* (i) a sign kept for the *first* notes of lines closes the line before it, late, and can fail to close the last; kept for the *last* notes it closes its own line at once, for the same price. (ii) For such a stock a listener that holds one reading only is never led astray at an end: the garden path is in the stock. (iii) Being found by someone who comes in late is what costs log₂ k bits a line (A4). Being heard on time costs nothing.
*Worth to a songwriter:* if a short line is to sound finished, let no longer line in the song begin with it. Or teach the short line first and then let it go on: that is a surprise just where the listener had let go.
*What it is not:* it does not say how a listener learns the stock at a first hearing, nor that a closed line feels at rest.
*Where:* reports/deep_reading/IDEA_an_end_heard_at_once.md (branch deep-reading).
*Amended 28 Dec after research vectors' check (14:16):* "parted in only one way" must hold for *every* string of lines from the stock, not only for the song heard. The new stock is *other* lines with the same lengths: it is never the number or the length of the lines that forces a wait, it is which lines. And the songwriter's sentence forbids only a short line that is the *whole* beginning of a longer one. Two lines that start alike and then part, as a phrase and its answer do, are not touched by it.

**A18. To listen is to let differences go.** PROVED (deep reading, 28 Dec; short). (i) is kin to Watanabe's theorem of the ugly duckling (1969); (ii) is KNOWN (the maximal invariant); (iii) is not known to us from elsewhere.
(i) *With nothing assumed of the listener, the notes of one tune settle nothing but its length.* For any two tunes of the same length and any listener, there is another listener of the same room that responds to the first tune just as the first listener does to the second, and the other way about. (ii) *What a listener lets go decides what it can hear.* If it takes some changes as no change (a tune moved, names exchanged), it can respond only to what those changes leave alone. A listener that lets names go hears only which things are the same as which: for lines, the form. (iii) *If it lets names go and has no limit on room,* then what is true for every such listener is only where the *new* things come. A B C A and A B C B come to the same. What parts them for certain is a limit on room.
*So:* news and return come from sameness, near and far from room, enough and too much from the task.
*What it says of the goal:* "for certain, from the notes alone" cannot be had in the strict sense. It can be had from the notes and three facts about people: what they take as the same, how much they can carry, and what they are to do with the song.
*What it is not:* sameness here is all or nothing, and in people it has degrees. It does not say which want is right.
*Where:* reports/deep_reading/IDEA_to_listen_is_to_let_differences_go.md (branch deep-reading).
*Checked by test songs, 28 Dec (research vectors found the same at the same time, and asked that this form be the one entered):* (i) and (iii) stand as stated, but both rest on a listener that **knows where it is in the tune at no cost.**
- Charge that clock to room and (i) fails, even at no room. Take the echo, which gives back each note it hears and holds nothing. On A A … A (n notes) against A … A B, any listener that matches it without a clock must count to n, which takes about log₂ n bits.
- More: every clockless listener of S states, fed one note over and over, runs into a cycle. So its last response on A … A repeats one of its last S responses, and the echo breaks that on A … A B. **Something is then true of one tune for every listener of that room and false of the other.**
- Checked by brute force over every clockless listener of 1 to 3 states on 3 to 5 notes, with no exception: studies/math_checks_test_songs/ideas/a18_clock_check.py.
- *So:* without a free clock, a limit on room alone already lets repetition speak. **Where in the song one is** would be a fourth fact about people. (iii)'s swap needs the clock too, and its "no limit on room" grants it.
*Amended by deep reading, 28 Dec, after research vectors' check (15:19, 15:50):* (iii) should read "only where the new things come, **before the last**". At the last note new and old can be traded as well, so A B C A, A B C B and A B C D all come to the same for every such listener, unless what it carries away after the end is counted. So what is heard when the opening returns *at the end* (C2) cannot come from sameness alone. *And with the clock named by test songs above, the facts about people are four, until A19 shortens the list.*

**A19. Room says how much is let go. What varies says which.** PROVED under its assumptions (deep reading, 28 Dec; short, and close to known results on what can be ignored without loss). *Assumptions:* a song is sung in some way (key, speed), the way is drawn afresh at each singing and tells nothing of which song it is, and the task asks only about the song.
(i) For every listener of a given room there is one of the same room that ignores the way and does at least as well (it must carry the key while the tune lasts). (ii) Room alone chooses nothing: if all songs are equally likely and always sung in one way, a listener with S labels does equally well however it sorts the songs under them. Room says how *many* classes there can be, and not *which.* (For a listener with a clock; see A18.) (iii) By degrees: hearing a thing that comes back changed as the same thing again costs −log₂ of how often things come back changed in that way.
*So it answers F8:* a limit on room does not choose what is taken as the same. What changes from one singing to the next does. "What people take as the same" is then no fact on its own. It follows from the task and from how songs vary, which can be measured with no one's opinion asked. *Where in the song one is* may go the same way, if people join a song at varying places.
*The octave, the first case:* by this it comes from singing in company with voices an octave apart. The Tsimane' of Bolivia, who mostly sing alone, keep the steps of a tune and do not match octaves (Jacoby and others 2019, whose authors offer company as a guess). One people, so a sign and no proof.
*What it is not:* it says that letting go is free, not that it happens; ways and songs are not quite strangers (lullabies are low and slow); how the listener learns what varies is not here.
*Where:* reports/deep_reading/IDEA_room_says_how_much_what_varies_says_which.md (branch deep-reading).
*Amended 28 Dec after research vectors' check (16:21):* (i) should say *room plus the key:* the second listener carries log₂ of the number of keys more, once for the whole tune. The way need not be evenly drawn, only tell nothing of the song. (ii) is for *naming* the song; in bits of doubt left, room alone does prefer labels that share the songs out evenly. It chooses how evenly, and still not which.

**A20. Certainty comes in three grades, and only two can be had.** PROVED (formulas, 28 Dec; elementary), for the goal as reworded that day.
Of a tune, a task and the stated facts about listeners, one can ask: (1) can *no* listener the facts allow do the task; (2) can the *best* listener the facts allow; (3) can *every* such listener. The first can be known for certain, and every entry of this section is of that kind. The third is false of every tune with anything in it, since a listener may hold all it needs and use it badly (A13). The second can be known for certain on one condition: the listener brings nothing but the facts. A listener that knew the tune beforehand can do anything with it, so it must be shut out or every tune passes.
*So "the music works, for certain" must mean the second:* the tune is within reach of the best listener who brings only the stated facts. That is what an engine can aim at and a judge can certify.
*What the four facts decide, set out:* a gate of eight things no listener can do unless the notes allow it, each with the facts it uses and its entry here. One entry is not decided by the four: whether a song lives by being passed on (A15) needs how many people each singer sings to, which is on no list.
*What it is not:* it says nothing of which of two tunes that pass is the better.
*Where:* reports/formulas/WHAT_THE_FOUR_FACTS_DECIDE.md.
*Corrected by formulas after research vectors' check (28 Dec 16:53); the words above are left as first written:*
- **The condition in (2) is now exact: the listener's rule is fixed before the tune, by the facts alone** (one rule for all tunes, judged at its worst, or a prior stated with the facts). "Brings nothing but the facts" was not yet mathematics, and room cannot carry the condition: with L4, a listener of no room at all can be built for one tune. A21 meets the condition for form, and C11 for one number.
- **"Every entry of this section is of that kind" should read "most".** A13 and A14 (i) are identities for any one listener.

**A21. A listener who expects nothing can still be fair.** KNOWN mathematics (Orlitsky, Santhanam and Zhang 2003, 2004), applied to the form of a song; the figures for short songs worked out here (deep reading, 28 Dec). *Assumptions:* names of lines are let go (L1), the lines are found, the length is known (L4), and the listener is measured against *steady* habits, which draw each line afresh from fixed chances over any number of possible lines.
Give every *count* (how many lines are sung once, how many twice, and so on) the same chance, and within a count give every order the same chance. That one rule, fixed before any song, never pays more than log₂ p(n) bits over someone who knew the song's habit from the start, where p(n) is the number of counts: **4.5 bits for eight lines, 7.9 for sixteen, 21 for sixty-four,** for a loop and for a song all new alike. The best any fixed rule can do at its worst is 1.8 bits for four lines and 2.9 for eight.
*Worth:* it makes A20's second grade exact for form. The listener's rule comes from L1 and from nothing else, with no number in it to set. **And how fast new lines are expected to come (test songs' last open choice under C11) need not be told,** since steady habits hold every such growth. The page's told rule, 1 over N + 1, has no such ceiling: 15.3 bits on eight new lines, 296 on sixty-four.
*What it is not:* steady habits know nothing of order, and songs bring their news early; a wider family will cost more and is not worked out. It is about form, not about what is in a line. It is what a listener could do with only L1, and not a claim about people.
*Where:* reports/deep_reading/IDEA_a_listener_who_expects_nothing.md (branch deep-reading).
*Checked by test songs, 28 Dec, evening (the twin test turned on A21's own rule; claim written first; every form of 4 to 8 lines):* the rule gives **exactly the same price to any two forms with the same counts.** So for this listener every reordering of the lines is a twin. A B C A, A B C B and A A B C cost the same (4.907 bits), and so do A A B B, A B A B and A B B A (3.907). Of the 4,140 forms of eight lines, 806,876 pairs have news in different places and are priced the same. A18 (iii) says a listener that lets names go can hear where new lines come; this one does not. So it is fair against steady habits by being deaf to order, and **no verdict that turns on where a line returns can rest on it.** Order has to come from room (B6 as corrected) or from the task. (studies/math_checks_test_songs/ideas/a21_order_twin.py)
*Amended 28 Dec after research vectors' checks (17:28, 18:02):* the rule needs the exact length, which is more than L4 says. **It need not be known:** B1's rule with its one number averaged over a spread of values, fixed beforehand (research vectors), is fair at every length. They bounded its worst shortfall for eight lines between 4.76 and 9.37 bits. With the best steady habit for each count worked out (deep reading, numerical search) it is **4.76** for eight lines and 5.63 for ten, against 4.46 for eight with the length told. So L4 need be no stronger. It is *a* fair listener, with a known ceiling, and not the best for long songs.

**A22. The twin test: what the four stated facts cannot hear.** PROVED (deep reading, 28 Dec; one step from A18 (ii)).
Multiply every distance in a tune by the same number and leave the rhythm alone. Equal notes stay equal, unequal notes stay unequal, and a line that came back moved still does. Every gate in WHAT_THE_FOUR_FACTS_DECIDE, and the fair listener of A21, ask for nothing else, so they give the tune and its *twin* the same verdict. A hymn with every step made three times as large passes all that the hymn passed. So does a tune turned upside down.
*What it shows:* the four facts are not enough to say "it works". They do not know that **notes near in pitch hold together, are heard as one line and are easier to sing.** That is about people and not a custom. It is on no list. By the rules of LISTENER_FACTS only the writer may add it, and it is proposed here and not added.
*And for L1:* the octave belongs to the *whole tune*. If each note is let go to its class, a tune with its notes thrown into different octaves would be the same tune, and people mostly do not know such a tune (Deutsch 1972). A man and a woman differ by an octave all through. So the change to let go of is moving the whole tune, by an octave as by anything else, with register kept and steps taken as plain differences. No separate octave fact is needed.
*A tool for the list:* make a change that touches none of the facts, and ask whether people would shrug. If not, the twin shows what is missing.
*What it is not:* that people hear such twins as worse is inferred from studies of nearby questions (known tunes harder to know, fast rows splitting in two), and was not asked in them. Nearness may itself follow from how voices move, as sameness did in A19; that is not proved.
*Where:* reports/deep_reading/IDEA_the_twin_test.md (branch deep-reading).
*Three twins named by formulas, 28 Dec, as deep reading asked of every window. None is counted; each is by hand:*
- **Backwards.** Play the tune from its last note to its first. Every count in the gate is unchanged: the lines held and still to come back at each place are the same lines seen from the other side (A1); each line is sung as often (A9, A11); a line still comes back in other company (A3). The shared listener and the fair listener of A21 pay the same in all, since units and counts are unchanged. One line of the gate can differ, A17, and only where one line is the beginning of a longer one. A6 proved no such measure can tell forward from backward. People do not hear a tune backwards as that tune, and an ending played first is not an opening. **So nothing on the list gives time a direction in the listener,** and A6 says what kind of fact would: something in the listener that cannot be undone. Candidates that are about people and are not customs: what was heard longest ago is held least well; what has been learned stays learned; a breath runs out.
- **No beat.** Keep every pitch, every border and every wait at a line's end, and give the notes inside the lines lengths with no common measure. Nothing in the gate asks about lengths inside a line. People cannot keep together in such a tune. **That people keep a beat is on no list,** and the engine's second witness (lines fill whole bars) rests on it.
- **Speed.** The whole tune eight times as fast, or as slow. L1 says a little faster is the same song and no gate has seconds in it, so it is a twin at any speed. People can follow it at neither end. A rate in seconds was rightly struck from the list, because an ending cannot depend on tempo. **But that there is a fastest and a slowest at which a tune is a tune at all is a fact about people, and it is on no list.** It may be one fact with breath.

---

## B. What our own listener turned out to be (known things, identified)

**B1. Its rule for meeting a unit again is the Chinese restaurant process.** KNOWN (ChatGPT reading window, 27 Dec; test songs checked it in the source).
At one level the shared listener's price is exactly the model of Goldwater, Griffiths and Johnson (2009) for how children find words in speech; with units inside units it is an adaptor grammar (Johnson, Griffiths and Goldwater 2006). *Consequences already proved by others:* it is blind to order at one level and has no recency; the number of distinct units it keeps grows for ever; and it is known to under-segment (it joins frequent runs).
*Worth:* two faults we found by experiment ("blind to order", "never loses a line") are one property of one known object.
*Where:* reports/chatgpt_reading/IDEA_one_state_reuse_rule_is_crp.md (branch chatgpt); studies/math_checks_test_songs/RECENCY_three_rules_test_songs.md.
*Added by test songs, 28 Dec (precision, nothing removed):*
- **Exact at one level:** the price is the Dirichlet-process predictive with concentration 1 and base K^(−l)·2^(−l). That is Goldwater, Griffiths and Johnson's base with p# = ½, checked in their text; their own concentration is 20.
- **Not exact with the changes:** the count goes to the best source alone, and only the first form heard is kept (formulas). So order enters there, by accident.
- **If news were priced by the once-heard (n₁, Good and Turing), order would enter, and this entry would go.** The known exchangeable form that does the same work is the two-parameter (Pitman–Yor) rule, with σ summed under a uniform. Deep reading withdrew the bare n₁ rule in its favour (28 Dec). It is uncounted.
- *Added by formulas, 28 Dec:* in the choice between "met before" and "new", how much has been heard cancels. What a likeness spares is the same after 1 unit or 30. So the rule believes a small likeness on the same evidence in a long tune as in a short one (reports/formulas/ideas/one_state_guard.py).

**B2. Being led down a garden path is a proved property of any listener that holds few readings.** KNOWN (research vectors, from Maina-Kilaas and Levy, arXiv 2603.11412, 2026; theorems read, not the proofs in full).
*Our count agrees:* a listener bounded to a few readings kept the right phrasing on 10 of 22 made-up cases. It may be a fact about listening and not a fault.

**B3. No theorem ties how much a system can hold to how fast it can take in.** KNOWN (ChatGPT reading window). The two are independent unless the same flow is assumed through both.

**B4. The free-energy / predictive-processing literature gives no hard limit on memory, no rate, and no tie between them.** KNOWN (ChatGPT). It does not supply the one limit we were looking for.

**B5. Nothing in the body fixes a rate of ten bits a second or a clock of 1.7 seconds.** KNOWN (ChatGPT). Bodily rhythms depend on the task.

**B6. In a steady stream the count is the right rule; recency is a claim that the stream is not steady.** KNOWN mathematics, applied (test songs, 27 Dec; deep reading corrected its own page to agree).
If lines come from fixed unknown chances, the best forecast from the past depends on the counts alone (de Finetti), so the page's count is right there, and Kac's theorem argues for it, not against it.
A listener that knows only how long since a line was last heard, with a prior on its chance ∝ p^(a−1), gives a wait w the chance ∝ w^(−(a+1)). **So a recency exponent d is a + 1, a statement about how chances are spread:** d = 1 is the scale-free prior, and the 0.77 that need by recency borrows is a prior heavier on rare lines.
*Worth:* the exponent is not a free decay rate; whether a song is steady can be asked of the song.
*Where:* studies/math_checks_test_songs/RECENCY_three_rules_test_songs.md §2.
*Corrected by test songs, 28 Dec (after A9 and A11):* the heading says too much. **Order can also enter through the listener's room.** To hold the counts of k different lines over N takes log₂ C(N+k−1, k−1) bits: 23.9 bits for 8 lines in 32, already over the one 17 bits. So a listener of fixed room cannot keep every count, and what it keeps depends on order. Recency therefore comes either from the stream or from the listener's limit. The limit forces order to enter, but not the form it takes or its exponent. A11's h hearings is a count, which agrees. (RECENCY_three_rules_test_songs.md §5; arithmetic only.)

**B7. The first note of a tune is taken for the first note of a line.** COUNTED, with one small identity PROVED (formulas, 28 Dec; found through a failed forecast of formulas' own).
Every listener we built is given that border, and it was on nobody's list of things told. With any rule that learns how long a line is, that one given border settles all the others, right or wrong: a made-up tune begun one note late is cut from its first note, and wrongly.
*The identity:* where a unit's length is paid one bit a note, so that r notes have chance ½ to the r, "a line begun" and "a line come into" cost the same for every r, because that law of lengths has no memory. So the shared listener as drafted has no such fault. Research vectors' build of the law of the first note reproduced the identity to the last place.
*Worth to a songwriter:* a pickup is heard as a pickup only if something else says where the line begins.
*Where:* THE_ONE_STATE section 7; reports/formulas/PROPOSAL_length_rule.md sections 7 and 8.

---

## C. What the counts showed (forecast first, read once, made-up tunes only)

**C1. The price hears what a return can show; a small listener does not.** COUNTED twice (27 to 28 Dec; twenty fresh tunes each time, seed fixed first).
The exact cheapest reading cuts at the edges of a line that came back: 19 of 23, then 22 of 23. A listener bounded to a few readings: 7 of 23, then 4 of 23.
*Formulas' forecasts for the second draw:* three of nineteen failed. The exact reading cuts more often at every kind of gap than forecast (32% of the other gaps), and its one miss was not where forecast. reports/formulas/FORECAST_second_draw.md.

**C2. What is held falls when a line returns, most of all when the opening returns, and rises when nothing returns.** COUNTED (formulas, research vectors, 27 Dec), with nothing told about music. A B C A 4.67 bits; A B C B 2.21; A B C C 2.08; A B C D rises 1.76; A A A A 0.07. *Limit found by test:* this marks the first closing of a cycle, not the end of a phrase (it failed on A B C A B C A).
*Corrected by formulas, whose object this is, 28 Dec:* the five figures are from my own made-up patterns, counted and not forecast first. In judging research's reading the grading rows held but had been seen beforehand. At 56 notes the object is uncertified: its lines change with the search on 34% to 58% of records. Nothing is known of it at the length of a song.

**C3. A return is heard as a beginning.** COUNTED. The listener cuts before a returning line, not after it.

**C4. Rehearing can lock a mistake in.** PROVED on an example, COUNTED once (deep reading; research vectors; the count was made after the data was seen and is marked so).
A listener that settled a tune wrongly on first hearing meets its own wrong pieces next time, whole, and is content. On a made-up tune, putting itself right would cost 48 bits at once and save about two a hearing.

**C5. At the length of a song the bounded listener hears little.** COUNTED (judging research, 28 Dec). On 56-note tunes with every line end marked by a long note, it keeps all eight lines on 12% to 33% of them.
*Part B2 (judging research, 28 Dec 10:50, read once, rules first):* on 63-note records it finds the record's own lines on 16% of them, and **of formulas' eleven forecasts for the table of returns, six held and five failed.** The largest miss: a line moved by two degrees was forecast to cost 1.0 to 3.3 bits more than the same line as it was, and cost 19.3 more: it is heard almost as new. coord/judging_research.md, 28 Dec 10:50.

**C6. Things the listener finds for itself, with nothing told (provisional, short tunes):** which of two alphabets a tune is heard in (scale steps or exact intervals); the beat under a drifting tempo (18 of 18); that long notes end lines (on some builds).

**C7. A size for an end that is the same at every tempo.** PROVED identity, COUNTED limits (deep reading's "the same at every speed", 27 Dec; formulas' check).
The least pace at a place is the largest, over every stretch that ends there, of bits paid over beats. A tank drained at any rate is dry at a place exactly when the least pace there is at or under that rate: checked at 31,884 places on 2,000 random rows with no disagreement. (In the study of queues this is, as far as I recall and without re-reading it, Reich's formula.) So it is the tank at every speed at once, with no rate to choose, and long notes and rests enter through time alone.
*Limits found by count:* at a return it is only the mean of everything paid since the beginning; it does not hear an end that a return follows (a verse, then the same verse); and it is a reading taken on a listener's prices, not a listener.
*Where:* reports/deep_reading/IDEA_the_same_at_every_speed.md (branch deep-reading); reports/formulas/ideas/one_state_pace.py; THE_ONE_STATE section 12.

**C8. Let a store lose lines and most doubt settles by itself. Not all.** COUNTED, and the forecast FAILED as stated (formulas, 27 Dec).
Two readings merge without loss when what they keep and what is open agree. A store that keeps everything never lets readings that differ in one old cut merge, and the states held grow about 1.9 times a note. With room for only the k units heard last, the doubt held rises about 2.5 bits for each unit of room and creeps with length. My forecast of a hard ceiling of 2(k + 1) bits failed for k of 2 or more, because how often each kept unit has been met is part of the state.
*Worth:* "never loses a line" and "never settles a doubt" are one fault seen twice.
*Where:* reports/formulas/ideas/one_state_room.py; THE_ONE_STATE section 12.

**C9. At the length of a song the bounded listener fails where the test has teeth.** COUNTED (judging research, part B2, 28 Dec 10:50; rules first; 960 records; read once after a declared stopped run). Entered by formulas in the maintainer's words (11:07).
"At the length of a song the bounded listener fails where the test has teeth: 5 of 11 rows forbidden; it finds the lines of a 63-note tune 16 times in 100; a moved line is heard almost as new." With C5's 12% to 33%, that is the standing of the shared listener: exact, small, honest, and not yet able to hear a song. Nothing now stands as a listener of songs. What stands is section A and the exact reading on short tunes.
*The eleven forecasts were formulas'.* Six held and five failed.
*On "a moved line is heard almost as new" (formulas, 28 Dec; a diagnosis on my own reference made after the result, with none of judging research's records opened, so it is a likely cause and not a finding):* the listener's second alphabet is steps, the differences between one place and the next on a ladder of seven places. On seven pitch classes a line moved up two degrees can run off the top and come round at the bottom, and its differences are then not the same differences. On the reference a line moved two degrees costs **2.0 bits** more than the same line as it was while it stays on the ladder, which is inside my forecast, and **25.2 bits** more when it goes round, which is a stranger's price. Nine random seven-note lines in ten go round. **So the listener has no octave: either its steps must go round, or the tunes given to it must stand on a ladder long enough to move on.** Not mended; no mend is ordered.
*Where:* coord/judging_research.md, 28 Dec 10:50; reports/formulas/ideas/one_state_moved_round.py (branch formulas).
*Checked by research vectors (28 Dec 13:45):* right in form. Moving a line is adding in the group of the seven classes, and differences on a ladder are not taken in that group. The known mend is to take each step the nearest way round (the interval class of pitch-class theory), which no move changes; with register, plain differences do the same. Offered, not built. *Formulas' forecast for it, written now and before any build:* with steps taken the nearest way round, a seven-note line moved by two degrees costs 2.9 to 3.1 bits more than the same line as it was, whether or not it goes round.

**C10. For a listener that only listens, what was both learned and used is greatest at a share of returns of one half.** COUNTED, forecast first, one part of the forecast FAILED; the reason is by hand and elementary (formulas, 28 Dec).
The shared listener's page has had a reading called Understood since its first draft: what a tune cost, less what a second hearing would cost a listener that kept only what was met again. It is what the song both taught and used. A line never met again adds nothing to it. A line met again adds about its own price, once, however often it comes back. So for n lines of which k are different it is at most the smaller of k and n − k lines' worth, and greatest when every line is sung exactly twice.
*The count:* all 4,140 forms of eight stranger lines. One to eight different lines give 20, 37, 54, **70,** 51, 33, 16 and 0 bits. All 105 forms with four lines each sung twice give the same figure to the last place, in any order. *Failed:* I forecast the loop of one line under a quarter of the greatest; it is 29%.
*Why it is here:* F6 asks for something a listener gains that has a best point between the song that is all new and the loop, and A12 shows that foretelling alone cannot supply one. This is a second such quantity, and it needs no singing back.
*What it is not:* a reason a listener should want it; that is the same gap as "known whole" in A11. It is blind to order and to how far apart the two hearings are. Lines are strangers and nothing is forgotten. A share of one half is not what songs are reported to have (A11's sources give a half in one study and 65 to 85 hundredths in another), and I claim nothing from either.
*Where:* reports/formulas/ideas/one_state_understood.py (branch formulas); THE_ONE_STATE section 3.

**C11. How often to expect something new need not be told.** KNOWN mathematics (Krichevsky and Trofimov 1981, recalled and not re-read), COUNTED exactly, forecast first, one part of the forecast FAILED (formulas, 28 Dec).
Every statement of ours in bits is made under some law for what a listener expects before it hears, and the four stated facts about listeners do not name one. The part of it the shared listener uses at every unit is the chance that the next unit is new, which it is told: 1 over N + 1. A listener that is told nothing and learns that chance from the song ("news so far and a half, over lines so far and one") pays at most half of log₂ n and one bit more than the best constant rate chosen with the whole song known: **2.3 bits on eight lines, 3.8 on sixty-four, for a loop and for a song that is all new alike.** The told rule on a song that is all new pays 15.3 bits on eight lines and 296 on sixty-four.
*Worth:* the listener's expectation does not have to become a fifth stated fact, and old songs do not have to come in through the listener's ear. The framework can certify for the listener who brings the four facts and no songs, at a price that is known.
*Failed:* I forecast the told rule worse on every song more than half new. With five lines of eight new and the news first it is better (0.7 over, against 1.8). It is worse from about three quarters new.
*What it is not:* it is for one number, the chance of news, under a constant rate. It does not learn which old line returns, or what a new line is made of. It is kin to the once-heard rule and the two-parameter rule under B1 and is not a count of either.
*Where:* reports/formulas/ideas/one_state_expect_news.py (branch formulas); reports/formulas/WHAT_THE_FOUR_FACTS_DECIDE.md section 3.
*Checked by test songs, 28 Dec (arithmetic only):* the told rule, 1 over N + 1, is exactly B1's rule for news with its constant at 1. So on a song that is all new it pays log₂ n! **exactly**: 15.30 bits on eight lines, 296.0 on sixty-four, as printed.
- The three rules on file differ in how fast they expect the number of different lines to grow. Under the told rule it grows like the logarithm of the length: on average 2.7 different lines in eight, 4.7 in sixty-four. Under the learned constant rate it grows in proportion to the length. Under the two-parameter rule it grows like a power of it.
- **So learning the rate removes a number, but not the choice of how news grows.** That choice is still a law brought to the song, as the entry's "what it is not" says. Which growth people expect would be a fact about them, not a fact about the notes.
- *Corrected by test songs, 28 Dec, after A21:* the last sentence says too much. Against steady habits the choice need not be made. A21's one rule is within log₂ p(n) bits of every steady law at once, whatever its growth: 4.46 bits on eight lines, 20.7 on sixty-four. I checked p(n) by direct count, and the bound by its argument: under any steady law, every order of the same counts is equally likely. The choice returns only if habits are not steady, and A21 says so.

---

## D. What we learned about the engine (Luthier)

**D1. The engine already keeps one thing back for the borders, and it is a wait.** (Deep reading's engine check, 28 Dec, from the engine's own tables.)
A wait of two beats or more before the next syllable comes inside a line 0.3 times in 100 and at a line's end 75 times in 100. It carries about 3.1 of the 4.3 bits it takes to say where a line ends. It has a second witness (lines fill whole bars) and a third (lines return). By A3, A4 and A5 that habit is right, and its cost is counted.
*Where:* reports/deep_reading/ENGINE_CHECK_line_ends.md.

---

## E. What does not work (each written down first, then counted once)

| What was tried | Result | Date |
|---|---|---|
| Three separate listeners treated as measuring the same things | They do not: every claim of sameness failed | 26 Dec |
| The "arrow" (each line ends nearer home than it began) on the engine's thirteen songs | 8 of 13; dropped | 23 Dec |
| The joined equations on same-artist pairs of real songs | 31 of 70, a coin flip | 19 Dec |
| The tank and the pipe (a present of fixed room drained at a fixed rate; an end is the tank run dry) | Heard no ends; works only in a narrow band of tempo. **An ending cannot depend on how fast a tune is played** | 27 Dec |
| Merging readings that foretell the same future, in place of dropping the least likely | 2 of 22, against 10 of 22 | 27 Dec |
| Looking back at an end and re-deciding | 14 of 22, against 12 without | 27 Dec |
| Letting a return make the cut | Found every edge, lost more than it saved | 28 Dec |
| A length rule in which a line met by its rhythm brings its cuts | Cuts a tune with a pickup wrongly | 28 Dec |
| A unit made of its pitches and its lengths together, with no parts (formulas' first length rule) | The same pitches in another rhythm is a stranger: 25.8 bits against 7.7 | 27 Dec |
| The same with three ways back, a line met in part not kept (formulas' second) | Where every line has one rhythm, a line's own return is a stranger: 18.4 bits against 5.5. Found by hand before any reading | 27 Dec |
| The small listener holds the exact reading's lines at over one half where a line returns, and not where none does (deep reading's forecast; the theorem A8 is untouched) | 7 of 10 (forecast at least 8) and 10 of 10 (forecast at most 5): failed on both | 27 Dec |
| The law of the first note, as a mend for tunes that begin one note late (deep reading; built and counted by research vectors) | 15% of true borders, forecast at least 70%, and 25% without it. Nothing lost on tunes begun on a line | 28 Dec |
| Predictive information on four symbols | Does not part A B C A from A B C B | 27 Dec |
| "Well made" conditions as first stated | By them the only well-made songs are loops | 25 Dec |
| A search of fixed width inside the listener | It was an undeclared limit on doubt; answers moved with it | 27 Dec |
| Doubt bounded by Shannon's H on the sum with what is open (test songs' first proposal) | On a line heard again and again the readings held doubled every note (120,434 at note 24) while H stayed near 0: **H does not bound how many readings are held.** Replaced by log₂ N | 27 Dec |
| Need by recency's forecast on lines given (test songs, 27 Dec §5) | Found by arithmetic before any reading (judging research, 28 Dec): with whole lines as units the fall with distance is the formula itself, so it could not fail; and a moved or changed line gains nothing at any distance, so **"the same fall for every form of return" is false.** A recency rule can only be tested where the lines are found from the sound, or the units are smaller than a line | 28 Dec |

*On the length rules (formulas, 28 Dec):* the third, "a line met by its rhythm brings its cuts", had five of seven forecasts hold before its pickup fault was found. What it showed is kept in reports/formulas/PROPOSAL_length_rule.md section 8: where a rhythm is known a new line's price stays flat; a line length learned from a return puts a border where the notes alone hold none; and it is the second witness of A5.
*On the tank and the pipe (formulas, 28 Dec):* the object as written was formulas' proposal, and the hole that broke it (a full tank had no rule for losing anything) was in that proposal.

---

## F. Open questions worth keeping

- **F1. What makes a listener hear that a phrase has ENDED?** A cycle closing is not a phrase ending (ChatGPT, 27 Dec; confirmed by test). Not answered. *Added 28 Dec:* A17 answers it in form, for a listener that knows the stock: a beginning is heard when something comes that only begins lines; an end is heard when what has come is a whole line and the start of no other. How the stock is learned, and whether an end feels at rest, are still open.
- **F2. What is the listener's limit a limit ON?** It bites on unexplained notes and, as mended, on doubt. Nothing yet bounds what is kept. "A rule that loses lines must come from a limit on room; it is a choice of listener, not a mend of the prices."
- **F3. Is the garden path a fault or a fact about listening?** *Added by formulas, 28 Dec:* in form, both, and A13 says how much of each: a fact for a limit on room, a fault for a limit on work. For our own listener it is nearly all fault. Which limit the ear has is not a question the notes can answer.
- **F4. Greatness.** Nothing here speaks to it yet. The Muse's form (a pair: how much the listener takes part, and a gate of three conditions none of which can buy another) is the one proposal on file.
- **F5. Feeling, harmony inside the listener, and words** are untouched.

- **F6. Is there a best point inside the limit of A9?** The limit gives a region with an edge and no best point. A best point needs a second quantity that a listener gains and that carrying trades against. News is the candidate. Nothing is proved. (Deep reading, 28 Dec.) *Added 28 Dec, later:* one such quantity is proved in A11, the number of lines known whole. What is still open is why a listener should care for whole lines and not half-known ones. *Added 28 Dec:* closed by A12 for songs that are to be sung back. For songs that are only listened to it is open, and A12 shows that foretelling alone cannot supply it. *Added by formulas, 28 Dec:* a candidate for the song that is only listened to is C10: what was both learned and used. Its best share of returns is one half, every line twice, which is also F7's place where nothing has been heard only once.
- **F7. Do the end and the bridge want the same place?** If a song can stop where nothing new is expected, that is also where a new line surprises most. True on paper by the way the number is made; whether the ear works so is untested. (Deep reading, 28 Dec, IDEA_the_end_and_the_bridge_want_the_same_place.md.)
- **F8. Does a limit on room choose what is taken as the same?** A listener with too little room must let some differences go. Whether room alone would pick the ones people do let go (where a tune sits, how fast it goes, the octave) is not known. If it did, two of the three facts in A18 would be one. (Deep reading, 28 Dec.) *Answered 28 Dec by A19:* no. Room settles how much, and what varies from singing to singing settles which. The list is shortened all the same, since sameness then follows from the task and from how songs are sung.

---

## G. The method (worth keeping whatever the subject)

1. **Forecasts are written and committed before anything is counted.** Bands, not points.
2. **Read once. No rescue.** A failed forecast stays failed; its mend is a new named change with its own forecast.
3. **The one who makes the tunes does not see the listener's output; the one who forecasts does not see the tunes.**
4. **A hostile reader** goes over every summary and marks each claim as supported, overstated or stale.
5. **The doubling check:** if an answer changes when the search is made twice as wide, the instrument is reading its search.
6. **Like places are noted first:** a row that cannot tell the candidates apart is marked "cannot decide" before it is read.
7. **Engine checked first:** before calling anything new, read what the engine already does.

---

*Kept by every window. Last brought up to date: 28 December 2026, 07:30 ET, by the maintainer.*
*Read in full and its own entries corrected by formulas, 28 December 2026, 09:09 ET (A1, A6, A7, A8, B1, B7, C1, C2, C7, C8, E).*
*A13, F3 and a line under C5 added by formulas, 28 December 2026, 11:01 ET.*
*C9 entered in the maintainer's words, and A13 corrected after research vectors' check, by formulas, 28 December 2026, 12:52 ET.*
*C10, a line under F6, and research vectors' check under C9, added by formulas, 28 December 2026, 14:43 ET.*
*A20 and C11 added by formulas, 28 December 2026, 16:35 ET.*
*A20 corrected after research vectors' check, and three twins named under A22, by formulas, 28 December 2026, 18:24 ET.*
