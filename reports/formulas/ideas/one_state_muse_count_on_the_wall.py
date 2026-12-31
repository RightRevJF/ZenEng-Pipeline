"""The Muse's count put to the 505 (the maintainer's order of 31 Dec 07:12 ET: "put the Muse's
count to the 505: how many does it tell apart?  State the rule before the run.").
Made-up lines only.  No song opened.

THE CLAIM (reports/muse/ESSAY_a_reply_in_notes.md, branch muse, read whole): a leap leaves the
note it passed over OPEN; a reply settles the open notes in the reverse of the order in which
they were passed over (last opened, first settled).

THE 505: songs A A B A; a line is the six heights 0..5 in some order; A is one of the 5 lines
with 1 dear pair, B one of the 101 with 7 (ledger A40).  A line is a phrase.

THE RULE, stated before the run:
  1. Inside a phrase, when two notes sung one after the other are more than a step apart,
     every height strictly between them is PASSED OVER, in the order the voice crosses them.
     Nothing is passed over between the last note of one line and the first of the next.
  2. A passed-over note becomes OPEN.  Two readings, both counted, both fixed here:
        S (the essay's words: "has not been sung yet"): only if it has never been sung in the
          song so far;
        W (the essay's picture: a step crossed without putting the weight down): whether or
          not it was sung before.
     A note that is open already keeps the place it had when FIRST passed over (research
     vectors, 07:12, point 4: only so is the claim the Muse's own and not nearness).
  3. An open note is SETTLED the first time afterwards that it is sung.
  4. A PAIR is two notes that were open at the same time.  It is REVERSE if the later-opened
     is settled first, ORIGINAL if the earlier-opened is settled first, LEFT if either is
     still open when the song ends.
  5. The Muse's count of a song: (reverse, original, left).  Its sentence favours reverse.
  6. Deep reading's split (07:14: "the arrow needs only opened and then paid, and not the
     order; would you count the two apart?"): (notes opened, notes still open at the end).
  7. "Twins" are two songs alike in every part of the cost as recounted on 30 Dec (dear pairs,
     height by place, steps, squares, and the three steps between lines): 265 kinds.

FORECASTS (written 31 Dec 07:4x ET, before any run):
  F1  reading S, proved by hand: every line holds all six notes, so after the first line
      nothing can be opened.  The five A lines open 0, 1, 1, 1, 1 notes and never two at once.
      So under S there is NO pair in any of the 505: the Muse's count is 0 of 0 everywhere, it
      tells none apart, and it never sees B.  Deep reading's split gives 2 kinds (101 and 404).
  F2  reading W: every one of the 505 has at least one pair; the count (reverse, original,
      left) takes between 40 and 200 different values.
  F3  reading W: of the pairs of twins under the cost (I expect 414 of them), the count parts
      at least 60 in 100.
  F4  reading W: the songs whose every pair is reverse (and that have one) number under 25.
  F5  reading W, the arrow: the count of a song differs from the count of the same song sung
      backwards in at least 90 in 100 of the 505.
  F6  reading W: "opened and then paid" alone makes fewer than half as many kinds as the
      count with the order in it.

RESULT (one run, 31 Dec 07:28 ET, at 84a439b60; all six forecasts held; one expected figure was
off by one: 413 pairs of twins, not 414):
  F1 held.  Reading S: no pair in any of the 505; one kind; opened-and-paid gives 101 and 404.
  F2 held.  Reading W: all 505 have a pair; the count takes 143 values (the largest kind 18).
  F3 held.  413 pairs of twins under the cost, in 265 kinds; the count parts 400 of them (97
      in 100).  Cost and count together: 492 kinds, and 479 of the 505 songs stand alone.
  F4 held.  Every pair reverse: 3 songs.  No pair reverse: 30.
  F5 held.  The song backwards has another count in 492 of 505 (97 in 100).
  F6 held.  Opened-and-paid alone: 10 kinds against 143; it parts 279 of the 413 pairs.
  Also: a song has 8.3 pairs on average: 2.5 reverse, 5.0 original, 0.7 left.  On these lines
  the ORIGINAL order is twice as common as the reverse.
LOOKED AT AFTERWARDS (not forecast):
  The three songs with every pair reverse are  A = 4 5 3 2 1 0 with B = 4 5 0 1 2 3;
  A = 5 4 3 2 0 1 with B = 4 2 3 0 1 5;  A = 5 4 3 2 0 1 with B = 4 5 0 1 2 3.
  The first of them is one of the two songs A53 marked out last night (one_state_quote_and_cost.py).
  A53's other song scores 3 reverse, 4 original.  Two songs and three among 505 would share
  one by chance about once in 85 tries; it was not forecast, and it is one song.
What it says:
  - Everything turns on a thing the essay leaves unsaid: can a note that has been sung be owed
    again?  If not (S, the words of its test), the count goes silent once every note has been
    sung, which on the wall is after the first line: it tells no two of the 505 apart.  That
    is so for any song: under S a song can open each of its notes once at most.
  - If so (W, the essay's picture of the body), the count nearly takes the wall down: 479 of
    505 stand alone.  And it has an arrow.
  - The order and the debt are two things, as deep reading said: the debt alone parts two
    thirds of the twins, the order the rest.
"""
import itertools

