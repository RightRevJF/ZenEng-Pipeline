"""My R1 (committed before this count): on all nine marked closure tunes the doubt-bounded listener's settled line
ends equal the certified cheapest reading's (every 4 notes, as certified on the 16-note ones and on ABCDEA marked;
on the others, the keyed beam's (16, 256) lines, which equal the exact wherever the exact has finished). Also the
unmarked nine, for the record."""
import io, contextlib, time
with contextlib.redirect_stdout(io.StringIO()):
    from doubt_bounded_listener import listen
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
for m in (True, False):
    for pat in ("ABCA", "ABCB", "ABCC", "ABCD", "AAAA", "ABCDA", "ABCDEA", "ABCDEFA", "ABCDEFG"):
        t = time.time(); L, F, b, most, forced = listen(flat(sing(render(pat, m), 0, 1)))
        want = list(range(4, 4 * len(pat) + 1, 4))
        print(f"{pat:8s} {'marked  ' if m else 'unmarked'}: lines {[x + 1 for x in L]} {'= every 4' if [x + 1 for x in L] == want else 'differs'}; figs {[x + 1 for x in F]}; most held {most}; forced {forced} ({time.time()-t:.0f}s)", flush=True)
