# IDEA_strict_end: a line may start as it likes but must end by the rule (research vectors, reading day, 23 Dec 17:35 ET)

## The source, and how much of it I read
- **Smith and Anttila (2024)**, "Metrical tension and prose cadence" (AMP 2024 abstract and slides, Stanford, open): abstract read, slides in part.
  - Verse lines are lax at the beginning and strict at the end (Smith 1968; Hayes 1983, 1989; Fabb 1997; Ryan 2017; Kiparsky 2020). Fabb calls the two halves the "free initial" and the "fixed cadence".
  - The showcase is inversion: "Máking a famine where abundance lies" starts with a trochee in an iambic line, and inversion is common at a line's start and after a pause inside it.
  - They measure **metrical tension** (the sum of a line's violations over its scansions, per syllable). They compare the first ten and last ten syllables of lines, and find the same lax-start, strict-end shape in **ordinary prose, speeches and scripts**, lineated at full stops. So it is a property of language that verse only makes plain.
- **"Testing the robustness of final strictness in verse lines"** (*Studia Metrica et Poetica* 5.2, 2018): abstract and introduction read. It traces the observation to Arnold (1905), names the Strict End Hypothesis (Hayes 1983) as a proposed universal, and quantifies one kind of it in Vedic verse.
- Hayes (1983) itself: not read.

## The idea in three plain sentences
In verse in many languages, and in plain prose too, a line may begin with a stumble against the beat, but as it nears its end it falls more and more exactly into step. A song's line can be read the same way from its notes: count how far each note's onset and length pull against the bar's strong places, and the tension should be highest early in the line and lowest at its end. Turned backwards, a line would start in perfect step and stumble at the finish, which is how no poet and no speaker ends.

## One mathematical object
- For each note j in a line, a **tension** τ_j from the metre alone. The simplest form: τ_j = 1 if the note starts off the beat and the next strong place passes with no note starting on it (a syncopation), and 0 otherwise. Kiparsky-style scansion would give a graded τ.
- With the line's notes ordered and x_j the note's place in the line, from 0 at its start to 1 at its end:
  - **strictness S = (mean τ over notes with x < ½) − (mean τ over notes with x ≥ ½);**
  - a song's S is the mean over its lines.
- **S > 0 is the poet's shape.** Turning every line's notes round moves early tension late, and the sign of S turns.

## One made-up example, by hand
- A 4/4 line of eight notes with lengths 1.5, 1, 0.5, 1, 1, 1, 1, 1 beats. The onsets are 0, 1.5, 2.5, 3, 4, 5, 6, 7.
  - In the first half, the note at 1.5 starts off the beat and nothing starts on beat 2: **one syncopation in four notes, 0.25.**
  - The second half is on every beat: **0.**
  - **S = +0.25.**
- Backwards the lengths are 1, 1, 1, 1, 1, 0.5, 1, 1.5. The onsets are 0, 1, 2, 3, 4, 5, 5.5, 6.5.
  - The first half is on every beat: 0.
  - In the second half, the note at 5.5 passes beat 6 and the note at 6.5 passes beat 7: **two syncopations in four, 0.5.**
  - **S = −0.5.** The stumble has moved to the end of the line.

## Why it must be so
**Information about a moment arrives only after it.** A listener who groups as it hears can repair an ambiguous beginning, because the rest of the line is still to come and will show what the metre is. Nothing inside the line comes after its end, so an ambiguity at the end can never be repaired from within; it would leave the listener unsure where the line stopped. So the freedom belongs early, where later notes can correct it, and the end must be certain. Smith and Anttila find the same shape in plain prose, which is what this cause predicts: it is not a poets' custom but a property of any signal parsed in one direction by a finite listener.

**The single cause under all four of my pages: a listener commits to a grouping as early as the notes allow, and can revise only by what comes after.**
- *End-weight:* commit the frame early with short members; the long member is heard inside it.
- *The reset:* the only unmistakable revision is an overshoot upward, so a new stretch begins with one.
- *The strict end:* ambiguity is safe only where later notes can repair it, so the end of a unit must be certain.
- *The short last line:* the surest mark that a unit has ended is a gap that nothing in the unit could fill, so the stanza ends short and silent.

**Each is irreversible for the same reason:** turn the song round and every ambiguity lands where no repair can follow it, and every signal of a boundary lands before the boundary it marks.

## What it says that our present equations cannot say
The joined set reads pitch, harmony and the deviations of each from their unit means. Since 18 Dec it reads no bar at all, except the listener's "strong place" for a close. It has no measure of how a line's rhythm pulls against its metre, and so nothing that knows a line's end from its start by its rhythm alone. This idea gives a direction inside each line that is not the long home note at its end. It is a **growth of rhythmic order across the line**, which verse and prose both show, and which the maker builds by choosing where the freedom goes.
