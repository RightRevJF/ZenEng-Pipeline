"""Build check only (not tunes_2.json, not any forecast row): (1) with rule=False it equals the listener that stands
(tank_listener pipe off) on E F G / G F E; (2) on a made-up returning tune E F G E, unmarked (lines from closure_from_sound,
on no forecast set of tonight's), it runs and prints where it cut."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import return_cut_listener as R
    import tank_listener as T
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
for pat in ("EFG", "GFE"):
    nts = flat(sing(render(pat, False), 0, 1)); a = R.listen(nts, rule=False); b = T.listen(nts, pipe=False)
    print(pat, "rule off equals the standing listener:", a["lines"] == b["lines"] and a["figs"] == b["figs"] and abs(a["bits"] - b["bits"]) < 1e-9)
nts = flat(sing(render("EFGE", False), 0, 1)); a = R.listen(nts); b = T.listen(nts, pipe=False)
print("EFGE unmarked: with the rule lines", [x + 1 for x in a["lines"]], "figs", [x + 1 for x in a["figs"]], f"{a['bits']:.2f} bits; cuts made at (old start, old end, new start, new end) {a['made']}",
      "| without:", [x + 1 for x in b["lines"]], [x + 1 for x in b["figs"]], f"{b['bits']:.2f}")
