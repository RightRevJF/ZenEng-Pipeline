"""q_on_orders.py (the maintainer, 23 Dec 2026): the Muse's ask of 22 Dec 16:28: does Q as it stands (the joined set, module of record
equations_join_nobar, be156c00) rank A B R A B R above A B A B R R on the same six lines?
EXPECTATION, written before the run: NO clear preference for the verse order, and more likely the pile reads HIGHER or level, because the set's
known hole is that time away is paid (Q rises with each doubling of time away), and the pile stays away four lines before its first homecoming.
If the verse order wins on all three made-up tunes in both readings, this expectation is false and the Muse's argument has its forward worth.
Three made-up tunes (no old song), each: A and B open lines ending off the tonic over ii or V; R a refrain line coming home to the tonic over I.
Two readings: no section marks (one section of six lines), and the natural marks (ABR|ABR as two verses; ABAB as verse, RR as chorus)."""
import sys, itertools
sys.path.insert(0, '/home/claude/wt_formulas/reports/formulas/code')
import equations_join_nobar as EJ
def L(pairs): return [(d, m) for d, m in pairs]
TUNES = {
 'one': dict(A=(L([(1,60),(1,62),(1,64),(1,67),(2,69),(2,67)]), [(4,0),(4,3)]),
             B=(L([(1,64),(1,65),(1,67),(1,69),(2,71),(2,62)]), [(4,5),(4,4)]),
             R=(L([(1,67),(1,65),(1,64),(1,62),(4,60)]), [(4,4),(4,0)])),
 'two': dict(A=(L([(2,64),(1,62),(1,64),(2,67),(2,65)]), [(4,0),(4,1)]),
             B=(L([(1,69),(1,67),(1,65),(1,64),(3,62),(1,None)]), [(4,3),(4,4)]),
             R=(L([(1,62),(1,64),(2,65),(1,62),(3,60)]), [(2,1),(2,4),(4,0)])),
 'three': dict(A=(L([(.5,60),(.5,60),(1,64),(1,67),(1,72),(2,71),(2,67)]), [(4,0),(4,4)]),
               B=(L([(1,69),(1,69),(1,67),(1,64),(2,65),(2,67)]), [(4,3),(4,4)]),
               R=(L([(1,72),(1,71),(1,69),(1,67),(1,64),(1,62),(2,60)]), [(4,3),(2,4),(2,0)])),
}
def song(t, order, marks):
    secs = []
    for kind, grp in marks:
        secs.append({"kind": kind, "lines": [TUNES[t][x][0] for x in grp], "chords": [TUNES[t][x][1] for x in grp]})
    return {"key": 0, "beats": 4, "bpm": 100.0, "sections": secs}
for t in TUNES:
    v1 = EJ.P(song(t, 'ABRABR', [("V", "ABRABR")])); p1 = EJ.P(song(t, 'ABABRR', [("V", "ABABRR")]))
    v2 = EJ.P(song(t, 'ABRABR', [("V", "ABR"), ("V", "ABR")])); p2 = EJ.P(song(t, 'ABABRR', [("V", "ABAB"), ("C", "RR")]))
    print('tune %-5s no marks: verse order %.4f  pile %.4f  %s | natural marks: verse %.4f  pile %.4f  %s' % (t, v1, p1, 'VERSE' if v1 > p1 else 'PILE', v2, p2, 'VERSE' if v2 > p2 else 'PILE'))
    orders = sorted(set(itertools.permutations('AABBRR')))
    qs = sorted(((EJ.P(song(t, o, [("V", ''.join(o))])), ''.join(o)) for o in orders), reverse=True)
    rank = {o: i + 1 for i, (_, o) in enumerate(qs)}
    print('   of 90 orders, no marks: verse order rank %d, pile rank %d; top five: %s' % (rank['ABRABR'], rank['ABABRR'], ', '.join('%s %.3f' % (o, q) for q, o in qs[:5])))
