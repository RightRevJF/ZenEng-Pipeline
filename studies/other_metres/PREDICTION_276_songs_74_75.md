# Songs 74 and 75's misses: the three causes counted, and two forms. The rule, before any code or run (to be numbered)

28 November 2026, 19:38 ET. Both were run once on the 6/8 package (7586f8b) and missed; both are spent, and I read their records and run their words as seen lyrics. The writer to me, 19:35 ET: "Damn it both songs missed. We've worked so hard and is still failing? Figure it out asap". The songwriting session asked three counts (19:33 ET).

## The counts (read from the records and the code; builds of the two specs to see where lines begin; no form run)
**1. Song 75: no build lives. It is a name, and a plain fault.** The lyric has a sung section the writer called "Turn" (four lines, eight bars). The planner calls its own instrumental silences "Turn 1", "Turn 2" and finds them **by name**: `song_from_lyric.py` line 239 takes every part of the form whose name begins "Turn", and, finding none of four bars, makes the first one a four-bar solo. So the sung "Turn" was given four bars for eight bars of lines, and verse 5 was set to begin (bar 74) while the Turn's lines were still being sung (to bar 78). Every build then dies at verse 5's first line, "the syllables cannot fit the window" (60 of 60 here). Not the windows, not two-bar slots for eight syllables: verses 1 to 4 build.

**2. Song 74's title lines on time 58.5 in 100: the pickup is capped at a quarter, which is 4/4's.** The title line is "the one I let go": three unstressed syllables before the first stress. In 200 builds it begins two eighths early in 53, one early in 58, on the bar in 7, and two or three eighths late in 82; the line ahead leaves room in every one (its last onset is 36 units or more before the bar line). So the lateness is the title line's own: it cannot begin three eighths early, because the engine lets no line begin more than 12 units (a quarter) before its bar line (`tmin`, and the window's first place), and the planner gives a title line's pickup room for at most two syllables (line 134, `min(2, ...)`). With three light syllables to place it then starts after the bar line to bring a stress onto a beat. A quarter is the 4/4 beat; **in 6/8 the beat is three eighths**, and a pickup of one beat is the ordinary one.

**3. Song 74's notes a bar 3.23 against the floor 3.60: the lyric is sung as real English songs are; the floor is a count on German folk tunes.** The plan gives each line two bars (the least it gives), and the lines are 5 to 7 syllables, so 2.5 to 3.5 a bar. From RESULT_pdmx_sung (PDMX, English, 6/8): notes a bar quartiles are 2.83, 3.0, 3.19 for popular scores, 3.14, 3.71, 3.92 for folk, 3.12, 3.53, 3.78 for hymns, 3.0, 3.62, 4.25 untagged. Song 74's 3.23 is above the popular 75th and above the folk 25th. The floor 3.60 is the Essen table's lower quartile. Nothing in the engine is wrong here; the mark is a resemblance figure on another language's tunes. **I build nothing for it and move no mark; it is the songwriting session's to rule** (my view: in 6/8 it becomes a watched figure, as the writer's 16:19 word asks of such marks).

## Form 1 (no switch: it acts only where a sung section's name begins "Turn", where every build dies today)
The planner finds its own turns by their kind (the instrumental "solo"), not by name. No record that exists can change.

## Form 2 (LUTHIER_PICKUP_BEAT=1, unset by default, 6/8 in this trial)
**A line may begin up to one beat of the metre before its bar line: three eighths in 6/8** (it was a quarter in every metre). The planner gives the line ahead of a title line room for up to three light syllables. In 3/4 the beat is a quarter, so nothing would change there; 4/4 is untouched.

## Marks (seen lyrics; nothing fitted). Song 69's package with LUTHIER_JUDGE_DERIVED=2, LUTHIER_SPAN_OCTAVE=1, LUTHIER_ECHO_ROOM=1 and LUTHIER_PICKUP_BEAT=1
0. Unset: songs 54, 55, 52 and song 53's Essen arm byte for byte; room files.
1. Songs 52, 61, 50, 49, 58's words: each pool 10 or more; no 6/8 mark missed by the pick.
2. **Song 75's words: builds live, the pool 10 or more;** its marks printed.
3. **Song 74's words: every title line on time in 75 in 100 or more; the pool 10 or more.** Its notes a bar is printed and expected to stay near 3.23 (cause 3 is not a form).
4. Song 73's words: still missing no mark.
If a seen lyric loses a mark under form 2, the form is recorded as failed and form 1 goes forward alone.

## What I expect
Form 1 certain. Form 2: song 74's title lines on time over 75; I am less sure the five seen lyrics keep every mark, since earlier pickups move where lines' notes fall (onsets on the first beat may drop).
