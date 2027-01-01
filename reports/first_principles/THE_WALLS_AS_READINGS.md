# The walls as readings: what each would count on a finished tune

*First principles, 1 January 2027, 09:08 ET. Ordered by the maintainer at 08:20 (II), for a plan that goes to the writer before any line of the engine changes. I hold the pen; **codes has not yet mended it and judging research has not yet read it.** Made-up tunes only. No song opened. The counts are written out in wall_readings.py and wall_readings_2.py, forecasts pushed first.*

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

> **In short.** Of walls 3 to 10, **four can be a notice** (5, 6, 8, and 9 in part). **Three can only be a figure, with no good side and bad side** (3, 7, 10): on tunes drawn at random they go off so often that going off means nothing. **One is left out** (4). *A thing to notice and not to demand. None is a score, and they are never to be added up.*

**What every reading needs first:** where the lines begin and end (from the words), and which singings are the same line (the same notes). If that is marked wrongly, all of them are wrong.

## The four that can be a notice
**5. Two lines one slip apart.** *Lines not the same, of equal length, that differ at one place by one step of the scale.*
- Notice: any such pair, if the place is **not the last note.** At the last note it is an open and a shut ending, which is a thing done on purpose; give that as a separate figure.
- It matters only for a song handed on by ear. *It speaks against a small change made on purpose, too. So: notice, and let it stand.*

**6. The far return before the near one.** Let a line's waits be g(1), g(2) … in order, and s(j) what the line weighs to him after its j-th singing, which never grows (L2).
> ## carried = the sum, over all lines and waits, of g(j) × s(j)
> **In plain words: how much he has to keep in mind, and for how long, while lines he knows are away.**
- Notice: there is some way of learning for which the song carries more this way round than backwards. *Nothing need be known of how fast he learns: the count asks about all ways at once.*
- Of the fifteen plans of four lines **it notices one, A B A A.** Of the 4,140 of eight lines it leaves 2,779 alone (codes' figure, met again). *For one who must hold the line; not a matter of liking.*

**8. The line that all are to sing.** Needs to be told who sings, which is asked at the start and is not in the notes.
- Notice (a): a line all sing that has not been sung to them first. *This goes off on every song that opens with its chorus, and many do. So: notice, and let it stand.*
- Notice (b): notes, in what all sing, outside the room that all the voices share. *Only if the voices are given. Otherwise say nothing.*
- Figure only: how much is new in each line sung once (see 7). The wall says "no more than he can take in at one hearing", **and nobody knows that number.** *Set against the other lines instead, it goes off on nearly every song whose first line never returns while another does, because a first line is always all new. Struck as a notice.*

**9. The odd note that does not come back.** *Notes outside the scale, in a line that returns, that are not at their place every time.*
- Notice: any. **This is a part of the wall only.** What is odd inside the scale hangs on what listeners are used to, and that is not in the notes. *Left out, and said.*

## The three that can only be a figure
| wall | the figure | on tunes drawn at random |
|---|---|---|
| **3, the boldest line brought back** | where the line sung oftenest stands among the lines, plainest first: by its average move, and by its width | it is the boldest by both in **32 of 100** songs of two lines, about 15 of 100 with three |
| **7, the richer line after the plain one it is made of** | for each line when first sung: the fewest pieces it can be cut into, each a single note or a stretch already heard; and how often its source had been sung | a longer line turns up early, holding three notes of another **by accident,** in up to 57 of 100, by plan |
| **10, notes of rest on the strong beats** | the share of notes 1, 3 and 5 on the strong beats, less their share elsewhere | below nought in **half** |

*For 7, "three notes" is a number I chose by hand, which is another reason it is no notice. And nobody has shown that people want it. For 10, the engine has a near cousin (DOWNBEAT_FIT, by the chord) and its own warning that higher is not better. Pressed, it writes a bugle call.*

## Left out
**4, the hidden rule kept only between the lines.** The rule has to be named before the tune is looked at. A count that goes looking for one in a finished tune will always find some. *It stays as advice to whoever writes an engine, and not as a reading.*

## Does it push every song toward A A B A? My own answer, before judging research's
1. **The four notices do not.** By plan alone they speak against one plan of the fifteen, and a song that opens with everyone singing.
2. **All seven together, if someone made notices of them, would lean; not to A A B A but to the loop and to A A B B.** Nothing at all goes off in 52 of 100 random songs on either of those, in 43 on A B A B and 35 on A A B A. *So added up they would do what every sum does. That is the reason never to add them.*
3. **A song that sets off none of them is not good for that.** One line sung over and over sets off none. *These readings keep out slips. They do not find the great.*

**Forecasts:** my first said 6 would leave 2,779 alone and it left 2,603, because I had judged each line by itself and not the whole song; judged whole, 2,779. The rest held.
