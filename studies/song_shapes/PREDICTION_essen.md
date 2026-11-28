# Song shapes, test 3 (German folk songs): do songs with arched phrases survive in more versions? The rule, written before any outcome is joined

28 November 2026, branch `song-shapes`. Written and committed before any song's number of versions is joined to its shape. A fresh, independent check of test 1's one lead: arched phrases passed its test half (p .0041) but not its confirm half (p .090). This test uses a different country, different collectors and a different encoding.

## Data

- **The German-language Essen collections inside music21:**
  - altdeu: old German songbooks;
  - ballad: German-language ballads, including Lorraine, Gottschee and Transylvanian variants;
  - boehme, erk, fink, zuccal: the 19th-century compendia;
  - dva, kinder, lot, lux, variant0, folkHaydn.

  Licence: the Essen data's legal status is "unclear"; music21 carries it by permission for non-commercial use. This is non-commercial research. Parsed by this study's own reader (`measures_essen.py`). One ABC body line is one phrase, as in the Essen encodings. Accidentals carry to the end of the bar.
- **Songs used:** a title, a metre (not "none"), 16 notes or more, two phrases or more, and a title of 4 letters or more once reduced to letters. 6,941 songs under 5,151 title keys (counted before this file; no shape was compared with any count then).
- **A song** is its title key: the first title, lower case, letters only, bracketed text dropped.
- **Outcome:** the number of melodies in these collections under that title key, meaning how many versions of the song survived to be collected. Counted before this file: 4,441 titles with one melody, 710 with two or more; 245 titles appear in two or more different collections.
- **One melody per title:** the one with the smallest md5 of `collection-file:X`.
- **Split:** `int(md5(title key), 16) % 2`. Half 0 tests, half 1 confirms.

## The one deciding test

- **Arched phrases:** for each phrase of 3 notes or more, MIDI pitch resampled to 50 points, DCT-II, archedness = −(second coefficient) / 50, averaged over phrases. This is test 1's S5.
- **Predicted: higher archedness, more surviving versions.**
- **Model:** least squares of log(number of melodies) on standardised archedness. Held:
  - the log of the number of notes;
  - the repetition share (four-interval figures already sung);
  - the metre (classes under 20 in a half pooled);
  - the collection the chosen melody comes from (under 20 pooled).

  HC3 standard errors. **Mode is not held**, because Essen's ABC gives only a key signature, and mode can't be read from it reliably.
- **One deciding test, so the pass level is .05 one-sided.** It **holds** when its power is one half or more, the test half gives p under .05 in the predicted direction, and the confirm half has the same sign with p under .05. **Missed** otherwise. **Missed, the other way** if the test half gives p under .05 in the opposite direction.
- **Power** is reckoned before the join from the halves' sizes, for a partial correlation of 0.05. That is about the size test 1's lead suggested; it was chosen before this test's data were joined.

## Reported, deciding nothing

- **"Found in two or more collections"** (logistic), the same controls.
- **Test 1's other shape measures can't be computed the same way here,** because the Essen ABC has no IC model fitted on this corpus and no beat positions read. They are left out, not estimated.

## Known weaknesses, stated now

- **A title is not a tune.** One song's text can be sung to different tunes, and one tune can carry different titles, so the outcome mixes the spread of words and tunes.
- **The ballad collection gathered variants of the same ballads on purpose.** Large title groups partly reflect that editor's choices, which the collection control holds only in part.
- **Phrase boundaries are the encoders' lines,** taken as they are.
