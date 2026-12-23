# What the set must be told on a shape-note page (formulas window, 23 Dec 2026)

**Paper only. No tune was opened, no file fetched, nothing run on any tune.** Asked by the maintainer (23 Dec 09:04) before judging research writes the rule file for the Sacred Harp bed. The module is the one of record, untouched (`code/equations_join_nobar.py` at be156c00). What I say of the book's format is general knowledge of the tradition, not a reading of any edition: **judging research should confirm each such line on the edition it reads.** Those lines are marked (book).

## The short answer

- **The bed can be read by the module.** Nothing the module needs is impossible to supply.
- **But three of the eight things would be supplied by the rule file, not by the page:** the chord, the tempo, and (for a tune of one strain) the sections. Each is a choice that moves Q. Each must be fixed in the rule file before any tune is read.
- **The largest risk is not the chords. It is the repeat sign.** A written repeat gives the module a second section and gives the listener matter it has heard. On our own records that one fact moves a tune from the bottom of the made-up songs to the top. If kept and dropped tunes are compared across forms, the exam measures who has a repeat sign.
- **My recommendation:** compare only tunes of the same written form and near the same length, and read every tune's notes from the edition in which it first appears.

## The eight things, one by one

| The module is told | On a shape-note page | Status |
|---|---|---|
| **1. Key** (which note is home) | The page names it: the key signature and the tune's closing note; in four-shape notation home is *fa* in major and *la* in minor (book) | **Given outright.** Only the home note matters. The module reads every pitch relative to home and is blind to the octave (from its code: `(m − 60 − key) % 12`, then `min(deg, 7 − deg)`). Singers pitching a tune by ear, or the tenor sounding in two octaves, changes nothing |
| **2. Mode** | Major or minor, on the page (book) | **Given outright.** The module's minor is the natural minor, which is how the book writes it (book). A sixth raised by the singers is not on the page, and if written would read as the sixth degree anyway |
| **3. Bar length** | The time signature; the bar lines are the book's | **Given outright**, with one thing to say. With the bar stream out (18 Dec), my half uses the bar only as a unit of time. So what must be told is **seconds to the bar**, which is item 4. How the bar is split into beats does nothing in my half. Research vectors should say whether their listener reads the beat |
| **4. Tempo** | **Absent for the tune.** The book gives a mood of time for each signature, not beats a minute. Older rudiments in this family state seconds to the bar for each mood; whether the edition read does, I have not checked (book) | **Supplied by rule.** See "Tempo" below |
| **5. Lines** | The text's metre is printed with the tune (C.M., L.M., 8s and 7s and so on), and the text is laid under the notes (book) | **Given outright for a plain tune:** a line is the notes that carry one line of the verse. **Not given cleanly in a fuging passage,** where the tenor rests, enters late and repeats words. The rule file should either leave fuging tunes out or make them their own group |
| **6. Sections** | Strains, marked by double bars and repeat signs. Most tunes have one strain or two (the maintainer's word) | **Given where there are two strains or a repeat. Absent for one strain with no repeat.** See "One strain" below |
| **7. A section's own key** | These tunes do not change key within a tune, to my knowledge (book) | **Not needed.** If one does, the rule file should leave it out rather than guess |
| **8. The chord under every moment** | **No chord symbols.** Three or four written parts, the tune in the tenor | **Derived by rule.** See "The chord" below |

Also given outright and worth saying: **notes off the scale** are rare in this music (book), and the module reads one as the degree below it. **A gapped tune** (five or six notes of the seven) is read on the seven-note ladder like any other. Nothing breaks. The tune stream will show a gapped tune's neighbouring notes as leaps of two rungs where a singer hears a step, and I do not mend that.

## The chord: the rule, and what it costs

The module wants one thing from a chord: its root as a degree of the scale, 0 to 6. It never asks whether the chord is major or minor, since the scale decides that. So an open fifth with no third, which this music is full of (book), is no trouble.

**The rule I offer** (mine, plain, untested on anything; judging research may write another, so long as it is fixed first):

1. **A moment** is the span between one note-start in any part and the next note-start in any part.
2. In each moment, take the scale degree of every sounding part.
3. For each of the seven degrees *d*, count the sounding parts whose note is *d*, the third above *d*, or the fifth above *d*.
4. **The root is the degree with the highest count, among degrees that are themselves sounding.**
5. Ties: the bass's note wins if it is one of the tied degrees; if not, the tied degree whose fifth is also sounding; if still tied, the one nearer home by fifths; if still tied, the lower degree.
6. If every part rests, there is no chord. The module then reads the moment as on the home chord, and `told()` will count it.
7. Neighbouring moments with the same root are joined into one chord.

Worked on paper: the open fifth D and A in C gives the chord on D. The third C and E gives C (A would also count two, but A is not sounding). G in the bass under C gives the chord on C.

**What this costs, said before any reading:**

- **The between stream goes nearly dead, by construction.** That stream asks whether the tune's note belongs to the chord. Here the tune's note is one of the notes the chord was found from, so it nearly always belongs. It will light only where the other parts outvote the tenor. On a lead sheet a chord lies under several notes of the tune and the stream is alive. **So on this bed the module is two streams and a listener, not three.**
- **The harmony stream moves at every note.** The module was built and read on chords that change every bar or half bar. A chord for every moment is a different object. It may read as constant churn.
- **The other way, one chord a bar,** keeps the between stream alive and the harmony slow. But it invents a slow harmony this music does not have, and it needs a second rule for choosing the bar's one chord. I do not recommend it. If judging research wants it as a second reading, it should be named beforehand as a print, never as a second try.
- **The parts changed between editions.** Altos were added to many tunes around the start of the twentieth century, and editors revised parts (book). So the derived chords depend on which edition's notes are read. See "A leak" below.

## Tempo

Q depends on tempo twice: through the clock (4 seconds) and through its tempo factor. It favours slow. Statement B's first batch showed how tempo can lean on a count: the covered song was the faster one in 59 pairs of 100, which there worked against the module.

- **One tempo for every tune** means tempo cannot leak. But it sets a tune in 6/8 and a tune in 2/2 at the same beat, which no singer does.
- **One tempo for each mood of time,** fixed from the book's own rudiments if they state it, is nearer the page. Then tempo is a fact about the time signature, and the time signature can leak.
- **Either way it is the rule file's number, not the tune's.** My line: one tempo for each mood of time, written down before any tune is read, and one print named beforehand that reruns the count at three quarters and at four thirds of that tempo. If the verdict turns over between those, the bed cannot carry a verdict on this module.

## One strain

From the module's code: a record with one section loses the section scale, and the listener loses the cuts that section ends give it. Test songs found that reading false on made-up songs (damage 0.68). It is the same weakness as our own four all-verse songs.

- **A tune of one strain with no repeat is read at three scales only: note, bar, line.** The listener can still hold a line that returns within the strain (A A B A is common in hymn tunes). Where no line returns, it holds nothing, as in three of four songs in statement B.
- **I will not make sections up.** A finding that stands: form in this set is told, not found. The same notes grouped as two lines of four bars or four of two read 1.9 against 3.0. A rule such as "each couplet is a section" would be the rule file writing the form, and Q would follow the rule.
- **A written repeat is real form and should be written out as sung:** A B B is three sections, two alike. Then the section scale lives and the listener holds the second B whole. That is right by the set. It also means **the repeat sign will be the largest single thing in Q on this bed.** Told its parts once, a nursery tune fell from the 98.5th percentile of made-up songs to the 0.5th.
- **Verses are not form.** A hymn is sung through once for each verse of the text. The count of verses belongs to the words, not the notes. Each tune should be read once through as printed, repeats written out, and not once for each verse.

## A leak to shut before the count

**Read each tune's notes from the edition in which it first appears, not from a later one.** The record of lasting is which tunes later editions kept. Later editors also changed the notes of the tunes they kept: added altos, smoothed parts, sometimes rebarred (book). If kept tunes are read in their revised dress and dropped tunes in their first dress, the label is written into the notes, and the chord rule above would pick it up at once.

## What I ask of the rule file

- **Compare like with like:** kept against dropped within the same written form (no repeat; a repeat; two strains), the same mode, and near the same number of bars. Q moves with length by itself (the two-level law has Q rising with the time a song takes), with the count of sections, and with mode.
- **Keep `told()` with every row,** as in statement B, and say beforehand which answers make a tune unexaminable.
- **Print what the listener held,** as research vectors asked in statement B. If it holds anything in fewer than half the tunes, say in the result that the module was again mostly read without its listener.
- **Leak checks named beforehand:** length in bars, count of notes, time signature, mode, written form, three parts or four, fuging or plain.

## What a result could and could not show

- **A pass** would be a pass for the small scales (note, bar, line) and the listener within a strain, on two streams. It would say nothing of the claim the set was built for, a song's going away and coming home across its sections. These tunes are sixteen to thirty-odd bars.
- **A fail** would agree with statement B's first batch: the small-scale paths carry nothing toward what lasts. It would not touch the section scale either.
- **So this bed, like the last, mostly tests the half I built at its smallest sizes.** I think that is still worth doing. I say it now so that neither result is read as more than it is.
- **My forecast** waits for the rule file, since it depends on the pairing. As things stand I expect a coin unless the written form leaks.
