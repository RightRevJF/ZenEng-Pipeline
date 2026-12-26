"""Research vectors, Job B, 24 Dec: are the LINES found, or told? Until now every script took the song already cut
into lines (open_load.lines_of). Here the song is one stream of notes and rests; a line may end only where a sign of an
end falls on the note itself (ONE_PAGE line 5): the note outlasts the median (as kinds), or a silence of at least the
median follows. Found ends are compared with the written ones. Made-up songs only."""
import math, statistics as st
from one_page_check import song1, song2, song3a, kinds
def stream(song):
    out = []
    for ln, r in song:
        for i, (d, p) in enumerate(ln): out.append((d, p, r if i == len(ln) - 1 else 0.0, i == len(ln) - 1))
    return out
def found_ends(song):
    s = stream(song); kl = kinds([d for d, _, _, _ in s])
    q = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    med = st.median([q(d) for d, _, _, _ in s])
    return [i for i, (d, p, r, e) in enumerate(s) if q(d) > med or r >= med], [i for i, x in enumerate(s) if x[3]]
if __name__ == "__main__":
    for name, song in (("song 1", song1), ("song 2", song2), ("song 3a", song3a)):
        f, w = found_ends(song); hit = sorted(set(f) & set(w)); miss = sorted(set(w) - set(f)); extra = sorted(set(f) - set(w))
        print(f"{name}: written line ends at notes {[i + 1 for i in w]}; found {[i + 1 for i in f]}; "
              f"agree {len(hit)}/{len(w)}; missed {[i + 1 for i in miss]}; extra {[i + 1 for i in extra]}")
