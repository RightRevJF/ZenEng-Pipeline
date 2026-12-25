"""Research vectors, Job B, 24 Dec: the return as an end-sign found from the notes. A line that began with a figure
(its first K notes: their steps and their lengths as kinds) ends where that figure begins again; the end is certain only
once the return's K notes have sounded (the one cause: commit when the notes allow, never before). Long notes and
silences still end lines as before. K = 3 (two steps), a named choice. Made-up songs only."""
import math, statistics as st
from one_page_check import song1, song2, check, kinds
from found_lines import flatten, formulas_song
K = 3
def cut_with_return(notes):
    kl = kinds([d for d, _, _ in notes]); q = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    med = st.median([q(d) for d, _, _ in notes])
    fig = lambda i: tuple((notes[i + j + 1][1] - notes[i + j][1]) for j in range(K - 1)) + tuple(q(notes[i + j][0]) for j in range(K))
    ends, why, s, i = [], [], 0, 0
    while i < len(notes):
        d, p, r = notes[i]
        if q(d) > med or r >= med:
            ends.append(i); why.append("long" if q(d) > med else "silence"); s = i + 1
        elif i + K < len(notes) + 0 and i + 1 > s + K - 1 and i + K <= len(notes) - 0 and s + K <= len(notes) and i + 1 + K <= len(notes) and fig(i + 1) == fig(s):
            ends.append(i); why.append("return"); s = i + 1
        i += 1
    if not ends or ends[-1] != len(notes) - 1: ends.append(len(notes) - 1); why.append("the end")
    lines, a = [], 0
    for e in ends: lines.append(([(notes[j][0], notes[j][1]) for j in range(a, e + 1)], notes[e][2])); a = e + 1
    return lines, why
if __name__ == "__main__":
    for name, n in (("song 1", flatten(song1)), ("song 2", flatten(song2)), ("formulas' BUILD song", formulas_song)):
        lines, why = cut_with_return(n)
        print(f"==== {name}: {len(lines)} lines, lengths {[len(l) for l, r in lines]}, ended by {why}")
        if name.startswith("formulas"):
            at = [sum(len(l) for l, r in lines[:j + 1]) for j in range(len(lines))]
            print(f"   cuts after notes {at}; on formulas' 4-note bar lines (BUILD_3): {sum(1 for a in at if a % 4 == 0)}/{len(at)}")
            # open load with the return's commit: a line ended by a return is certain K notes into the return
            sec = 0.5; starts = [0] + at[:-1]
            held = sum(((at[j] + K if why[j] == "return" else at[j]) - starts[j]) for j in range(len(lines))) * sec
            print(f"   open load with the return as the sign: held {held:.1f} slot-s, mean {held / (64 * sec):.2f} "
                  f"(with no sign at all, as one line: 64.0 slot-s); open_load.py does not yet take the return, so the "
                  f"other quantities are not read here")
