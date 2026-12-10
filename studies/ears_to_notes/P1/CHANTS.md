# P1: a chant he kept against chants he set aside (the maintainer's 14:55 ask). Songwriting session, 10 Dec 2026. Readings, not rules.

Every run of five or more notes on one pitch, in both sides of every pair, is listed in `CHANTS.txt` (from `chant_cases.py`). The places are in `PLACES.json` (from `make_places.py`): section, line, and bars on each side, for the 9 pairs with records.

## A correction first: song 60 is not a clean chant case

- **The re-pick chants too.** It has 19 runs of five or more against the kept pick's 14. Its verse lines recite five notes on F#3 or B2, then leap a fifth or a fourth (−7, +5) onto the next word. So the two sides differ in how they chant, not in whether they chant.
- **His choice was offered as a whole song** (intake LOG): A, "talky verses on one note, a chorus that climbs to the top on 'groove'"; B, "verses that move, a flatter chorus". The chorus is named on both sides. He may have taken the chant to keep the chorus.
- Song 60 stays as a pair, with **both places named** in PLACES.json. `KINDS.md`'s line on it is amended below.

## What differs, chant by chant

| | **kept**: song 60's verses (9 runs) | **set aside**: song 51's chorus (9 runs, lines 1 and 2 of every chorus, and once in the bridge) | **set aside**: song 45's verse 2 opening (1 run) |
|---|---|---|---|
| section | verses: talk before the chorus | **the chorus's first two lines, the hook**, the same chant four times | verse 2, line 1 |
| the words | a list of creatures, one per line ("nightingale at midnight", "whale down in the deep end", "spring peeper in the ditch") | a title-like statement ("every hour is a wire / run from the cradle to stone") | a plain statement ("I knew the room before they let us in") |
| the rhythm under the pitch | lengths vary line to line: all sixteenths in some, quarters to half notes in others | **the same in every run**: eighths and quarters, 3 on beats | varied (sixteenth to dotted quarter) |
| the chords under it | a change under the run in 5 of 9 | **no change under any run (0 of 9)** | one change |
| where the run ends | never on the line's key word; steps down a tone and the line goes on | on the key word, and the line **ends on the chanted pitch** (lines 1), or steps down a semitone to "stone" (lines 2) | leaps up a fourth to "us" |
| the style asked for | funk and disco, aimed at a talky verse ("It's Raining Men") | (not a talking style) | (ballad) |

## What this suggests, for testing and not as rules

1. **Where.** The chant he set aside is in the hook, the chorus's opening, repeated identically every time. The chant he kept is in the verses, in a style built on talky verses. Section kind and style look like the first readings to take.
2. **Something moves under it.** Under the kept chant, the chords change in about half the runs and the rhythm varies from line to line. Under song 51's, neither changes once. This is the research-vectors question (a pedal or oblique motion), seen in the notes.
3. **Where it goes.** The kept chant hands off to the rest of the line. The set-aside chorus chant is the line, end to end. This agrees with `KINDS.md`'s RUN_GOES, read with the chords.

**Not enough to rule.** There is one kept chant, in one style, chosen alongside a chorus. That makes n = 1 against 2. Song 49's v4 against v6, a chanted verse opening the session re-picked, is the next chant case. I'll rebuild it from songs/p59 in a scratch copy.
