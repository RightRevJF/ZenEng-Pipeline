"""Research vectors, 25 Dec: why song 2's ends are revised 15 times a singing in the_return_revised. Which notes are
called long (and so end lines) depends on a yardstick learned from the notes heard so far. Two yardsticks are read
one-way, note by note, on songs 1-7, sung clean: (a) the median kind heard so far (as in the Job B cut scripts);
(b) the commonest kind heard so far (the mode, the song's running pulse). Counted: notes whose long/not-long call
changes after they were first called (revisions), and whether the final calls agree with the whole-song yardstick.
Touches no wrapper, runs on no instrument."""
import io, contextlib, math, statistics as st
from collections import Counter
with contextlib.redirect_stdout(io.StringIO()):
    from one_page_check import kinds
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
def calls(ds, rule):
    kl = kinds(ds); q = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    qs = [q(d) for d in ds]
    y = st.median(qs) if rule == "median" else Counter(qs).most_common(1)[0][0]
    return [x > y for x in qs]
def revisions(ds, rule):
    first, rev = {}, 0
    for t in range(1, len(ds) + 1):
        c = calls(ds[:t], rule)
        for i, v in enumerate(c):
            if i not in first: first[i] = v
            elif v != first[i]: rev += 1; first[i] = v
    return rev, calls(ds, rule)
for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
    ds = [d for d, c, r in flat(sing(s, 0, 1))]
    rm, cm = revisions(ds, "median"); ro, co = revisions(ds, "mode")
    print(f"song {name}: {len(ds)} notes; median yardstick {rm} revisions, {sum(cm)} long; "
          f"commonest-kind yardstick {ro} revisions, {sum(co)} long; the two agree on the whole song: {cm == co}")
