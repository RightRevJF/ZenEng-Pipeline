# Can she still say it? How to find where a song turns

> **DROPPED, 18:23, by the maintainer's standard of 18:40: no formula on the notes.** *It is a rule for reading words, and it was never handed on.* What could be put as a formula on the notes, *answer it where it stood,* is **A_TUNE_POINTS_ONCE.md.**

*Arrow of time, 1 January 2027, 17:26 ET. My third idea. **Never handed on. Unchecked.** Made-up words and notes only; no song opened. Scripts: can_she_still_say_it.py and _2.py; forecasts first, in two rounds: **three of seven held, four failed.***

**Read for this, through a reader and not word for word.** *Whole:* Rapp and Kendeou 2007 (when do readers give up what they believed of somebody? 184 readers); O'Brien, Cook and Guéraud 2010 (does what is out of date still trouble them? 96 readers); and for the question itself, the five in READING_where_a_song_turns. *Would not open:* Zadbood and others 2022, on a film whose end changes all that went before.

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *What this is toward:* a tune can serve the turn of a song only if the turn can be found.

> **The idea.** A story goes on by ending its lines one at a time. **It turns where one line ends many at once.** To find the place, do not ask where it is strongest. Ask of each line that went before: *if she sang that again right here, would it mean what it meant?* **And let the line that unsays be sung to the tune of the line it unsays.**

## 1. The rule
Take a line, and go down the song from it. It **stands** as long as it could be sung again and mean the same. It **ends** at the first line after which it could not, and never can again.
> ## the turn = the line at which the most lines end
> **In plain words: the turn is the line that takes the most back.** *If no line ends at least three, the song does not turn.*

*A refrain is counted each time it has come.* **Each line can end only once,** so all the endings together are never more than the lines there are. ∎ *A song that takes back a great deal in one place has little left to take back anywhere else.*

## 2. An example
Made up:

| | | after line 7, would it mean what it meant? |
|---|---|---|
| 1 | *I set the table for us two.* | **no** |
| 2 | *I left the lamp lit in the hall.* | **no** |
| 3 | *You're late again, I told the clock.* | **no** |
| 4 | *There's snow along the garden wall.* | yes |
| 5 | *I've kept your supper by the fire.* | **no** |
| 6 | *I know your step upon the stair.* | **no** |
| 7 | *Ten winters since they brought your coat.* | |
| 8 | *I set the table for us two.* | |

Lines 2 to 6 end nothing. Line 7 ends five of six. **That is the turn.** Line 8 is line 1 again, and another line.
*A song that only goes on:* "We went up by the mill road. We crossed over at the stones. We were home before the rain." Every line can be told again at the end and mean the same. **The rule says: it does not turn.**

## 3. Is that a rule, or is it taste?
**Both, and now we can say where the taste sits.** Counting words will not find it. Somebody who understands them must answer, and may answer wrongly. But he answers many small questions and not one large one. I made songs of twelve lines and gave two readers one mistake in every ten answers, each his own:

| the turning line ends | both name the same line |
|---|---|
| five lines or more | **84 times in 100** |
| three or four | 35 |
| two or fewer | 2 |

A song that only goes on is rightly said not to turn 87 times in 100.
> **A great turn can be found by a rule. A small one cannot, by this one.**

*I had hoped for more. My first forecast was that small mistakes wash out, and they do not wash out enough. The questions hold the answer better than my simple rule gets it out: a reader who could weigh all his answers together would be right 85 times in 100, where my rule is right 55. So there is room for a better rule on the same questions.*

## 4. What it would change in a song
**For the words:**
1. **Let one line take back many,** and not many lines one each.
2. **Say how, and not only that.** Told only that they had been wrong about somebody, readers left to themselves went on much as before. Told *why,* they gave the old belief up. *(Three trials; the effect is not firm from story to story.)* "You are not coming home" is the weaker line. "Ten winters since they brought your coat" says how.

**For the tune:**

3. > ## answer it where it stood
   > **The line that unsays is sung to the tune of the line it unsays most.** In the example, line 7 unsays line 3: *late again.* Give them one tune:
   > *You're late again, I told the clock* — 5 5 6 5 3 4 3 2
   > *Ten winters since they brought your coat* — 5 5 6 5 3 4 3 2

   No word says which of the six lines is being answered. **The tune does, and for nothing.** And where verse two has the tune of verse one, it comes of itself, *if the writer puts the answer in the same place in its verse.* Put there without thinking, in a verse of four lines, it falls right one time in four.
4. **The lines that end are the ones that will be heard two ways ever after** (IDEA_two_ways_at_once). So they want a tune that fits both meanings. The line about the snow needs only one. *And what is unsaid is not gone: readers told that a tree had been cut down were still slowed by having read that it would not be.*

*In the engine:* which line's tune comes back inside a verse is settled by place and by lot, and not by what the lines say (rule 818; my MAP). `turns_at` is the writer's own word, and may be none or several. **This is a way for him to look at his own answer, if he wants one. It is never a gate.**

## 5. The usual questions
**Arrow:** yes, and it is the plainest we have had: turn the example about and line 7 comes first, and ends nothing. **Middle:** no. It judges nothing; many a great song does not turn. **A sum of U and H?** No: it is not about the notes. **Loop, round, noise:** none of them turns. **Does it hang on the song?** On its words, wholly. **Facts:** to find the turn, none of the six, only somebody who knows the language. For *answer it where it stood,* L1: a part heard again is the same part. *And one that we do not hold: that a tune brings back the words it came with.* I name it and do not ask for it; deep reading is reading there.

## 6. Against it
1. **Mistakes are not each on their own.** Whoever takes line 7 for a dream gets five answers wrong at one stroke. *There taste comes in whole, and my count says nothing of it.* **This is where I would strike.**
2. **The smallest turn may be the finest.** One word changed in the last refrain ends one line. If the refrain has come three times the rule sees it, and otherwise not.
3. *Most lines ended* leans to late lines, which have more behind them. *The greatest share of what still stood* leans to early ones. I forecast that the first would do better, and with readers who make no mistakes it did worse: 77 against 85.
4. Songs told as they happen, "I am on the road, I am at the door", end a line at every step. The rule bears that, for they end one at a time.
5. That a turn which takes back much is liked for it, nobody has shown. Nor that *answer it where it stood* is heard.

## 7. The sentence that could be false
> **In kept songs that tell a story in verses, the line that takes the most back stands in the same place in its verse as the line it takes back most, oftener than one time in so many as the verse has lines.**

*It can be looked for in the words alone, and nobody need listen. By another window, by a rule written first, and only if the maintainer wants it.*
