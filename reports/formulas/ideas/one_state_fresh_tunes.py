"""one_state_fresh_tunes.py: test songs' twenty fresh made-up tunes (studies/math_checks_test_songs/fresh_tunes/tunes.json,
drawn by a rule committed first, 27 Dec 23:21) read at ONE level by the page's reference prices (one_state_changes2.py),
K = 7, every cutting of the sixteen notes tried, no bound.  Run after research vectors' count of 23:27 and after seeing
it: a diagnosis, not a forecast.  Made-up tunes; no song is opened.

"knowable": the cuts a return can show.  In unmarked A B C A the returning line begins after note 12 and ended after
note 4; nothing in the notes marks the cut between the two new lines at 8.  A B C B: 4, 8, 12.  A B C C: 8, 12.
A B C D: none.

Usage: python3 one_state_fresh_tunes.py <tunes.json> 1 20      (about 20 seconds)"""
import sys, json, math, itertools
import one_state_changes2 as C2
C2.K = 7
SCALE = [0, 200, 400, 500, 700, 900, 1100]
D = json.load(open(sys.argv[1]))
lo, hi = int(sys.argv[2]), int(sys.argv[3])
KNOWABLE = {"ABCA": [4, 12], "ABCB": [4, 8, 12], "ABCC": [8, 12], "ABCD": []}
for tu in D["tunes"]:
    if not lo <= tu["tune"] <= hi:
        continue
    notes = [SCALE.index(int(round(x[1]))) for x in tu["notes"]]
    n = len(notes)
    best, best_bits, z, cutmass = None, 1e9, 0.0, [0.0] * (n - 1)
    for gaps in itertools.product((0, 1), repeat=n - 1):
        units, a = [], 0
        for i, g in enumerate(gaps):
            if g:
                units.append(tuple(notes[a:i + 1])); a = i + 1
        units.append(tuple(notes[a:]))
        if max(len(u) for u in units) > 8:
            continue
        p = C2.chance_units(units)
        z += p
        for i, g in enumerate(gaps):
            if g:
                cutmass[i] += p
        b = -math.log2(p)
        if b < best_bits:
            best, best_bits = gaps, b
    cuts = [i + 1 for i, g in enumerate(best) if g]
    true = [4, 8, 12]
    tb = -math.log2(C2.chance_units([tuple(notes[i:i + 4]) for i in range(0, 16, 4)]))
    know = KNOWABLE[tu["pattern"]]
    print("tune %2d %s  notes %s  cheapest cuts %s %.2f bits | the true cutting %.2f | knowable %s in cheapest: %s | chance of a cut at 4, 8, 12: %s | the sum %.2f"
          % (tu["tune"], tu["pattern"], "".join(map(str, notes)), cuts, best_bits, tb, know, all(k in cuts for k in know),
             " ".join("%.2f" % (cutmass[i - 1] / z) for i in true), -math.log2(z)), flush=True)
