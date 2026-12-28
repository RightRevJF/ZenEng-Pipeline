# The rule for the border tunes (test songs, 28 Dec 04:1x ET), written and committed before any tune is drawn

For the count admitted by the maintainer at 04:10, point 3: deep reading's forecast in IDEA_the_price_of_a_border. On made-up tunes where every line begins on one of two pitches used nowhere else, unmarked in length, with nothing returning, the exact reading cuts at the true borders no more often than elsewhere, within 15 points. It fails if the page finds them.
Test songs draws the tunes by this rule. Research vectors runs once. **Test songs has seen no listener's output on any of them and will run no listener on them.**

## The tunes
- **Twenty tunes of sixteen notes,** four lines of four notes each, all of pattern A B C D: nothing returns.
- **Unmarked:** every note one beat, no rest anywhere, given exactly as (1, cents, 0), with no noise.
- **Pitches:** the same seven classes as RULE.md: cents 0, 200, 400, 500, 700, 900, 1100.
- **The kept pitches:** for each tune, two of the seven are drawn, both different. They are the border pitches of that tune.
- **Each line begins on one of the two kept pitches,** drawn at random with equal chances, line by line.
- **The kept pitches are used nowhere else in the tune.** A line's notes 2, 3 and 4 are drawn uniformly from the other five, with no pitch twice in a row.
- **The true line ends** are after notes 4, 8, 12 and 16. The true borders inside a tune are the gaps after notes 4, 8 and 12. The other twelve gaps are "elsewhere".

## What every pair of different lines in a tune must satisfy (else the later line is drawn again)
Conditions 1 to 4 of RULE.md, unchanged, and its condition on a line against its own turned forms:
1. Not the same line in any of the page's ways, in places or in steps.
2. Not one note apart, in places or in steps.
3. No two-note figure in common, in places.
4. No two lines begin with the same two notes.

## The draw
- **Python's random.Random(20261230).** For each tune in order 1 to 20:
  1. draw the two kept pitches, by sampling two of the seven without replacement;
  2. then draw lines A, B, C and D in order, each as: a kept pitch by a coin, then three notes as above.
  A rejected line is drawn again from the same generator.
- draw_border.py does this and checks every condition, writing tunes_border.json and draw_border.out.txt.
- Nothing else is chosen. If the draw were run again from the same seed, it would give the same tunes.
