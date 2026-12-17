"""The order of sections with no heard ladder: levels only, and the limit of hearings (formulas window, 17 Dec 2026).

The heard ladder failed three of its own checks (A A A A highest at four sections; equations_copies; equations_refrain)
and is withdrawn (HEARD = 0). What is left to say about the order of sections is this:
  each KIND of section stands at its own level (how far its chords and tune sit from home: 0, 1 or 2 steps);
  a kind is the same notes each time (limit H1), so it stands at the same level each time;
  the listener holds few kinds (at most 3 here), and the last section is one already heard (H1: home must be known).
Every order of 4, 5 and 6 sections under those limits, with every choice of levels, is read by the same quantity
(equations.core) on the bare path of levels, in two ways:
  one scale ...... the sections against the song;
  two scales ..... the sections against their group, the groups against the song, for the grouping in twos or threes
                   that reads highest (the count of units to a journey, EQUATIONS.md 5.1c, says a song gains by the
                   scale between).

WHAT I EXPECT, written before the run:
  One scale: the best orders are one long journey, new or repeated matter away and the opening section back at the
  end (like A B B B A, A B C B A). Verse-chorus-bridge (A B A B C B, levels 1 0 2) in the lower half.
  Two scales: orders made of small journeys read higher than under one scale; I expect A A B A (0 0 1 0) and
  A B A B C B in the top quarter, but I do not know which order wins.
  In every best order the kind that stands lowest (the home section) is the one that is sung most.
"""
import itertools
import numpy as np
import equations as E
from equations_form import orders, name


def read(levels_seq, groups=None):
    X = np.asarray(levels_seq, float)
    n = len(X)
    on, dur = np.arange(n, dtype=float), np.ones(n)
    if groups is None:
        w, c = E.account(np.clip(X - X.mean(), 0, None))
        return (w / n) / (c / n) ** (E.P_WORTH / 2) if c > 0 else 0.0
    b = np.concatenate([[0], np.cumsum(groups)]).astype(float)
    return E.core(on, dur, X, [("group", b)])


GROUPINGS = {4: [(2, 2)], 5: [(2, 3), (3, 2)], 6: [(2, 2, 2), (3, 3)]}

if __name__ == "__main__":
    for n in (4, 5, 6):
        rows1, rows2 = [], []
        for o in orders(n):
            K = max(o) + 1
            if K > 3 or o[-1] not in o[:-1]:
                continue
            b1 = max(((read([lv[k] for k in o]), lv) for lv in itertools.product((0, 1, 2), repeat=K)), key=lambda t: t[0])
            b2 = max(((read([lv[k] for k in o], g), lv, g) for lv in itertools.product((0, 1, 2), repeat=K) for g in GROUPINGS[n]), key=lambda t: t[0])
            rows1.append((b1[0], o, b1[1])); rows2.append((b2[0], o, b2[1], b2[2]))
        for tag, rows in (("one scale", rows1), ("two scales", rows2)):
            rows.sort(key=lambda r: -r[0])
            print(f"\n{n} sections, {tag}: {len(rows)} orders inside the limits. Best eight:")
            for r in rows[:8]:
                lv = r[2]
                most = max(set(r[1]), key=lambda k: (r[1].count(k)))
                low = min(range(len(lv)), key=lambda k: lv[k])
                print(f"   {r[0]:.3f}   {name(r[1]):12s} levels " + " ".join(f"{'ABC'[i]}={v}" for i, v in enumerate(lv))
                      + (f"   grouped {r[3]}" if len(r) > 3 else "") + f"   lowest kind {'ABC'[low]}, sung {r[1].count(low)} of {n}")
            rank = {name(r[1]): (i + 1, r[0], r[2]) for i, r in enumerate(rows)}
            for nm in {4: ["A A B A", "A B A B", "A B B A"], 5: ["A B A B A", "A A B A A", "A B A C A"], 6: ["A B A B C B", "A A B A B A", "A B A B A B", "A A B A A B"]}[n]:
                if nm in rank:
                    print(f"   ... {nm:12s} stands {rank[nm][0]} of {len(rows)} with {rank[nm][1]:.3f}, levels {rank[nm][2]}")
