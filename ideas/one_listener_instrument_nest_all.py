"""The nest-joined instrument (one_listener_instrument_nest.listen) on all six made-up songs, bound off and 17;
line ends and figure cuts counted apart, against the module's ends."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    from one_listener_instrument_nest import listen
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
    nts = flat(sing(s, 0, 1)); A = set(M.cut(nts)[0])
    for bound in (None, 17.0):
        L, Fc, b = listen(nts, bound)
        print(f"song {name}, bound {bound}: line ends {len(A & set(L))}/{len(A)} of the module's, +{len(set(L) - A)}; "
              f"{len(Fc)} figure cuts ({len(A & set(Fc))} of them at module ends); {b:.1f} bits", flush=True)
