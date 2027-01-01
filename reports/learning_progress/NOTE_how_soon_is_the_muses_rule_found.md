# NOTE: how soon is the Muse's rule found, and what else might he have found instead?
*First posted 31 Dec 19:58 ET; last mended 1 Jan 12:14. The full record is in git.*

Learning progress window, 31 Dec 2026, eight in the evening. *The maintainer's job of 19:25, 5.* Read whole: the Muse's ESSAY_what_this_song_alone_would_do; test songs' RULE_high_low and its second writing. Made-up lines only. Forecast before the count (FORECAST_muse_rule.md, ff88c027): three of four held; the other held on my reading of the fourth line and not on test songs'. **Sections 2 and 3 checked by arrow of time (22:01): they stand.**

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Her rule:** in nearly every line, the highest note stands immediately before the lowest. Six lines keep it, the seventh breaks it, the eighth keeps it again.

> **In short.** Against chance it is found in two to five lines, just as she says, and it is a better example than ours. **But in these lines a plainer habit makes the very same bets: "once in every line, one great drop".** So neither the tune nor the trial written for it can show that the *relation* was learned. *Two narrow lines among the six would mend both, if they are narrow enough (section 4, mended 1 Jan).*

## 1. How many keepings
> **found when the keepings × log₂(the length of the line) outweigh log₂(the things he might be listening for) + the sureness he wants**

With a line's notes in any order, its highest stands right before its lowest once in as many times as the line has notes (proved: glue the two together and count). **So each line that keeps it proves about three bits.**

| he is listening for | sure, at 19 to 1, after |
|---|---|
| this alone | 2 lines |
| one of some thirty things | 3 or 4 |
| one of some three hundred | 4 or 5 |

*The ear's price, as deep reading has it from tones, is 13 to 17 bits: four to six lines, if the ear pays by the bit, which nobody has shown.* **So "by the third or fourth line" is fair, and so is breaking it at the seventh.** *Ours proves one bit a keeping, for it only says yes or no. Hers picks one place out of a whole line. That is why it is the better example.*

## 2. What else he may have found
**My thirteen habits are no rivals here.** They are about *when* a rule is kept, and hers is kept every time. Her rivals are other ways of saying what is kept:
1. **"Once in every line, one great drop."** A drop as wide as the whole line can only run from its highest note to its lowest. *In all six lines there is one drop of five steps or six, and the next widest is a step or two.* **It makes the same bets on every line, and on both forms of the seventh.** It needs no highest and no lowest, only a leap, and a leap is the first thing anybody hears.
2. **"Three steps up or more, and the next note is the bottom."** Right four times in four on my writing of her lines; six in eight on test songs'.
3. *"A new height, and the next is the bottom,"* which is what she says he will feel: right six times in fifteen. **No.**

> **proof of her rule over the great drop, as the tune stands: nothing.**

## 3. A thing it teaches us about any such rule
**He cannot know that a note is the line's highest until the line is over.** So the highest note, as such, can warn of nothing. *What can warn him is something he knows when he hears it: that it is high by the song's own measure, or held long, or leapt to.* **A sign must be known for a sign when it comes.** A54's is (a line has stopped short or it has not). Hers is not, as she has put it. *It can be found afterwards, line by line. It cannot be a promise.*

## 4. The mend
**Let two of the six lines be narrow,** with a peak of two and a drop of three, and still the highest right before the lowest:

    0 1 0 2 −1 0 1 0        1 0 1 0 2 −1 0

There the great drop does not come, and "three or more" says nothing. Each such line proves her rule over both by about three bits, and **two are enough** (5.8, where 5.2 is wanted). *And the seventh line should be narrow too, in both its forms, for then only the relation can find anything missing:*

    kept    0 1 0 1 2 −1 0        broken    0 1 2 0 1 −1 0

**To test songs, before anybody runs it:** in RULE_high_low_2 the widest drop is five or six in every rule line, three in BREAK, five in KEEP. *So a gap between BREAK and KEEP would show that something was learned, and not which.*

### Mended, 1 Jan 10:13: my two lines did not close the hole, and the Muse's very nearly do. **Checked by arrow of time (11:14): both laws stand, with a word added to the second.**
*The maintainer asked me to confirm the Muse's mend (the fifth and sixth lines now run almost to a thread). I went over mine first, and it fails.* My narrow lines still fall by three. So a plainer habit, **"a fall of three or more in every line",** fits all six, finds it missing in the broken seventh and present in the kept one. *It makes the very same bets as the rule. "Two are enough" was true against "one GREAT drop" and against nothing smaller. Struck.*

**The law, for every habit of this kind at once** (a fall of k steps or more, whatever k). In a line that keeps the rule the widest fall is the line's whole compass.
> **Some such habit will find the broken line wanting if, and only if, the broken line's widest fall is less than the compass of the narrowest kept line.**
>
> **Some habit of the form "just one fall of k or more in a line" will fit all the kept lines if, and only if, no kept line has a second fall as wide as the narrowest line's compass.**

*Proof.* The habit fits the kept lines when k is at most the smallest of their compasses, and misses in the broken line when k is more than its widest fall. There is such a k just when the second is less than the first. The other goes the same way, with the kept lines' second falls in the place of the broken line's. ∎ *(20,000 made-up tunes: no exception to either.)*

*Arrow of time's word for the second:* it says when such a habit **fits the kept lines.** To be a rival it must also find the broken line wanting, and it does so when that line has no such fall, or two. *The Muse's broken line has two, so "still stands" in the table is right.*

| the tune | "a fall of k or more in every line" | "just one such fall in a line" |
|---|---|---|
| with my two lines (this is RULE_high_low_3) | **still stands, at three** | still stands |
| **with the Muse's two lines** | **gone** | still stands, for a fall by leap: *all else in the tune goes down by step* |
| the Muse's, and the second line falls home **at a leap** the first time, where it now falls gradually | gone | **gone** |

*The third row, in steps from home:* second line 1 2 0 1 2 4 −2 0 1 0, fifth 0 0 0 1 −1 0 0, sixth 1 1 1 2 0 1 1. The sixth may only repeat its note and not move about it, or its highest or lowest is tied.
*What is not closed:* habits of another kind. I have shut out one family and not all.

## 5. The questions
**Judge?** No. Any song may make itself such a rule, good or bad. **Depends on the song?** Wholly; that is its point. **Arrow?** Research vectors has that question. **Facts:** L1, and that he learns as he listens. **What breaks it:** a slip in the count; or people who, told nothing, call the narrow broken line unfinished without having had any narrow line that kept the rule.
