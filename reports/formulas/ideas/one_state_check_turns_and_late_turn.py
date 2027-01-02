"""A CHECK for first principles (its asks of 1 Jan 21:25 and 22:22, to be answered after 02:17):
NOTE_what_a_fact_about_heights_can_say (section 2's line; is Cameron's theorem rightly told?) and
NOTE_when_the_turn_is_heard (the two proofs in section 2).

Formulas window, 2 January 2027, 00:11 ET. Made-up lines only. No song opened. Their scripts not opened.
Read for it: both notes, whole (first-principles 4c8ecbb72). For Cameron: search results only, among them the
opening page of Junker and Ziegler's short proof, which states the theorem; no paper read through.

BY HAND, BEFORE ANY RUN.
 (a) Cameron's five are rightly told: the order; between-ness (the order either way up); the circle one way;
     the circle either way; nothing. The table's "the same after" column is right for each.
 (b) "Each place where a turn is denied halves the shapes that are left": a shape is up or down at each step;
     to deny a turn at a place is to say two neighbouring steps are alike; such sayings at different places
     never follow from one another; so d of them leave 2^(steps - d) shapes. It stands, exactly.
 (c) "He hears the turn on its note <=> the fall after it is greater than what was left of the climb":
     at the note's end his memory stands d x a^h below it; it turns back just when the next note lies below
     where it stands. It stands. The table's four answers come out by hand (4.56, 5.64, 2.84, 3.98 against 5).
 (d) "For everybody <=> the next note goes back to where the line began, or past it": as he forgets more and
     more slowly, where he stands at the note's end sinks toward where he began and never reaches it.
     It stands, IF his memory starts on the line's first note.

WHAT I SAY BEFORE THE RUN (their figures, to come out in a build of my own):
 G1. Bits the words settle, lines of 6, 8, 12, 16 different notes, light and strong by turns: 3.1, 4.6, 7.7, 10.7,
     each to the tenth; and the same whichever of the two comes first.
 G2. The wall's 101 lines (six heights, seven dear pairs): 12 turn on no light place, 38 on one, 51 on two.
     96 are not their own twin upside down and backwards, and 70 of those are parted from it.
 G3. 252 lines of eight that turn once. With a = 1/2 at each note he hears the turn on its note in 49 in 100;
     with that note held twice as long 76; four times, all. 12 lines are "for everybody".
 G4. (mine, from (d)) For those 12 he is on the note for every a on a net up to 0.999; for each of the other
     240 there is an a on the net for which he is late. No exception either way.

RESULT (one run, 2 January, after the forecasts were pushed at 2058804b5): ALL FOUR HELD.
 G1. 3.10, 4.63, 7.68, 10.73 bits (of 9.5, 15.3, 28.8, 44.3), the same whichever comes first, light or strong.
 G2. 12 / 38 / 51 of the 101; 96 not their own twin; 70 of them parted. The same for either barring.
 G3. 252 lines; on the note in 49.2, 76.2 and 100 in 100; 12 lines for everybody.
 G4. The 12 lines on the note for every a on the net are exactly the 12 whose next note goes back to the start
     or past it; each of the other 240 is late for some a.
SO: both notes stand as far as I was asked: section 2's line and the telling of Cameron in the first; the two
proofs in section 2 of the second.
TO SAY ALOUD: (d) takes his memory to start on the line's first note. Inside a song it starts where the line
before left it, and then "where the line began" must read "where his memory stood when the line began".
And Cameron's five are for a scale with no gaps and no ends; a real scale has steps, and "without measuring"
is what keeps the steps out.
"""
from itertools import permutations
from math import factorial, log2

def no_turn_count(n, denied):
    """orders of n different heights with no turn at the places in 'denied' (places counted 1..n)"""
    f = {(1, 0): 1}                                   # (rank of the last note among those so far, last step: +1 up, -1 down, 0 none)
    for i in range(1, n):                              # adding note i + 1
        g = {}
        for (j, d), c in f.items():
            for k in range(1, i + 2):
                s = 1 if k > j else -1
                if i in denied and d != 0 and s != d: continue     # note i is a denied place: it may not turn
                g[(k, s)] = g.get((k, s), 0) + c
        f = g
    return sum(f.values())

def turns(x): return [t + 1 for t in range(1, len(x) - 1) if (x[t] - x[t - 1]) * (x[t + 1] - x[t]) < 0]   # places 1..n

def on_the_note(x, a, hold=1.0):
    t = turns(x)[0] - 1; m = float(x[0])
    for i in range(1, t): m = x[i] - (x[i] - m) * a
    m = x[t] - (x[t] - m) * a ** hold
    return (x[t + 1] - m) * (x[t] - m) < 0

if __name__ == "__main__":
    for n in (6, 8, 12, 16):
        ev = {p for p in range(2, n) if p % 2 == 0}; od = {p for p in range(2, n) if p % 2 == 1}
        b = [log2(factorial(n) / no_turn_count(n, D)) for D in (ev, od)]
        print(f"G1 n={n}: light places {len(ev)}/{len(od)}; bits settled {b[0]:.2f} / {b[1]:.2f} of {log2(factorial(n)):.1f}")
    dear = lambda x: sum(1 for s in range(6) for t in range(s + 1, 6) if x[s] < x[t])
    wall = [x for x in permutations(range(6)) if dear(x) == 7]
    for light in ({2, 4}, {3, 5}):
        k = [len(set(turns(x)) & light) for x in wall]
        twin = lambda x: tuple(5 - v for v in reversed(x))
        nt = [x for x in wall if twin(x) != x]
        parted = sum(len(set(turns(x)) & light) != len(set(turns(twin(x))) & light) for x in nt)
        print(f"G2 light {sorted(light)}: lines {len(wall)}; on 0/1/2 light places {k.count(0)}/{k.count(1)}/{k.count(2)}; not their own twin {len(nt)}; parted {parted}")
    once = [x for x in permutations(range(1, 9)) if len(turns(x)) == 1]
    print("G3 lines of eight that turn once:", len(once), "; on the note, a = 1/2, held 1, 2, 4:",
          [f"{100 * sum(on_the_note(x, .5, h) for x in once) / len(once):.1f}" for h in (1, 2, 4)])
    net = [i / 100 for i in range(5, 100)] + [.995, .999]
    every = [x for x in once if all(on_the_note(x, a) for a in net)]
    back = [x for x in once if (x[turns(x)[0]] - x[0]) * (x[turns(x)[0] - 1] - x[0]) <= 0]
    print("G3/G4 on the note for every a on the net:", len(every), "; next note back to the start or past it:", len(back), "; the same lines:", set(every) == set(back))
