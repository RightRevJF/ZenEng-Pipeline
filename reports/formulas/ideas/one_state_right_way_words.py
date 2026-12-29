"""one_state_right_way_words.py: my own plain words in ledger A26, checked after judging research's hostile reading.
(29 Dec, 11:02 ET wake.  A check of my own entry.)

In A26 I wrote: "An arch with its top early and its end low is right; an arch with its top late, and a valley, are
wrong."  Judging research (29 Dec 10:28; HOSTILE_A23_A29.md on its branch) counted on its own build: the arch
sentence holds for 273 of 280, and "a valley is wrong" is false in general (a valley that starts higher than it ends
is right for every body 355 times and depends 147 times).  This reruns those counts on my build.  What is expected
is judging research's figures; nothing here is a forecast of mine.

A valley: the line never rises before its lowest stretch and never falls after it, and it does both fall and rise.
An arch: the mirror of that.  "Top early": the top first sounds in the first half.  "End low": it ends below its start.
No song is opened.  Every line of six notes on five heights.

THE RESULT (29 Dec 11:04 ET).  Judging research is right, and its valley figures are reproduced to the line.
  valley, starts higher than it ends (502): right 355, depends 147.       valley, starts lower (502): wrong 355,
  depends 147.       valley, level (478): right 203, wrong 203, same 30, depends 42.
  arch, top first sounds in the first half, ends below its start (383): right 355, depends 28.  (Judging research
     reads "top early" as EVERY sounding of the top in the first half: 280, right 273, depends 7.  The mirror of that
     is my "top late, ends above its start": 280, wrong 273, depends 7.)
  arch, top late: ends above its start (280): wrong 273, depends 7;  ends level (189): wrong 168, depends 21;
     ends below its start (119): depends 119.  So a late-top arch is wrong in 441 of 588 and never right.
  arch, top early, ends above its start (222): wrong 82, depends 140;  ends level (289): right 203, wrong 35, same 30,
     depends 21.
  MY FAULT: "a valley is wrong" I read from one example, 3 1 0 0 2 4.  Corrected under A26 in the ledger.
"""
import itertools
from one_state_right_way_round import right_way, N, HEIGHTS


def shape(line):
    d = [b - a for a, b in zip(line, line[1:])]
    nz = [x for x in d if x]
    if not nz or all(x > 0 for x in nz) or all(x < 0 for x in nz):
        return None
    signs = [x > 0 for x in nz]
    changes = sum(1 for a, b in zip(signs, signs[1:]) if a != b)
    if changes != 1:
        return None
    return "arch" if signs[0] else "valley"


def kind(line):
    r, w = right_way(line), right_way(line[::-1])
    return "same" if (r and w) else "right" if r else "wrong" if w else "depends"


if __name__ == "__main__":
    tab = {}
    for line in itertools.product(range(HEIGHTS), repeat=N):
        s = shape(line)
        if s == "valley":
            k = ("valley", "starts higher" if line[0] > line[-1] else "starts lower" if line[0] < line[-1] else "level")
        elif s == "arch":
            early = line.index(max(line)) < N // 2
            k = ("arch", ("top early" if early else "top late") + (", ends below its start" if line[-1] < line[0] else ", ends above its start" if line[-1] > line[0] else ", ends level"))
        else:
            continue
        tab.setdefault(k, {}).setdefault(kind(line), 0)
        tab[k][kind(line)] += 1
    for k in sorted(tab):
        print(k, sum(tab[k].values()), tab[k])
