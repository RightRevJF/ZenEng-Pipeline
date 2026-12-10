# J6: the turn, the parts and the preparation rules as moments, on CoCoPops' real-time ratings (rule file, judging research, 10 Dec 2026)

Written and pushed before any event below is computed on CoCoPops and before any rating is joined. The maintainer's 16:58, 17:59 and 18:46
posts set the task: the songwriting session's events (`studies/framework/JUDGEMENT_RULES.md`, "The turn and the parts as events with a place",
D2 to D9, B10, E1, P1 to P7) and the maintainer's six candidates, tested as **moments within song** in Window 45's design (per bar, demeaned within
song, errors clustered by song), per rater as well as on the mean (research vector 61), with vector 66's FIRST_HEARINGS and turn salience as
covariates. **What this window has looked at in CoCoPops before this file:** the README (CC BY-NC 4.0), the spine layout of the 100 `.varms.hum`
files, the counts of metre and section labels, and the first 40 rows of one file (ABBA, "Chiquitita"), ratings included; no event has been computed.

## The data

CoCoPops (Computational-Cognitive-Musicology-Lab/CoCoPops on GitHub, shallow clone 10 Dec 2026, outside the repository; CC BY-NC 4.0): the 100
Billboard songs with `.varms.hum` files. Each holds the lead voice (`**kern`, the first kern spine), its syllables (`**silbe`), rhyme marks, the
chords as roman numerals (`**harm`), McGill audio time stamps, section labels (`*>Label>`), and per row four raters' real-time **arousal** and
**valence** (0 to 127, sampled every 500 ms) and the recording's rolling **rms**. **It carries no parts**, so E4 to E10 cannot be read; E1 is
read only as a loudness step, which also carries the mix and the performance.

## Readings (exact)

- **Beat:** a quarter note, or a dotted quarter when the metre's lower number is 8. A **gap** is the time from the end of one lead note to the onset
  of the next; a **rest** is a gap of at least a beat. **Lines** are runs of lead notes split at rests. Tied notes are merged.
- **Bars** come from the barlines. A bar's **time** is its first time stamp (interpolated linearly where a bar has none). **Analysable bars:**
  starting at 15 s or later and holding ratings. A bar's **rms** is the mean of its rows' rms values above −100 (−100 is no signal).
