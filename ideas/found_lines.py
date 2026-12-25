"""Research vectors, Job B, 24 Dec: the lines found, wired through. A song is given as ONE stream of (length, pitch)
with rests; it is cut where the_lines_check finds an end (a long note as kinds, or a silence of at least the median
after), and every ONE_PAGE quantity is read on the found cuts. Then formulas' made-up song of BUILD_the_ledger
(G = 1 2 4 3, T = 4 3 1 2, B = 3 4 2 1, R = 2 1 3 4; bars G T G T B R G T B R B R G T G G; 64 equal notes, no rests)
is read by my listener: a join, not a judgement. Made-up songs only."""
import math, statistics as st
from one_page_check import song1, song2, song3a, check, kinds
from the_lines_check import stream
def flatten(song): return [(d, p, r) for d, p, r, e in stream(song)]
def cut(notes):
    kl = kinds([d for d, _, _ in notes]); q = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    med = st.median([q(d) for d, _, _ in notes]); lines, cur = [], []
    for d, p, r in notes:
        cur.append((d, p))
        if q(d) > med or r >= med: lines.append((cur, r)); cur = []
    if cur: lines.append((cur, 0.0))
    return lines
G, T, B, R = [1, 2, 4, 3], [4, 3, 1, 2], [3, 4, 2, 1], [2, 1, 3, 4]
bars = [G, T, G, T, B, R, G, T, B, R, B, R, G, T, G, G]
formulas_song = [(1.0, p, 0.0) for b in bars for p in b]
if __name__ == "__main__":
    for name, s in (("song 1, lines found", song1), ("song 2, lines found", song2), ("song 3a, lines found", song3a)):
        c = cut(flatten(s)); print(f"==== {name}: {len(c)} lines (written {len(s)})"); check(c, name)
    c = cut(formulas_song); print(f"==== formulas' BUILD song: {len(c)} line(s) found, lengths {[len(l) for l, r in c]}")
    from open_load import load
    o, stz, H, om, pk, lag, Ts = load(c)
    print(f"   no note carries an end-sign (all lengths one kind, no silence): one group open {Ts:.0f} s; held {H:.1f} slot-s; "
          f"mean load {om:.2f}; stanzas {stz}. Formulas' own listener is told units in doublings and finds the bar by least cost.")
