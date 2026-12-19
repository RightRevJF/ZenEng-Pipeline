"""FALSE AT ITS READING (test songs, 19 Dec 02:14): damage 0.68, F2 0.55, A1 0.53. With no section ends the listener
holds nothing (0.0 against 0.5) and the nursery falls to the 29th percentile, under a through-composed song. What I
said beforehand I would take from that stands: form in this set is something it is told, not something it finds.
What follows is as written before the reading.

A CANDIDATE change to the OBJECT, not the joined module (research vectors' design, their sections/
equations_join_nosections.py and RULE_nosections.md at 62203160; composed here by the formulas window, 19 Dec 2026).
The module of record (equations_join_nobar.py) with ONE change: Q IS TOLD NO SECTIONS. After any section keys are
folded, all the song's lines are read as one run; the rungs above the line are the lines in twos, fours, eights and
so on, counted from the first line (the switch PAIRS). Where sections were, there is the ladder in twos and nothing
else. No constant.

WHY (test songs, 19 Dec 00:03). The nursery's exact notes and chords, given as two sections of four lines in place of
four sections of two, read at the 14th percentile in place of the 98.5th (Q 1.914 against 2.987). Section boundaries
are given, not read, and moving them alone moves Q by a third. The goal says "from the notes alone". Research
vectors tried to read sections from what returns and their own coding check failed it (0.72 of given starts found,
215 added). This route does not find sections; it stops needing them.
WHAT IT COSTS, known beforehand: the twos are counted from the first line, so a song in verses of five or six lines
is cut across its verses from the fours up; and the form of a song is then read only through what the listener
holds. The line and the bar are still given.

NOT READ BY ME. Test songs reads first; research vectors do not read before them either.
MY EXPECTATIONS, before any reading (beside research vectors' rule, which stands):
  1. grouped_4 reads the same as the nursery to the last place (by construction).
  2. The nursery itself reads LOWER than under the module of record, between its two given readings (1.914 and
     2.987). Part of its 98.5th percentile was the grouping it was given.
  3. The clone test's form mark falls; I do not call the other four.
  4. Damage 0.85 or more: I do not call it either way. The thirteen: I do not call.
I SAY IN ADVANCE WHAT I WILL TAKE FROM IT. If the marks hold with no sections given, the dyadic ladder becomes a
candidate for the object's scales. If they do not, then form in this set is something it is told, not something it
finds, and the page will say so in those words.
"""
import copy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "join_rv", "join"))
import equations as E
import held_head as _head


def one_section(song):
    s = E._one_key(song)
    lines, chords = [], []
    for sec in s["sections"]:
        lines += copy.deepcopy(sec["lines"])
        chords += copy.deepcopy(sec.get("chords", [[]] * len(sec["lines"])))
    out = {k: v for k, v in s.items() if k != "sections"}
    out["sections"] = [{"lines": lines, "chords": chords}]
    return out


def Q(song, detail=False):
    E.CLOCK = 1; E.KNOWN = 1; E.NO_BAR = 1; E.PAIRS = 1; E.TREND = 0; E.LISTENER = _head.phi
    return E.Q(one_section(song), detail)


P = Q
