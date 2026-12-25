"""Research vectors, Job B, 25 Dec: the frame made one-way. The wrappers take the frame (pitch classes as peaks at
20 cents) from the whole tune before listening, which formulas' and test songs' readings rightly called not one-way.
Here each note is placed on the frame heard SO FAR: its step is its class's rank among the classes heard up to and
including it (octaves folded, the octave counted from the first note). Then the line ends are found as before
(the_return.cut_with_return) and compared with the whole-tune frame's. Songs 1, 2, 4 and 5 as sound (major frame).
Touches no wrapper. Made-up songs only."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    from the_frame_check import in_cents, to_steps, MAJOR, classes
    from the_return import cut_with_return
    from one_page_check import song1, song2, song4
    from online_signs import song5
def one_way_steps(sc):
    flat = [(d, c, r if j == len(ln) - 1 else 0.0) for ln, r in sc for j, (d, c) in enumerate(ln)]
    out, base = [], flat[0][1]
    for i, (d, c, r) in enumerate(flat):
        cl = classes([x[1] for x in flat[:i + 1]])
        k = min(range(len(cl)), key=lambda j: min(abs(c % 1200 - cl[j]), 1200 - abs(c % 1200 - cl[j])))
        octv = math.floor((c - base) / 1200 + 0.5)
        out.append((d, 1 + k + len(cl) * octv, r))
    return out
for name, s in (("song 1", song1), ("song 2", song2), ("song 4", song4), ("song 5", song5)):
    sc = in_cents(s, MAJOR)
    whole, cl = to_steps(sc); wstream = [(d, p, r if j == len(ln) - 1 else 0.0) for ln, r in whole for j, (d, p) in enumerate(ln)]
    ow = one_way_steps(sc)
    la, wa = cut_with_return(wstream); lb, wb = cut_with_return(ow)
    ends = lambda L: [sum(len(l) for l, r in L[:j + 1]) for j in range(len(L))]
    same = ends(la) == ends(lb)
    print(f"{name}: whole-tune frame {len(la)} lines, ends after notes {ends(la)}; one-way frame {len(lb)} lines"
          + ("; the same ends" if same else f", ends after notes {ends(lb)}: DIFFER"))
