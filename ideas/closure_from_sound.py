"""Research vectors, 27 Dec (the writer's word of 08:08, item 3; the maintainer's 05:10 and 06:12): the closure count
FROM SOUND. Made-up tunes only. Each pattern (A B C A, A B C B, A B C C, A B C D, A A A A, and the later returns) is
sung as notes: each letter is a 4-note line of its own (distinct contours in a major frame, sung within +-12 cents).
Two renderings: (i) each line ends on a long note (two beats); (ii) every note one beat, so the one rule has no sign.
The lines are FOUND by one_listener_cut.cut (the one rule: tracked beat with open level, running-mean classes,
figure-level units, learned signs, nothing told, the tie rule), never handed over. Each found line is named by its
notes (identical (class, kind) tuples get the same letter). Then the phrase-level load after each found line, Open +
Pending, with and without the bound of 17 bits, is read by formulas' one_state_closure_load (its run(), on the letters
found), so that the two counts are the same quantity. Touches no gated file."""
import io, contextlib, sys, importlib.util
sys.path.insert(0, "/tmp/fref")
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    from the_return_cents_noise import sing, flat
    spec = importlib.util.spec_from_file_location("CL", "/tmp/fref/one_state_closure_load.py"); CL = importlib.util.module_from_spec(spec); spec.loader.exec_module(CL)
LINES = {"A": [1, 3, 5, 4], "B": [6, 5, 3, 2], "C": [2, 4, 6, 5], "D": [7, 6, 4, 3], "E": [3, 2, 4, 1], "F": [5, 7, 6, 8], "G": [4, 5, 2, 3]}
def render(pat, marked):
    return [([(1.0, p) for p in LINES[c][:-1]] + [(2.0 if marked else 1.0, LINES[c][-1])], 0.0) for c in pat]
def found(pat, marked):
    nts = flat(sing(render(pat, marked), 0, 1)); ends, w = M.cut(nts); sym = M.features_open(nts)[0]
    segs, a = [], 0
    for e in ends: segs.append(tuple(sym[a:e + 1])); a = e + 1
    names, out = {}, ""
    for s in segs: names.setdefault(s, chr(65 + len(names))); out += names[s]
    return out, [len(s) for s in segs]
def load_line(pat, CH):
    r = CL.run(pat, CH); return [x[2] for x in r], r[-1][3]
if __name__ == "__main__":
    for marked in (True, False):
        print(f"\n==== lines {'ending on a long note' if marked else 'all notes one beat (no sign)'}")
        for pat in ("ABCA", "ABCB", "ABCC", "ABCD", "AAAA", "ABCDA", "ABCDEA", "ABCDEFA", "ABCDEFG"):
            got, lens = found(pat, marked)
            row = f"{pat:8s} lines found {got:8s} (lengths {lens})"
            for CH in (None, 17.0):
                L, best = load_line(got, CH)
                fall = L[-2] - L[-1] if len(L) > 1 else float('nan')
                row += f" | bound {'none' if CH is None else '17'}: load {' '.join(f'{x:.2f}' for x in L)}; fall at the last line {fall:+.2f}"
            print(row)
