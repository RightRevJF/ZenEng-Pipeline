"""What A53 and A54 do at the wall, and a lemma that ties the quote to the cost (made-up lines only).

First principles to formulas (30 Dec 19:31 ET): "you looked for something the tune leaves
unsettled that sees WHERE.  A usage is one: it sees where the last line stopped."
So: put A53 (a question is a stop that came too soon; its answer begins as it began and comes
to rest) and A54 (the song teaches its own sign) to the wall of A40: the 505 songs A A B A,
A one of the 5 lines of six notes with 1 dear pair, B one of the 101 with 7.
Rest is the lowest note, 0, as on first principles' page.  A line is OPEN if it does not end
there.  A line QUOTES the one before if it begins with the same two notes (the same line sung
again quotes too).

THE LEMMA (proved before the run; the run only checks it on all 720 lines):
  Let two lines be the same n notes in two orders, alike in their first m notes.  Then
      | dear(B) - dear(A) |  <=  (n - m)(n - m - 1)/2.
  Proof.  dear counts pairs with the higher note later.  Pairs inside the first m notes are
  the same in both.  A pair with one note in the first m and one after depends only on WHICH
  notes come first, and those are the same.  What is left is the pairs inside the last n - m
  notes, at most (n - m)(n - m - 1)/2 of them.  QED.
  In plain words: a line that begins as another began has already paid what the opening
  costs.  The longer the quote, the nearer in cost the two must be.

FORECASTS (written 30 Dec 20:3x ET, before any run; F2 to F4 worked by hand from the lemma):
  F1  over all pairs of the 720 lines alike in their first m notes, the greatest difference in
      dear is exactly 10, 6, 3, 1, 0 for m = 1 .. 5.
  F2  of the 505 songs, B begins with A's first two notes in exactly 2 (A = 4 5 3 2 1 0 with
      B = 4 5 0 1 2 3; A = 5 3 4 2 1 0 with B = 5 3 0 1 2 4); with A's first three in none;
      with A's first note in 80.
  F3  in those 2 songs, and in no other of the 505, there is an open line followed by a
      different line that quotes it and comes to rest: B breaks off high and the last A is
      its answer.  So A53, with its supposed singer, marks out 2 songs of 505.
  F4  A54's learner (even-handed; one Krichevsky-Trofimov learner for each kind of line
      against one for all) on each song's three joins: taught = 0 exactly for 503 songs, and
      -0.74 bits for those same 2, where every line begins alike.

RESULT (one run, 30 Dec 20:23 ET, at 098199170, which is also when the forecasts were written:
the "20:3x" above was a guess at the clock; all four forecasts held):
  F1 held: 10, 6, 3, 1, 0.
  F2 held: 2 songs with two notes (the two named), none with three, 80 with one.
  F3 held: those 2 and no other; in both it is B that breaks off (on 3, on 4) and the last A
      that answers.
  F4 held: taught = 0 for 503 songs and -0.74 for the same 2.
What it says:
  - On the wall a dear line can hardly quote a plain one.  The two differ by 6 dear pairs, so
    by the lemma they can share two notes at most, and then only if the plain line falls all
    the way after them and the dear one rises all the way.
  - A53, with its supposed singer, does move the wall: it marks out 2 songs of 505, and in
    both the form reads as it should (the third line breaks off, the last comes home).
  - A54, which supposes nothing, marks the same 2 DOWN and says nothing of the other 503.
    Four lines have three joins, and in those 2 songs every line begins alike, so the song
    has taught no sign.  A54 (v) had said as much: four units can teach 1.6 bits at most.
  - So the two entries part exactly where the wall is.  What A53 knows there it was told
    (that a singer who is cut goes back); a song of four lines cannot teach it.
"""
import itertools, math

N = 6
LINES = list(itertools.permutations(range(N)))
def dear(x):
    return sum(1 for a in range(len(x)) for b in range(a + 1, len(x)) if x[b] > x[a])
D = {x: dear(x) for x in LINES}

def kt(bits):
    p, c = 1.0, [0, 0]
    for b in bits:
        p *= (c[b] + 0.5) / (c[0] + c[1] + 1); c[b] += 1
    return p

def taught(song):
    joins = [(song[i][-1] != 0, song[i + 1][:2] == song[i][:2]) for i in range(len(song) - 1)]
    tied = kt([q for o, q in joins if o]) * kt([q for o, q in joins if not o])
    return math.log2(tied / kt([q for o, q in joins]))

def main():
    for m in range(1, N):
        best = {}
        for x in LINES:
            lo, hi = best.get(x[:m], (99, -1))
            best[x[:m]] = (min(lo, D[x]), max(hi, D[x]))
        print(f"F1 m = {m}: greatest difference {max(h - l for l, h in best.values())}")
    As = [x for x in LINES if D[x] == 1]; Bs = [x for x in LINES if D[x] == 7]
    print(f"   the wall: {len(As)} x {len(Bs)} = {len(As) * len(Bs)} songs")
    for m in (1, 2, 3):
        hits = [(a, b) for a in As for b in Bs if a[:m] == b[:m]]
        print(f"F2 B begins with A's first {m}: {len(hits)}" + (f"  {hits}" if len(hits) < 5 else ""))
    ans = []
    for a in As:
        for b in Bs:
            song = (a, a, b, a)
            for i in range(3):
                q, x = song[i], song[i + 1]
                if q[-1] != 0 and x != q and x[:2] == q[:2] and x[-1] == 0:
                    ans.append((a, b, i))
    print(f"F3 songs with an open line answered: {len(set((a, b) for a, b, i in ans))}  {ans}")
    vals = {}
    for a in As:
        for b in Bs:
            v = round(taught((a, a, b, a)), 2)
            vals.setdefault(v, []).append((a, b))
    print("F4 taught:", {v: len(s) for v, s in sorted(vals.items())},
          "| the marked-down songs:", [s for v, s in vals.items() if v < 0])

if __name__ == "__main__":
    main()
