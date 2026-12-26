"""Research vectors, 26 Dec (ORDER_one_listener; formulas' open question (a)): the alphabet a move is read in, chosen
by the one rule. The one rule of the_one_rule4 is run twice on each song: with a figure's shape as the STEPS between
the classes heard (a move along the scale is free), and as the INTERVALS IN CENTS between the snapped classes (an exact
transposition is free; a move that turns a half step into a whole step is not the same figure). Each costs its bits
plus one bit for which alphabet (log2 2); the cheaper is the listener's. Touches no gated file."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import the_one_rule as R
    import the_one_rule4 as R4
    from the_one_rule2 import weights_prior
    from the_return_revised import classes_at, resnap
    from the_cut_after import cut_after
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
def cents_shape_factory(notes):
    sn = resnap(notes, classes_at(notes)); cl = sorted(classes_at(notes))
    # map (class index, kind) back to the snapped cents of that class, octave kept from the note
    def shp(f):
        return (tuple(round(cl[b[0]] - cl[a[0]]) % 1200 for a, b in zip(f, f[1:])), tuple(x[1] for x in f))
    return shp
def run(notes, alphabet):
    steps_shape = R4.shape
    if alphabet == "cents": R4.shape = cents_shape_factory(notes)
    try:
        e, w, c = R4.one_rule4(notes)
    finally:
        R4.shape = steps_shape
    return e, c + 1.0
if __name__ == "__main__":
    print("per song: ends and bits (+1 bit for the alphabet) with moves read in steps / in cents; the cheaper chosen")
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        nts = flat(sing(s, 0, 1)); A = set(cut_after(nts)[0])
        es, cs = run(nts, "steps"); ec, cc = run(nts, "cents")
        ch = "steps" if cs < cc else "cents" if cc < cs else "tie"
        sh = lambda e: f"{len(A & set(e))}/{len(A)} shared, {len(set(e) - A)} extra"
        print(f"song {name}: steps {[x + 1 for x in es]} {cs:.1f} bits ({sh(es)}) | cents {[x + 1 for x in ec]} {cc:.1f} bits ({sh(ec)}) | chosen: {ch}")