- **Ratings:** for rater r, the mean of the bar's rows' values; Y = the mean of the four. Within each song Y (and each rater's series) is z-scored
  over the analysable bars. The **response** to an event at bar b is the mean of z at b, b+1 and b+2 (those that are analysable; b must be).
- **Sections:** a new section instance starts at each `*>Label>`; a sung instance holds a lead note. Its median and maximum are of its lead
  pitches; its onsets per bar are its lead onsets over its bars.
- **Words and stress:** syllables joined at hyphens into words (punctuation stripped, lower case). Stress from CMUdict (the `cmudict` package,
  first pronunciation): when the word's sung syllables equal CMUdict's vowel count, a syllable is stressed when its digit is 1. A one-syllable word
  is stressed when it is a content word, unstressed when it is a function word (the fixed list in `run.py`, including fillers such as oh, yeah,
  la). Otherwise the stress is unknown and the note takes no part in a stress rule. **Content word:** not on that list.
- **Line end (for D3):** a word-final syllable carrying a rhyme mark or ending in . , ; : ? or !.
- **Title word:** the last content word of the song's title (`!!!OTL`); an L bar holds a syllable of it.
- **T bar** (Window 45's peak): the bar holding the first onset of a sung section instance's highest lead pitch.

## The events (each a bar b, its control, the predicted sign of the response; the mean of raters' arousal unless said)

| # | Name (source) | Event | Control | Predicted |
|---|---|---|---|---|
| 1 | SILENCE_BEFORE_WORD (D2; the maintainer's 1; research vectors' silence before a key word) | b holds the onset of a stressed content syllable that comes directly after a rest, and the song has sung before | bars holding stressed content syllables, none of them directly after a rest | higher |
| 2 | SILENCE_AFTER_WORD (D3) | b is the bar after the onset bar of a line-end note that is stressed, lasts a beat or more, and is followed by a rest | bars after the onset bars of line-end notes followed by a gap under a beat | higher (held, not dropping) |
| 3 | LIFT_START (the maintainer's 2; 27.22's gate as an event) | the first sung bar of a sung section instance whose median is 2 semitones or more above the previous sung instance's | first sung bars of other sung instances after the first | higher |
| 4 | TURN_PREPARED (D6) | a LIFT_START bar whose 2 bars before hold fewer lead onsets than twice the previous instance's onsets per bar | LIFT_START bars without that emptying | higher |
| 5 | AXES_COUNT (D6b; Window 45's staircase at boundaries) | at the first sung bar of each sung instance after the first, x = the count of axes changing against the previous sung instance: median 2+ semitones; share of minor chords by 0.25+; onsets per bar by 30%+; mean bar rms by 1+ within-song sd | (a slope, all such bars) | rising with the count |
| 6 | LOUD_STEP (E1; the maintainer's 3; J3's lead) | the first bar of a section instance (sung or not, after the first) where the mean rms of its first 2 bars differs from the previous instance's last 2 by 1+ within-song sd of bar rms | other such boundary bars | higher |
| 7 | PEAK_TITLE_PREPARED (the maintainer's 4) | a bar that is both T and L, whose bar maxima rise over b−2, b−1, b | T-and-L bars without the rise | higher |
| 8 | RETURN_AFTER_CONTRAST (the maintainer's 5; 27.44, fix 181) | a line (after the first section instance) starting with the song's first line's first three intervals, with no line so starting in the 8 bars before | such lines with one so starting in the 8 bars before | higher |
| 9 | P1, a breath | a T bar with a rest overlapping bar b−1 | T bars without | higher |
| 10 | P2, the climb | a T bar whose bar maxima rise over b−2, b−1, b, each step 4 semitones or less | T bars without | higher |
| 11 | P3, held down first | a T bar whose previous sung instance's maximum is 3+ semitones below this instance's | T bars without | higher |
| 12 | P4, the open chord | a T bar whose bar b−1 ends on V (degree 5, no accidental) and whose first chord is not V | T bars without | higher |
| 13 | P5, the plant | a T bar whose line's first three intervals began a line in an earlier section instance | T bars without | higher |
| 14 | P6, the emptying | a T bar whose bars b−2 and b−1 hold fewer lead onsets than twice its instance's onsets per bar | T bars without | higher |
| 15 | LAST_LINE_RESOLVES (D8), on **valence** | a song's last sung bar whose last note is the tonic over the I chord, with a rest in the 2 bars before | other songs' last sung bars | higher valence |
| 16 | CALL_FALLS (D5) | b holds a two-syllable word stressed on its first syllable whose second note is 3+ semitones below its first | such words sung on one pitch | higher |

**Not run, and why:** the maintainer's 6 (chord surprise in the bar of the lyric's turn): CoCoPops marks no turn in the words. P7 (no early spend):
true of every T bar by definition. D7 (the band returns softly) and D9 (the bridge on its own material): left to a later rule file. Research vectors'
RAMP_SECONDS and SILENCE_STATE: their exact events have not been posted; SILENCE_STATE is reported only as a split of event 1 (open: the chord under
the note before the rest is not I; closed: it is I), not counted. E4 to E10: no parts.

## The model and the counted test

For each event, the bars of its event and control sets; x = 1 for an event bar, 0 for a control bar (event 5: the count). Covariates, from notes
and chords only: **FH(b)**, vector 66's first hearings, the count at b of a chord symbol first heard in the song, a lead pitch class first heard, a
new maximum of the lead (after its first sung bar) and a bar onset pattern of the lead first heard; **SAL(b)**, the size of change at b, the sum of
the within-song z-scores of |median lead pitch of b, b+1 minus that of b−2, b−1| and |lead onsets of b, b+1 minus those of b−2, b−1|. Events 1 to 4
and 6 to 16 use FH and SAL; event 5 uses FH only (its axes are the change); event 15 uses none (one bar a song: a two-sample comparison of songs).
The response, x and covariates are demeaned within song over the event's bars; OLS; standard errors clustered by song (CR1), the t on G − 1 degrees
of freedom, one-sided in the predicted direction. Event 15: Welch's t on the songs.

**K = 16, alpha = .05/16 = .003125.** **Power from realised N, before outcomes:** the response is in within-song standard deviations; for a binary
event, SE ≈ sqrt(3 × (1/n_event + 1/n_control)) over songs holding both (3 is a declared design effect for three-bar windows and clustering);
for event 5, SE ≈ sqrt(3 / (n × var(x))); for event 15, SE ≈ sqrt(1/n1 + 1/n0). Power = Φ(effect/SE − z(1 − alpha)) against an effect of
**0.25 sd** (event 5: 0.10 sd per axis). A test is counted only at power 0.2 or more; below, it is reported as a reading.

**Verdicts (each counted event):**
- **Holds (a lead about placement):** one-sided p below alpha on the mean of raters, and the same sign in 3 or more of the 4 raters' own fits.
- **Killed:** the estimate on the mean of raters is on the wrong side of zero.
- **Unsettled:** neither.
Also reported, not verdicts: the estimate without covariates; each rater's estimate; the line-start contrast for event 1 (rest-led notes that are
stressed content syllables against rest-led notes that are not); the silence state split; up and down steps apart for event 6.

## Predictions

Written before data, as signs and rough sizes in within-song sd. LOUD_STEP holds (+0.3; loudness carried as much as any element in Window 45).
AXES_COUNT holds (+0.1 an axis). LIFT_START rises (+0.15), likely unsettled. SILENCE_BEFORE_WORD unsettled (+0.1): every line start is in it.
SILENCE_AFTER_WORD, TURN_PREPARED, PEAK_TITLE_PREPARED, CALL_FALLS and the P rules: few events, most not counted or unsettled; P1 and P2 the likeliest
of the P rules to show a positive sign. RETURN_AFTER_CONTRAST positive (+0.15), unsettled. LAST_LINE_RESOLVES unsettled (100 songs, few resolve
after a rest).

## What it can and cannot say

A rule that holds is a lead about **where to place an event**, within song, on 100 Billboard hits rated by four listeners each; it carries no
artist, era or exposure. It cannot say a song is better, cannot read the parts, and loudness carries the recording as well as the arrangement.
Ratings lag the music by seconds, which the three-bar window allows for but does not settle. Every song is a seen song. Run once; if the code does
not do what this file says, the first run stays of record, the fault is declared, and both runs are reported.
