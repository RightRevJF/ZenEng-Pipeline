"""Checks 2 and 3 of equations_known.py's expectations (committed before this ran). Made-up songs and the solver's own."""
import copy, random, sys
import numpy as np
sys.path.insert(0, "/tmp/yard")
import path_test as PT
import equations as E

SCALE = [0, 2, 4, 5, 7, 9, 11]


def repitch(song, rng):
    """research vectors' F2: every note moved to another note of the scale on the same tune rung and with the same
    chord-tone status, where there is one (so every distance is the same)."""
    out = copy.deepcopy(song); key = song["key"]
    for sec in out["sections"]:
        chords = sec.get("chords") or [[] for _ in sec["lines"]]
        for li, (ln, chs) in enumerate(zip(sec["lines"], chords)):
            bounds, a = [], 0.0
            for d, r in chs: bounds.append((a, a + d, r)); a += d
            new, u = [], 0.0
            for d, m in ln:
                if m is not None:
                    r = next((rr for (a0, a1, rr) in bounds if a0 - 1e-9 <= u < a1 - 1e-9), None)
                    d7 = E._degree(m, key) % 7
                    rung = min(d7, 7 - d7); ct = (d7 - (r or 0)) % 7 in (0, 2, 4)
                    c = [x for x in range(7) if x != d7 and min(x, 7 - x) == rung and ((x - (r or 0)) % 7 in (0, 2, 4)) == ct]
                    if c:
                        x = rng.choice(c)
                        m = m + (SCALE[x] - SCALE[d7])
                new.append((d, m)); u += d
            sec["lines"][li] = new
    return out


if __name__ == "__main__":
    rng = random.Random(2222)
    songs = PT.songs(40)
    for known in (0, 1):
        E.KNOWN = known
        q0 = np.array([E.Q(s) for s in songs])
        rp = [repitch(s, random.Random(5 + i)) for i, s in enumerate(songs)]
        q1 = np.array([E.Q(s) for s in rp])
        print(f"KNOWN = {known}: 40 made-up songs Q {q0.mean():.3f} (sd {q0.std():.3f});  re-pitched within rungs: identical on {np.mean(abs(q1 - q0) < 1e-9):.2f}, lowered on {np.mean(q1 < q0 - 1e-9):.2f}, median change {np.median(q1 - q0) / q0.std():+.2f} sd")
        r = random.Random(77)
        both_ge = up_one = up_more = n = lower_one = 0
        for i in range(20):
            s = E.write("ABABCB", 7000 + i, key=i % 5); base = E.Q(s)
            for _ in range(150):
                kind = r.choice("AB")
                idx = [k for k, sec in enumerate(s["sections"]) if sec["kind"] == kind]
                l = r.randrange(len(s["sections"][idx[0]]["lines"])); j = r.randrange(len(s["sections"][idx[0]]["lines"][l]))
                d, m = s["sections"][idx[0]]["lines"][l][j]
                deg = E._degree(m, s["key"]) + r.choice((-2, -1, 1, 2))
                m2 = 60 + s["key"] + 12 * ((m - 60 - s["key"]) // 12 + deg // 7) + E.SCALE[deg % 7]
                which = r.choice(idx)

                def changed(targets):
                    t = {**s, "sections": [dict(sec, lines=[list(x) for x in sec["lines"]]) for sec in s["sections"]]}
                    for k in targets: t["sections"][k]["lines"][l][j] = (d, m2)
                    return E.Q(t)
                a, b = changed([which]) - base, changed(idx) - base
                n += 1; both_ge += b >= a; lower_one += a < 0
                if a > 0: up_one += 1; up_more += b > a
        print(f"   copies: of {n} single-note changes on 20 written songs, one copy alone lowers Q on {lower_one / n:.2f}; 'every copy' reads at or above 'one copy' on {both_ge / n:.2f};"
              f" of the {up_one} that raise Q in one copy, every copy raises it more on {up_more / max(up_one, 1):.2f}")
