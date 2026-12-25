"""Research vectors, Job B, 25 Dec: the arrow made exact. (1) A palindrome (each line its own reverse, the lines in a
symmetric order, no silences) must give an arrow of exactly 1, since its reverse is itself. (2) The arrow on each made-up
song under the written cuts and under the found cuts. Made-up songs only."""
from open_load import load, reverse
from one_page_check import song1, song2, song3a, song4
from found_lines import cut, flatten
def arrow(song): return load(reverse(song)[0])[2] / load(song)[2]
L = [(1, 3), (1, 4), (2, 5), (1, 4), (1, 3)]; M = [(1, 6), (2, 5), (1, 6)]
for name, s in (("palindrome A A A", [(L, 0.0)] * 3), ("palindrome A M A", [(L, 0.0), (M, 0.0), (L, 0.0)])):
    rs = reverse(s)[0]
    print(f"{name}: reverse equals itself {rs == s}; arrow {arrow(s):.3f}")
for name, s in (("song 1", song1), ("song 2", song2), ("song 3a", song3a), ("song 4", song4)):
    print(f"{name}: arrow on the written cuts {arrow(s):.2f}; on the found cuts {arrow(cut(flatten(s))):.2f}")
