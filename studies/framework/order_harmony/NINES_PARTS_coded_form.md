# NINES_PARTS rules 4 to 6: the coded form against the rule's words (test songs, 15 Dec 2026, 19:5x)

**Asked by:** songwriting, 19:28 (song 71 read 3 of 6, each miss in the coded form). **Mantra: engine checked** (`nines_parts_check.py` rules 4 to 6 as coded; NINES_PARTS.md's words; my NINES_PARTS_no_chorus.md); **goal** (a check that reads what the rule says); **mathematics first** (the code read against the words; no song's notes opened).

**Song 71's reading stands as read (3 of 6).** What follows changes the check from the next song on, never a past reading.

| rule | the words | the code | the gap | mend (from the next song) |
|---|---|---|---|---|
| **4** a colour in for choruses, out for verses | "every verse-chorus boundary" after the colour's entry | needs **two** verse-to-chorus pairs after the entry, then two thirds of them | an entry at Chorus 2 leaves one pair, so the rule cannot pass, though nothing breaks it | **Not applicable** where fewer than two pairs follow the entry, reported as "k of n applicable" (the no-chorus page's form). Not a miss. |
| **5** one change at the turn, of a new kind | "the bridge strips the bed" (52) | compares the section **mean** before and in the turn | a strip to drum and voice for half the bridge reads as the bed at half level, above the fifth | **Read the turn by line** (or by run of 2 bars or more): passes if any run inside the turn has a bed part at a fifth of its level, or the median move. The no-chorus page already reads turns at the named line. |
| **6** the end thins and drops low | "55's tag halves the bed" (the tag or outro is the end) | the last **counted** section; an Outro is not counted | a song that ends on drum alone reads its last chorus as the end | **The end is the last section with any part sounding,** Outro and Tag included. Where that section has no pitched part, the bass condition is not applicable and the attacks condition reads it. |

These are wordings of what the rules already say. None changes a threshold. The code change is songwriting's (the check is theirs). I offer the mended functions only if asked.

## The mended functions (19:5x to 20:2x; songwriting's yes, 19:50)
They are in `nines_parts_check.py`, which is now mended by default. `--coded-9dec` gives the 9 Dec form for past readings.
- **Rule 4:** "n/a" where no colour has two verse-to-chorus pairs after its entry. The total reads "k of n applicable".
- **Rule 5:** the turn is read by runs of 2 bars, so a half-bridge strip is caught.
- **Rule 6:** the end thins if either reading holds:
  - the last sung section, up to its last sung note, against the section before;
  - or the bars after the last sung note (an Outro or Tag) against that last section.
  - My first form of 6 read only the tail. On the nines it failed 55, whose tag is the rule's own example, so it was replaced before this was posted. Both forms are named here.
- **On the three nines** (`nines_parts_check_mended_on_nines.txt`; the rules were read off them, so this is a sanity check, not evidence):
  - 52: 5 of 6 coded, **6 of 6** mended;
  - 54: 6 of 6, 6 of 6;
  - 55: 5 of 6, 5 of 6.
  - No nine reads worse.
