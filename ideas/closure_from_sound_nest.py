"""The writer's closure count again, with the lines found by the nest-joined instrument (one_listener_instrument_nest
.listen, bound 17: line ends apart from figure cuts) instead of one_listener_cut.cut. Otherwise as closure_from_sound.py:
made-up 4-note lines, sung; found lines named by their notes; the load read by formulas' one_state_closure_load.run."""
import io, contextlib, sys
sys.path.insert(0, "/tmp/fref")
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    import one_listener_instrument_nest as N
    from one_listener_instrument_nest import listen
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render, load_line
def found(pat, marked):
    nts = flat(sing(render(pat, marked), 0, 1)); ends = listen(nts, 17.0, B=BEAM)[0]; sym = M.features_open(nts)[0]
    segs, a = [], 0
    for e in ends: segs.append(tuple(sym[a:e + 1])); a = e + 1
    names, out = {}, ""
    for s in segs: names.setdefault(s, chr(65 + len(names))); out += names[s]
    return out, [len(s) for s in segs]
import sys
N.KEYED = len(sys.argv) > 1; N.PER = int(sys.argv[1]) if N.KEYED else 4; BEAM = int(sys.argv[2]) if N.KEYED else 128
print(f'search: keyed {N.KEYED}, per place {N.PER}, beam {BEAM}')
for marked in (True, False):
    print(f"\n==== lines {'ending on a long note' if marked else 'all notes one beat (no sign)'}", flush=True)
    for pat in ("ABCA", "ABCB", "ABCC", "ABCD", "AAAA", "ABCDA", "ABCDEA", "ABCDEFA", "ABCDEFG"):
        got, lens = found(pat, marked); row = f"{pat:8s} lines found {got:8s} (lengths {lens})"
        for CH in (None, 17.0):
            L, best = load_line(got, CH); fall = L[-2] - L[-1] if len(L) > 1 else float('nan')
            row += f" | bound {'none' if CH is None else '17'}: fall at the last line {fall:+.2f}"
        print(row, flush=True)
