"""Build check only (no forecast row): two made-up tunes with no line repeated (E F G and G F E), marked and unmarked:
it runs, and the final price with look-back is never above the price without it (K3's property, as a build check)."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import lookback_listener as L
    import tank_listener as T
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
for pat in ("EFG", "GFE"):
    for m in (True, False):
        nts = flat(sing(render(pat, m), 0, 1)); a = L.listen(nts); b = T.listen(nts, pipe=False)
        print(f"{pat} {'marked' if m else 'unmarked'}: runs; with look-back {a['bits']:.2f} <= without {b['bits']:.2f}: {a['bits'] <= b['bits'] + 1e-9}; ends heard {len(a['ends_heard'])}; guarded {a['guarded']}", flush=True)
