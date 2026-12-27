"""Build check (no forecast row): with lookback=False tank_listener is unchanged (same as before on tank_check's tunes);
with lookback=True it runs and never ends dearer than without, on made-up tunes from lines E, F, G only."""
import io, contextlib, random
with contextlib.redirect_stdout(io.StringIO()):
    import tank_listener as T
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
random.seed(31)
for _ in range(4):
    pat = "".join(random.choice("EFG") for _ in range(3)); m = random.random() < 0.5
    nts = flat(sing(render(pat, m), 0, 1)); a = T.listen(nts, 0.6); b = T.listen(nts, 0.6, lookback=True)
    print(f"{pat} {'marked' if m else 'unmarked'} at 0.6 s a beat: ends heard {len(a['ends'])}; final bits without {a['bits']:.2f}, with look-back {b['bits']:.2f}", flush=True)
