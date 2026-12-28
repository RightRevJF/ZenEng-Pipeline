"""K1 to K4 of LOOKBACK_without_tank.md (f5f4c661, before any count), counted once as written, as the maintainer
admitted at 22:04; the strict end rule is the forecast's, the variant (an end where a line end is the likelier label)
beside it, both declared before this count. On the 11 certified tunes; each counts twice (bound off and 17), as in
doubt_bounded_R4. The listener without look-back (tank_listener, pipe off = the listener that stands) beside."""
import io, contextlib, time
with contextlib.redirect_stdout(io.StringIO()):
    import lookback_listener as L
    import tank_listener as T
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
    from one_way_frame import song7
from doubt_bounded_R4 import CERT
tot = {"none": 0, "strict": 0, "likelier": 0}; k3 = {"strict": True, "likelier": True}; rows = {}
for name, (cl, cf) in CERT.items():
    nts = flat(sing(song7, 0, 1)) if name == "song 7" else flat(sing(render(name.rstrip("u"), not name.endswith("u")), 0, 1))
    t0 = time.time(); b = T.listen(nts, pipe=False); out = {"none": b}
    for r in ("strict", "likelier"): out[r] = L.listen(nts, end_rule=r)
    row = f"{name:7s} certified lines {cl}"
    for r in ("none", "strict", "likelier"):
        ln = [x + 1 for x in out[r]["lines"]]; ok = ln == cl; tot[r] += 2 * ok
        extra = f", ends heard {[x + 1 for x in out[r]['ends_heard']]}, guarded {out[r]['guarded']}" if r != "none" else ""
        if r != "none": k3[r] = k3[r] and out[r]["bits"] <= b["bits"] + 1e-9
        row += f" | {r}: lines {ln} {'=' if ok else 'x'} ({out[r]['bits']:.2f} bits{extra})"
    rows[name] = out; print(row + f" ({time.time()-t0:.0f}s)", flush=True)
k1 = {r: all([x + 1 for x in rows[nm][r]["lines"]] == [4, 8, 12, 16] for nm in ("ABCAu", "ABCBu", "ABCCu")) for r in ("strict", "likelier")}
k4 = {r: [x + 1 for x in rows["ABCDu"][r]["lines"]] != CERT["ABCDu"][0] for r in ("strict", "likelier")}
print(f"K1 (marked 'made knowing the cuts'): unmarked ABCA, ABCB, ABCC get lines 4 8 12 16: strict {k1['strict']}, likelier {k1['likelier']}")
print(f"K2: line ends equal to the certified in at least 18 of 22: strict {tot['strict']}/22, likelier {tot['likelier']}/22 (without look-back {tot['none']}/22)")
print(f"K3: never dearer than without look-back: strict {k3['strict']}, likelier {k3['likelier']}")
print(f"K4: unmarked ABCD not mended: strict {k4['strict']}, likelier {k4['likelier']}")
