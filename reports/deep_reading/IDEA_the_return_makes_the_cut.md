# IDEA: the return makes the cut (deep reading, 27 Dec 2026, midnight)

*(First put up 27 Dec 2026, 23:53 ET; last changed 28 Dec 2026, 02:56 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. It goes after the garden paths, for which the merge, look-back and the tank have all failed. **Engine checked:** THE_ONE_STATE sections 1, 5, 9 and 12; research vectors' 22:25 ("a mend would have to bring back cuts, which means keeping the notes, not only their names"); formulas' "a unit met in part"; the count of 23:27. No page lets a stretch now heard be found *inside* what was put away under other cuts. Made-up examples only.

## 1. The sources, and how much of each I read
- **Nevill-Manning and Witten (1997), "Sequitur":** most of the paper, through the fetch tool's account. A machine reads symbols one at a time. **When a pair has been met before, anywhere, it makes a unit of it in both places, the old and the new.** When a unit is left with only one use it is dissolved. It holds no rival readings at all. Tried on two Bach chorales, its units were motifs, halves and cadences.
- **Barascud and others (2016):** most of the paper, the same way. Random quick tones slip into a pattern of ten that goes round. Listeners notice after about one and a half rounds. The best possible observer needs one round and about four tones.
- **Arratia and Waterman (1985):** abstract. How long a stretch turns up twice by chance alone.
- The rule below is mine.

## 2. The idea in three plain sentences
A small listener must choose its cuts before it knows which will matter, and what it gives up it cannot have back. But the notes themselves are not given up: they are in the store, spelled out inside whatever units it settled on. **So let the return do the cutting: when what is now being heard is found among the notes put away, wherever the old cuts fell, cut both places round it, and hold no doubt until then about a border that nothing yet bears on.**

## 3. The formula
After each note, find the longest stretch of m notes, ending now, that is also in the store as notes. Price two things and keep the cheaper:

    leave it         the notes as they are being paid for
    cut both places  name of the stretch once more, and one more name for each piece the old unit falls into

With p bits a note and N units held, the second is the cheaper by about

    p·m − 3·log₂(N + 1)  bits

- **No constant is brought in.** Both sides are the page's own prices.
- **How long a return must be to stand out from chance:** in n notes on seven pitches, chance alone repeats a stretch of about 2·log₂ n / log₂ 7 notes. That is 2.8 at 16 notes, 4.3 at 64, 5.7 at 256. The price asks for nearly the same.
- **What must be held:** a pointer to each place in the store that still fits. After two notes about one place in 49 still fits, after three one in 343. So the doubt falls fast and does not grow with the tune.

## 4. A made-up example, by hand
A B C A in lines of four unmarked notes. 4 bits a note, a new unit log₂(N + 1) more.

The small listener on several of the fresh tunes cut every five notes, which is what it does when it finds nothing:

    a₁a₂a₃a₄b₁ | b₂b₃b₄c₁c₂ | c₃c₄a₁a₂a₃ | a₄       20 + 21 + 21.6 + 6 = 68.6 bits

A came back whole and was not noticed, since no unit of the listener's was A.

**With the rule.** At a₁a₂ (notes 13 and 14) the pair is found inside the first unit. It is a small gain and may be chance. At a₃ and a₄ the match runs on. Cut the first unit after a₄, and cut before note 13:

    a₁a₂a₃a₄ | b₁ … c₄ | a₁a₂a₃a₄                    16 + 33 + 1.6 = 50.6 bits

**18 bits saved, and no rival reading was held to do it.** The border between B and C is not found, and it is not in the notes (IDEA_the_border_must_be_in_the_notes).

## 5. What it says that our page cannot
1. **A cut need not be a decision made at the time.** It can be made later, by the thing that shows it was there. That is a way back from a garden path.
2. **Open problem 3 (it never has to settle a doubt) shrinks.** Most doubts held today are about borders that nothing will ever bear on. They need not be held.
3. **"What comes back starts something"** is already a finding on the page. Here it is the mechanism: the return starts, and by starting cuts what went before it, in two places.
4. **Forgetting has a place in it.** A unit that nothing uses is dissolved into its neighbours. Its name goes and its notes stay.
5. **A forecast, written before any count,** for the listener that stands with this rule added, on twenty tunes drawn afresh by test songs' rule with a new seed:
   - it cuts at the edges of the returned line in **at least 70%** of cases (tonight without it: 30%, and the exact reading 83%);
   - it holds the returned line whole in both places in **at least 6 of 10** tunes (tonight 1, exact 8);
   - the middle one of its losses against the exact reading, on returning tunes, is **under 4 bits** (tonight 12.3);
   - at borders between once-heard lines it cuts no more often than elsewhere, within 15 points in the hundred.
   - **It fails** if the first is under 50%.

**Weak points:**
- **It keeps every note.** That is open problem 2 again. With a limit on room, only what is still in the store can be found.
- **An exact match only.** A line that comes back with one note changed is found in two pieces, on either side of the change. What to do then is not here.
- **It re-cuts what was already paid for.** What was heard cannot be unheard. The sum it saves is in the holding and in what comes later, and the page must say how it counts that.
- **The forecast leans on tonight's count,** which I had seen.
- Sequitur is greedy and can end with a poorer set of units than the best.

## 6. Why it must be so
- Which stretch is a unit is shown by its coming back, and by nothing earlier. So a listener that must fix its units earlier will often be wrong, and one that can fix them then need not be.
- To be able to, it must keep what it heard in a form that does not depend on its first guess. Notes are such a form, and names of units are not. **What must not be let go is the thing itself; what may be let go is every opinion about it.**

**Constants:** none new.

## Added 28 Dec 2026: FAILED, by the test I set
Research vectors built it as written and ran it once on the second twenty fresh tunes (28 Dec 02:03). It cut at 23 of 23 edges of returned lines and had the line whole in 10 of 10 tunes. **It lost 14.3 bits where the listener without it lost 13.0.** I had said that unless it lost at least 3 bits fewer, the idea had failed. My page's forecast of under 4 bits failed too.

**Why:** the formula let one or two notes alike count as a return, so it cut at 39% of the other gaps, and each needless cut is paid for. I saw this in the build and said so before the run. A stricter rule for what counts as a return is on IDEA_how_much_alike_is_enough. **It has not been tried here, and by the maintainer's ruling the garden paths are not to be mended further for now.** I do not ask for another run.
