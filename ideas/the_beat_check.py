"""Research vectors, Job B, 24 Dec: the beat found, not told. Gaps between onsets are first heard as their kinds. Songs are given as onsets and lengths in SECONDS at a
tempo the listener is not told. Candidate levels are multiples k = 1, 2, 3, 4, 6, 8 of the tatum (the shortest gap
between onsets). A level's score = (share of onsets within 5% of its grid) x (test songs' home weight
w(P) = exp(-(log2(P/0.6))^2 / 2)). The beat is the best level; lengths are then counted in found beats and every
quantity is re-run. TOLD: the home rate 0.6 s and its width (test songs'), the 5% grid tolerance (named)."""
import math, io, contextlib
import statistics as st
from one_page_check import song1, song2, song3a, check, kinds
def w(P, home=0.6): return math.exp(-(math.log2(P / home)) ** 2 / 2)
def in_seconds(song, bpm):
    q = 60 / bpm; return [([(d * q, p) for d, p in ln], r * q) for ln, r in song]
def find_beat(song_s):
    on, t = [], 0.0
    for ln, r in song_s:
        for d, p in ln: on.append(t); t += d
        t += r
    gaps = [b - a for a, b in zip(on, on[1:]) if b - a > 1e-6]
    kc = kinds(gaps)                                        # gaps are heard as their kinds (ONE_PAGE line 4)
    near = lambda g: min(kc, key=lambda c: abs(math.log2(g / c)))
    grp = {}
    for g in gaps: grp.setdefault(near(g), []).append(g)
    cen = {c: st.median(v) for c, v in grp.items()}
    hg = [cen[near(g)] for g in gaps]; on = [on[0]] + [on[0] + sum(hg[:i + 1]) for i in range(len(hg))]
    tat = min(hg)
    best = None
    for k in (1, 2, 3, 4, 6, 8):
        P = k * tat
        fit = sum(1 for o in on if min((o - on[0]) % P, P - (o - on[0]) % P) <= 0.05 * P) / len(on)
        sc = fit * w(P)
        if best is None or sc > best[0]: best = (sc, P, k, fit)
    return best, tat
def in_beats(song_s, P): return [([(round(d / P, 6), p) for d, p in ln], round(r / P, 6)) for ln, r in song_s]
def quiet(song):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): check(song, "x")
    keep = ("unit", "kinds of length", "rules", "account", "arrow")
    out = []
    for l in buf.getvalue().splitlines():
        if "unit =" in l: out.append("unit = " + l.split("unit =")[1].strip())
        elif l.startswith(keep): out.append(l[:110])
    return out
if __name__ == "__main__":
    for name, song in (("song 1", song1), ("song 2", song2), ("song 3a", song3a)):
        ref = quiet(song)
        for bpm in (60, 120, 180):
            (sc, P, k, fit), tat = find_beat(in_seconds(song, bpm))
            written = 60 / bpm; got = in_beats(in_seconds(song, bpm), P)
            same = quiet(got) == ref
            print(f"{name} at {bpm} bpm (written beat {written:.3f} s): tatum {tat:.3f} s; beat found {P:.3f} s (= {P/written:g} written beats; "
                  f"onsets on it {fit:.0%}, w {w(P):.2f}); every rhythm quantity as when the beat was told: {same}")
            if not same:
                for a, b in zip(ref, quiet(got)):
                    if a != b: print(f"     told: {a}\n     found: {b}")
