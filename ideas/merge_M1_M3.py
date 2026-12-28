"""Assigned by the maintainer 16:07: M1 to M3 of MERGE_RULE_research_vectors.md (committed b0f83de9, before any count),
counted once, as written, after judging research's reading (a8d61c41, 18:31 ET). The merge listener (merge_listener.py,
built 2611dae0) against least probable first (doubt_bounded_listener, the same price and bound), on the 11 certified
tunes x bound off and 17 = 22 cases; the bound of log2 N + max Open <= 17 is the same in both (the "bound off" cases
read the same object: as in doubt_bounded_R4.py, each certified tune counts twice)."""
import io, contextlib, time
with contextlib.redirect_stdout(io.StringIO()):
    import merge_listener as G
    import doubt_bounded_listener as D
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
    from one_way_frame import song7
from doubt_bounded_R4 import CERT
same_m = same_l = 0; m2 = True; m3 = []
for name, (cl, cf) in CERT.items():
    nts = flat(sing(song7, 0, 1)) if name == "song 7" else flat(sing(render(name.rstrip("u"), not name.endswith("u")), 0, 1))
    t = time.time(); a = G.listen(nts); b = D.listen(nts)
    okm = [x + 1 for x in a[0]] == cl and [x + 1 for x in a[1]] == cf; okl = [x + 1 for x in b[0]] == cl and [x + 1 for x in b[1]] == cf
    same_m += 2 * okm; same_l += 2 * okl; m2 = m2 and a[3] <= b[3]
    if a[5] == 0: m3.append((name, a[0] == b[0] and a[1] == b[1]))
    print(f"{name:7s} merge: lines {[x + 1 for x in a[0]]} figs {[x + 1 for x in a[1]]} {'SAME' if okm else 'differs'}, most held {a[3]}, merges {a[5]} | "
          f"least: {'SAME' if okl else 'differs'}, most held {b[3]} ({time.time()-t:.0f}s)", flush=True)
print(f"M1: merge has the certified cuts in {same_m} of 22 (least probable first: {same_l} of 22); forecast 10 +- 1, not more than 11")
print(f"M2: most held under the merge never more than under least probable first: {m2}")
print(f"M3: cases where the bound never binds under the merge: {m3 if m3 else 'none'}")
