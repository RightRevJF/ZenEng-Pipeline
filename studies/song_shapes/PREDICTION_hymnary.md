# Song shapes, test 2 (Hymnary): do hymn tunes with arched openings get taken up by more hymnals? The rule, written before the data exists

28 November 2026, branch `song-shapes`. Written and committed before the Hymnary file has been seen by anyone in this project, so nothing here can be tuned to it. It tests the one lead from test 1 (`RESULT.md`): arched phrases. That test passed on its test half (p .0041) but not its confirm half (p .090), and so was recorded as a miss.

## Data

- **The full tune list from hymnary.org/tunes**, exported by the writer with the site's own "Export as CSV" link. No term found on the site forbids this. A request for permission has been sent to the site's director. If Hymnary declines, the file is deleted and this test's results are set aside. The file stays outside the repository.
- **Columns read:** Id, Incipit, Meter, Tune Key, Total Instances, Tune Is Public Domain (matched by name, case ignored). If any is missing, the script stops and says so; nothing is guessed.
- **Tunes used:** an incipit with 10 or more scale-degree digits, and Total Instances of 1 or more.

## From incipit to pitches

The incipit is a string of scale degrees (1 to 7), with no rhythm and no octave. Each digit is read; any sharp or flat sign beside a digit is ignored. Octave: the first note sits at its degree; each later note is placed in the octave that makes its step from the note before as small as possible. Degrees become semitones on the major scale (0 2 4 5 7 9 11), or on the natural minor scale when the Tune Key says minor.

## The deciding test

- **Arched opening:** the pitches resampled to 50 points, DCT-II, archedness = −(second coefficient) / 50. This is test 1's S5, applied to the incipit as one span.
- **Predicted: higher archedness, more Total Instances.**
- **Model:** least squares of log(Total Instances) on standardised archedness. Held: the number of incipit notes; meter class (the 30 commonest meters, the rest pooled); mode (major, minor, other or unknown, from Tune Key); public domain (yes, no or unknown). HC3 standard errors.
- **Split:** a tune's half is `int(md5(Id), 16) % 2`. Half 0 tests, half 1 confirms.
- **One deciding test, so the pass level is .05 one-sided.** It **holds** when its power is one half or more, the test half gives p under .05 in the predicted direction, and the confirm half has the same sign with p under .05. Power is reckoned before the join from the halves' sizes, for a partial correlation of 0.05.
- **Missed** otherwise. **Missed, the other way** if the test half gives p under .05 in the opposite direction.

## Reported, deciding nothing

- **The same model on test 1's other shape measures that an incipit allows:** the late peak (the first highest note between 0.5 and 0.85 of the incipit), the position of the highest note, range, and the share of leaps larger than a third.
- **The same deciding model with "taken up more than once"** (Total Instances 2 or more against 1), by logistic regression.
- **The size of the effect against the controls:** the incremental R² of archedness over the controls.

## Known weaknesses, stated now

- **An incipit is only the opening** (15 or 20 notes), with no rhythm and a guessed octave. Arches across a whole stanza can't be seen.
- **Total Instances counts text-and-tune pairings across hymnals.** It rewards old tunes and common meters, which carry more texts. Meter is held. Age is held only roughly, through the public-domain flag, since the list carries no tune date.
- **One tune may appear under several names,** which splits its count.
- **Hymn tunes were chosen by editors, not passed on by ear** as folk tunes were. A shape that helps a tune spread by singing may matter less to an editor.
