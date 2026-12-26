"""Research vectors, 25 Dec: "long" against the beat already found from seconds (the_beat_check.find_beat), not a
third rule. A note is long if its length kind is longer than the beat found from the notes heard so far. Read one-way,
note by note, on songs 1-7 at 0.5 s a beat; counted as in long_sign_revisions. Touches no wrapper, runs on no instrument."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    from one_page_check import kinds
    from the_beat_check import find_beat
    from long_sign_revisions import calls
    from one_way_frame import song1, song2, song4, song5, song6, song7
SEC = 0.5
def secs(song): return [([(d * SEC, p) for d, p in ln], r * SEC) for ln, r in song]
def partial(song, t):
    out, n = [], 0
    for ln, r in song:
        if n + len(ln) <= t: out.append((ln, r)); n += len(ln)
        else: out.append((ln[:t - n], 0.0)); break
    return [x for x in out if x[0]]
def calls_pulse(song_s, t):
    part = partial(song_s, t); ds = [d for ln, r in part for d, p in ln]
    if len(ds) < 3: return [False] * len(ds)
    (_, P, _, _), _ = find_beat(part); kl = kinds(ds); q = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    return [q(d) > P * 1.05 for d in ds]
for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
    ss = secs(s); n = sum(len(ln) for ln, r in s); first, rev = {}, 0
    for t in range(1, n + 1):
        for i, v in enumerate(calls_pulse(ss, t)):
            if i not in first: first[i] = v
            elif v != first[i]: rev += 1; first[i] = v
    fin = calls_pulse(ss, n); med = calls([d for ln, r in s for d, p in ln], "median")
    print(f"song {name}: against the found beat {rev} revisions, {sum(fin)} long; agrees with the median at the end: {fin == med}")
