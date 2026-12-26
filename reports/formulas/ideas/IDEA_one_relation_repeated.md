# IDEA: one relation, repeated (formulas window, 24 Dec 2026)

Third field: pitch itself. Second page. It follows IDEA_the_place and joins test songs' IDEA_one_note_or_two.

## 1. The source, and how much of it I read

- **The three-gap theorem** (conjectured by Steinhaus; first proved by Sós, Surányi and Świerczkowski in the late 1950s). I read the encyclopedia page on it, whole, through the fetch tool's account; that account said the page's mathematical symbols did not come through, so the statement in section 3 is written from the page's words and checked by my own arithmetic.
- **The encyclopedia page "Generated collection"** (short), whole, the same way.
- **Carey and Clampitt, "Aspects of well-formed scales" (1989), and Carey's dissertation (1998).** Not read: the abstract of the dissertation and search summaries only. The statement that the counts with two step sizes follow from the continued fraction of the relation is theirs. I have not read the proof; I counted the cases directly, for two relations, up to 60 notes.
- The made-up relation and every sum in section 4 are mine, done by hand and checked by a few lines of arithmetic.

## 2. The idea in three plain sentences

The cheapest frame a listener could hold is one made by repeating a single relation between two notes, because then the whole frame is one relation and a count, and every note has a place along a hidden line. A frame made that way has at most three sizes of step whatever the relation is, and exactly two only at certain counts fixed by arithmetic, so the frames that are "as even as can be without being even" are not designed: they are what repeating one relation gives of itself. And along the hidden line, moving the frame by one link changes exactly one note, so this is also the kind of frame a song can leave most cheaply and announce most slowly, and the two can be traded.

## 3. The mathematical object

The octave is a circle of length 1. Take one relation α (a fraction of the octave) and lay it off again and again from a starting note:

    the frame of d notes        F(d)  =  { 0, α, 2α, … , (d−1)α }   round the circle
    the hidden line             the order in which the notes were made:  0, 1, 2, … , d−1  links

- **Three sizes at most** (the three-gap theorem). For any α and any d, the steps between neighbouring notes of F(d) come in at most three sizes, and when there are three the largest is the sum of the other two.
- **Two sizes at certain counts only.** For each α there is a fixed list of counts d at which the steps come in exactly two sizes. At those counts every count of steps comes in two sizes, so the ruler of IDEA_the_place is sound, and the frame has no symmetry.
- **Moving the frame.** Shift it by j links. Then

      notes kept     d − j                     notes changed     j
      share of the old frame now held in vain          j / d
      notes heard, on the average, before the move shows       d / j      (if the song uses its notes evenly)

  and the two multiply to 1: **what a move saves in waste it pays in being slow to show.**
- **At a count with two step sizes, a move of one link changes one note, and by the smallest amount there is:** the difference between the two step sizes.

## 4. A made-up example, worked by hand

A made-up relation: α = 0.38 of the octave. The notes, in the order made: 0, 0.38, 0.76, 0.14, 0.52, 0.90, 0.28, 0.66, 0.04.

| Count d | The frame, in order of pitch | Steps | Sizes |
|---|---|---|---|
| 2 | 0, .38 | .38, .62 | **two** |
| 3 | 0, .38, .76 | .38, .38, .24 | **two** |
| 4 | 0, .14, .38, .76 | .14, .24, .38, .24 | three (.38 = .14 + .24) |
| 5 | 0, .14, .38, .52, .76 | .14, .24, .14, .24, .24 | **two** |
| 6 | 0, .14, .38, .52, .76, .90 | .14, .24, .14, .24, .14, .10 | three (.24 = .10 + .14) |
| 7 | 0, .14, .28, .38, .52, .76, .90 | .14, .14, .10, .14, .24, .14, .10 | three |
| 8 | 0, .14, .28, .38, .52, .66, .76, .90 | .14, .14, .10, .14, .14, .10, .14, .10 | **two** |
| 9 | 0, .04, .14, … | .04, .10, .14, … | three |

- **Two sizes at 2, 3, 5 and 8 notes** (and next at 13 and 21). Nobody chose those counts; 0.38 did.
- **The ruler at 5 notes.** One step is .14 or .24; two steps .38 or .48; three .52 or .62; four .76 or .86. Each count of steps comes in two sizes, a longer count is always a longer distance, and no shift of the frame lands on itself.
- **Moving the 5-note frame by one link.** The frame becomes .38, .76, .14, .52, .90. Four notes are kept. The note 0 is lost and .90 is gained: **one note, moved by .10,** which is .24 − .14. A fifth of the old frame is now held in vain, and on the average five notes pass before the changed one is heard.
- **Moving it by two links.** Three kept; 0 and .38 lost, .28 and .90 gained. Two fifths in vain; shown in two or three notes.
- **Moving it by four.** One note kept. Four fifths in vain; shown at almost any note.

**The same count made for another relation.** Test songs' IDEA_one_note_or_two gives the pair of notes that is cheapest for the ear to hold after the octave: 3 to 2, which is 0.585 of the octave. Counted directly up to 60 notes, that relation gives two step sizes at **2, 3, 5, 7, 12, 17, 29, 41 and 53 notes** and at no other count. This is arithmetic on one ratio. No song was consulted.

## 5. Why it must be so

- **A frame has to be held, and held cheaply.** A frame of d unrelated places costs d things to hold. A frame made of one relation costs the relation and a count. For a listener whose memory is paid for (IDEA_nothing_in_vain), the second is the only frame it can afford many of.
- **A frame has to be found.** In a frame made of one relation, that relation is the commonest thing in it: d − 1 of its pairs of notes are one link apart. A listener that has learned one pair has learned the rule for all of it.
- **The three sizes are mathematics.** They hold for every relation and every count, for any listener and any sounds laid round any circle.
- **The counts are arithmetic.** Given the relation, the counts with a sound ruler follow with nothing left to choose.
- **So only one thing is left to the ear: which relation.** That is test songs' ground, and where their account stops (a pair of notes) is where this one starts (a frame).

## 6. What it says that our present equations cannot say

- **Distance between keys.** Our present equations are told the key of each section. They have no measure of how far one key is from another, so a move of one link and a move of four are the same event to them. On the ledger they differ fourfold in what is left held in vain, and fourfold the other way in how soon the listener knows.
- **A choice the writer has that Q does not see.** A near move is cheap and slow to show; a far one is dear and plain at once. A song can pick, and can also show a near move sooner by sounding the one changed note early.
- **It gives BUILD_the_ledger its missing row for pitch.** Held: one relation and a count. Learned: the place (IDEA_the_place). Held in vain after a move: j/d of the frame. Each is a number that can be computed from the notes of any song once the listener is made to find its frame.
- **It leaves one thing honestly untold.** The frame gives every note a place and favours none of them. Which note a song rests on is not in the frame; the song has to teach it, and that is log₂ d bits to be learned from where the song stays and where it stops.