N = 6
ORD = list(itertools.permutations(range(N)))
dear = lambda x: sum(1 for s in range(N) for t in range(s + 1, N) if x[s] < x[t])
place = lambda x: sum(t * h for t, h in enumerate(x))
steps = lambda x: sum(abs(b - a) for a, b in zip(x, x[1:]))
squares = lambda x: sum((b - a) ** 2 for a, b in zip(x, x[1:]))
line_key = lambda x: (dear(x), place(x), steps(x), squares(x))
join = lambda a, b: (abs(b[0] - a[-1]), (b[0] - a[-1]) ** 2)
cost_key = lambda a, b: (line_key(a), line_key(b), join(a, a), join(a, b), join(b, a))

def count(phrases, reading):
    """Returns (reverse, original, left), (opened, still open)."""
    sung = set(); opened_at = {}; clock = 0; done = []      # done: (note, opened, settled or None)
    def sing(h):
        nonlocal clock
        clock += 1
        if h in opened_at: done.append((h, opened_at.pop(h), clock))
        sung.add(h)
    for ph in phrases:
        for i, h in enumerate(ph):
            if i > 0:
                a = ph[i - 1]; d = 1 if h > a else -1
                for c in range(a + d, h, d):
                    clock += 1
                    if c not in opened_at and (reading == "W" or c not in sung):
                        opened_at[c] = clock
            sing(h)
    spans = done + [(h, o, None) for h, o in opened_at.items()]
    rev = orig = left = 0
    for (x, ox, sx), (y, oy, sy) in itertools.combinations(sorted(spans, key=lambda s: s[1]), 2):
        if sx is not None and oy > sx: continue             # x settled before y opened: never open together
        if sx is None or sy is None: left += 1
        elif sy < sx: rev += 1
        else: orig += 1
    return (rev, orig, left), (len(spans), len(opened_at))

def kinds(vals):
    cl = {}
    for v in vals: cl[v] = cl.get(v, 0) + 1
    return cl

def main():
    A = [x for x in ORD if dear(x) == 1]; B = [x for x in ORD if dear(x) == 7]
    songs = [(a, b) for a in A for b in B]
    for reading in ("S", "W"):
        res = {s: count((s[0], s[0], s[1], s[0]), reading) for s in songs}
        k3 = kinds(r[0] for r in res.values()); k2 = kinds(r[1] for r in res.values())
        with_pair = sum(1 for r in res.values() if sum(r[0]) > 0)
        print(f"reading {reading}: songs with a pair {with_pair} of {len(songs)}; kinds by the count {len(k3)}"
              f" (largest {max(k3.values())}); kinds by opened-and-paid alone {len(k2)} {dict(sorted(k2.items())) if len(k2) < 8 else ''}")
        if reading == "S":
            print("   the five A lines:", {a: count((a,), "S") for a in A})
            continue
        ck = {}
        for s in songs: ck.setdefault(cost_key(*s), []).append(s)
        twins = [(s, t) for v in ck.values() for s, t in itertools.combinations(v, 2)]
        parted = sum(1 for s, t in twins if res[s][0] != res[t][0])
        parted2 = sum(1 for s, t in twins if res[s][1] != res[t][1])
        both = kinds((cost_key(*s), res[s][0]) for s in songs)
        print(f"   twin pairs under the cost: {len(twins)} in {len(ck)} kinds; parted by the count {parted}"
              f" ({100 * parted / len(twins):.0f} in 100); by opened-and-paid alone {parted2};"
              f" kinds with cost and count together {len(both)}, songs then alone {sum(1 for v in both.values() if v == 1)}")
        allrev = [s for s in songs if res[s][0][0] > 0 and res[s][0][1] == 0 and res[s][0][2] == 0]
        norev = [s for s in songs if res[s][0][0] == 0 and sum(res[s][0]) > 0]
        share = kinds(round(r[0][0] / max(1, r[0][0] + r[0][1]), 3) for r in res.values())
        print(f"   every pair reverse: {len(allrev)} songs; no pair reverse: {len(norev)}; shares of reverse seen: {len(share)};"
              f" mean pairs {sum(sum(r[0]) for r in res.values()) / len(songs):.1f}, of them reverse"
              f" {sum(r[0][0] for r in res.values()) / len(songs):.1f}, original {sum(r[0][1] for r in res.values()) / len(songs):.1f},"
              f" left {sum(r[0][2] for r in res.values()) / len(songs):.1f}")
        back = sum(1 for s in songs if count(tuple(tuple(reversed(p)) for p in reversed((s[0], s[0], s[1], s[0]))), "W")[0] != res[s][0])
        print(f"   the song backwards has another count in {back} of {len(songs)} ({100 * back / len(songs):.0f} in 100)")
        bykindA = {a: len(kinds(res[(a, b)][0] for b in B)) for a in A}
        print("   kinds among the 101 B for each A:", bykindA)

if __name__ == "__main__":
    main()
