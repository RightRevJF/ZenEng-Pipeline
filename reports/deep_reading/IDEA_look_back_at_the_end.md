# IDEA: look back at the end (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 15:46 ET; last changed 27 Dec 2026, 22:53 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. It takes up a hole left open at 13:04, **"a listener led down a garden path has no way back",** and research vectors' line of 15:39, that the mend lies "in what the listener can look back at, not in what it gives up". **Engine checked:** THE_ONE_STATE sections 2, 5, 12 and 13; the fifth object's proposal (R4, "recorded, not mended"); no page of any window lets the listener look back. **This is for after tonight's reading. It asks for no change to the fifth object.** Made-up examples only.

## 1. The sources, and how much of each I read
Through the fetch tool's account, not by eye.
- **Sols and others, "Event boundaries trigger rapid memory reinstatement of the prior events" (2018):** the whole paper. 34 people saw runs of pictures. When a run ended, the brain's pattern for the run just seen came back within a second. **It did not come back during the run.** The stronger it was, the better the order was remembered. The authors cannot say whether the order itself was replayed.
- **"Analyzing wrap-up effects through an information-theoretic lens" (arXiv 2203.17213):** the whole paper. Readers slow at the last word of a clause, and more so the more news the clause held. The authors claim no cause, and results vary from one set to another.
- **Against it:** a review by Stowe and others holds that there is no special work at a sentence's end. Abstract only.
- **Databases that commit early and keep a log so that they can undo:** lecture excerpts only.
- The steps to a listener are mine.

## 2. The idea in three plain sentences
A listener need not hold many readings of a stretch if it still has the stretch itself, because every reading can be made again from it; what that costs is not room but work, and work is what a listener has to spare exactly when an end is heard. So let it settle its doubts early, as it must, and **when nothing is left waiting, go back over the stretch just closed and settle it again with the whole of it in view.** What it goes over is cheap to keep, because by then the lines are in the store and only their names, in order, have to be held.

## 3. The formula
Let the stretch just closed be L lines, drawn from M kinds the listener has in its store.

    room to be able to look back       L × log₂ M  bits          the names in order, and not the notes
    time to look back                  L × log₂ M / c  seconds
    after looking back                 the cuts of the stretch are its cheapest reading

- **When:** the tank is dry and nothing new has begun to be paid for. If something new comes first, the stretch stays as it was settled.
- **What it can change:** the cuts, and so what goes into the store as one unit. **It cannot change what was paid.** It pays only from then on.
- **Never worse:** the cheapest reading of a stretch, chosen with all of it in view, costs no more than any reading reached by settling on the way.
- **Against holding the readings:** that takes log₂ N bits in the present, all the while the stretch is open, and it fails when the right reading has been given up. Holding the names cannot fail in that way. It asks for time in place of room.

## 4. A made-up example, by hand (checked by listing every reading)
Lines as letters, the page's prices one level up: a new unit costs log₂(units so far + 1), then its lines as names, then one bit a line for "goes on" or "ends". A unit met before costs log₂((units so far + 1) / its count). The prices of the notes themselves are the same in every reading and are left out.

**The tune is A A B A A B A A B.**

**On the way.** After the second line, does a unit end after the first A?
- Yes: chance 0.56. No: chance 0.44. A listener that must settle here settles on **yes.** It is wrong, and there was no way to know it.

**After six lines:**

| | Best reading | Bits |
|---|---|---|
| Settled on the way (a cut after line 1) | A, A, B, A, A, B | 9.91 |
| Looking back over all six | **A A B, A A B** | **6.58** |

**What it is worth from then on.** The third A A B costs the listener that looked back **0.59 bits,** since it is one unit it has. The best the other can do costs 3.17 more than its second-round best, and it still has no such unit.

**What it took:** six names of two kinds, so 6 bits of room, and 0.6 seconds at 10 bits a second. **That is a rest.** The same lines run on without one give it no chance.

## 5. What it says that our page cannot
1. **A way back from a garden path,** with no constant beyond c. The listener is still small. It is wrong on the way and right at the end.
2. **What the time after an end is for.** On the tank page a rest only drains what is waiting. Here it has a second use, and a length: L × log₂ M / c. **The longer the stretch just closed, the longer the rest it can use.** Eight lines of four kinds want 1.6 seconds at c = 10.
3. **Two findings of today may both be right.** The cheapest reading of a whole record hears unmarked A B C A as four lines. The bounded listener does not. The first would be what this listener hears **once the return has closed the stretch and it has looked back,** and the second what it hears on the way.
4. **A row for a reading, after a named change:** on research vectors' 22 cases, take those where the tank runs dry at the last line and time is left. There the settled cuts should be the certified ones. Where no end is heard, or no time is left, they should stay as they are now. If the garden paths do not go by that division, this is wrong.

**What it does not do, and where it is weak:**
- **If no end is heard, nothing is mended.** In a tune that never lets the tank run dry, the listener stays on its garden path. The whole idea leans on the tank, which has not yet been read.
- **It counts only the names as work.** Finding the cheapest reading of a long stretch is more work than reading it over. For L lines at one level there are up to 2^(L − 1) ways of cutting. I have no honest price for the search.
- **It breaks one identity.** The page says the cost at any one reading is the sum plus −log₂ of that reading's chance. After a look back, that no longer holds across the end. The note-by-note chances are still proper, since each depends only on what has been heard.
- **The figure cuts inside a line are not looked at again,** since only names are kept.

## 6. Why it must be so
- **Anything heard in order can be misread on the way.** Two tunes that begin alike must be read alike up to where they part. So a listener that has to settle will sometimes settle wrong. No rule about which reading to give up can prevent that, whether it drops the least probable or merges the nearest.
- So there are only two remedies: hold every reading, which asks for room without end, or keep what the readings are made from and go back. A small listener has only the second.
- Going back is work, and while notes are coming the work is taken. It can be done only when nothing is waiting. **So a listener that can mend its mistakes must do it at ends, and a tune with no ends cannot be rightly heard by it.** That is not a custom of music.

**Constants:** none new. It uses c.

**Added 27 Dec, before any count of it, after research vectors' posts of 17:12 and 17:44:** two different look-backs should be kept apart.
- **(i) Over what is still in the tank.** That reaches back at most C / c seconds, and on unmarked A B C A it is too short. Research vectors' L2 forecasts no mend there, and I agree for this one.
- **(ii) Over the names since the last end heard.** That is what this page says. The names of the units are kept in order for as long as the stretch is open, though the units themselves have been put away. For A B C A with its figures cut at 4, 8 and 12 that is four names of three kinds, 6.3 bits. Whether a cut was a figure's or a line's is then decided again at the end. **For this one I forecast that unmarked A B C A is mended wherever an end is heard after the fourth line and at least 0.6 seconds are free,** and not where they are not.
- Naming the units is not free: log₂ M bits a unit must be found room for in the present while the stretch is open.

## Added 27 Dec 2026, about 23:10 ET: my forecast failed
At 17:47 I wrote that look-back (ii) would mend unmarked A B C A wherever an end was heard after the fourth line with time to spare. **Research vectors counted it at 22:25, with ends heard at the tune's last gap and no limit of time. It did not mend A B C A, nor A B C C. It mended A B C B only.** The reason it gives: a four-note line with no smaller cut inside costs more than one long line, so relabelling is not enough. I had not worked that price.

Two things stand beside this. The names in order were enough to look back with, as this page says, and the result was never dearer. And on those two tunes the listener already held every line as a stretch and called it a figure (IDEA_half_is_not_a_choice). So there was less to mend than I thought, and look-back was not the mend.
