"""Test songs' R4 and my R1/R2 (both committed before this count): the doubt-bounded listener's likeliest reading
at the end against the certified cheapest reading (certify_short.txt, certify_c_*.txt), on the 16-note certified
tunes; and the most merged states held. Rule: least probable first (test songs); my oldest-first as a second column."""
import io, contextlib, time
with contextlib.redirect_stdout(io.StringIO()):
    from doubt_bounded_listener import listen
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
    from one_way_frame import song7
CERT = {"ABCA": ([4, 8, 12, 16], [2, 6, 10, 14]), "ABCB": ([4, 8, 12, 16], [2, 6, 10, 14]), "ABCC": ([4, 8, 12, 16], [2, 6, 10, 14]),
        "ABCD": ([4, 8, 12, 16], [2, 6, 10, 14]), "AAAA": ([4, 8, 12, 16], []),
        "ABCAu": ([4, 8, 12, 16], [2, 6, 10, 14]), "ABCBu": ([4, 8, 12, 16], [2, 6, 10, 14]), "ABCCu": ([4, 8, 12, 16], [2, 6, 10, 14]),
        "ABCDu": ([4, 6, 8, 12, 14, 16], [2, 10]), "AAAAu": ([8, 16], [4, 12]), "song 7": ([5, 6, 11, 16], [2, 3, 8, 9, 13, 14])}
if __name__ == "__main__":
    same = {"least": 0, "oldest": 0}
    for name, (cl, cf) in CERT.items():
        nts = flat(sing(song7, 0, 1)) if name == "song 7" else flat(sing(render(name.rstrip("u"), not name.endswith("u")), 0, 1))
        row = f"{name:7s} certified lines {cl}"
        for rule in ("least", "oldest"):
            t = time.time(); L, F, b, most, forced = listen(nts, rule=rule); L1 = [x + 1 for x in L]; F1 = [x + 1 for x in F]
            ok = L1 == cl and F1 == cf; same[rule] += ok
            row += f" | {rule}: lines {L1} figs {F1} {'SAME' if ok else 'differs'}; most held {most}; forced {forced} ({time.time()-t:.0f}s)"
        print(row, flush=True)
    print(f"same cuts as certified: least-probable-first {same['least']}/11 tunes ({2*same['least']}/22 cases); oldest-first {same['oldest']}/11")
