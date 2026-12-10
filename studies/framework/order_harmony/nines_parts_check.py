"""nines_parts_check.py: reads a record's arrangement against NINES_PARTS.md's rules 1 to 6 (songwriting session, 9 Dec 2026).

A design check, not evidence: the rules were read off the three nines, so the nines pass by construction. Its use is to hold the next
song's build to its designed arrangement, and to show where a drawn arrangement (songs 70, 76) falls short.

    python3 nines_parts_check.py <record.json> [--key Dm] [--turn 55=D]
"""
import sys, os, json, statistics, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oh_measures as O

DRUMS = ("drums", "perc", "percussion")


def table(R):
    secs = R.sections(); starts = [ns[0]["on"] for _, ns in secs]
    end = R.bars[-1][1]; bounds = starts[1:] + [end]
    T = collections.OrderedDict()
    for name, evs in R.parts.items():
        if not isinstance(evs, list) or not evs: continue
        row = []
        for i, (s, _) in enumerate(secs):
            a, z = starts[i], bounds[i]
            nb = max(1, R.bar_of(z - 1) - R.bar_of(a) + 1)
            ev = [e for e in evs if a <= e["on"] < z and e.get("dur", 0) > 0 and e.get("p")]
            med = statistics.median(p for e in ev for p in e["p"]) if ev else None
            row.append((len(ev) / nb, med))
        T[name] = row
    return secs, starts, end, T


def check(R):
    secs, starts, end, T = table(R)
    kinds = [R.kind(s) for s, _ in secs]; n = len(secs)
    pos = [(s - starts[0]) / (end - starts[0]) for s in starts]
    present = {p: [r[0] >= 0.3 for r in row] for p, row in T.items()}
    mean = {p: statistics.mean(r[0] for r in row if r[0] > 0) if any(r[0] > 0 for r in row) else 0 for p, row in T.items()}
    out = {}
    # 1 a bed (>= 4 attacks a bar) and at least one colour (<= 2 a bar, present in 2 sections or more)
    out["1 bed and colours"] = any(v >= 4 for v in mean.values()) and any(0 < mean[p] <= 2 and sum(present[p]) >= 2 for p in T)
    # 2 the entry ladder: two entries or more after the first section, the last between 30% and 60% of the song
    first = {p: next((i for i, x in enumerate(present[p]) if x), None) for p in T}
    entries = [i for i in first.values() if i not in (None, 0)]
    out["2 entry ladder"] = len(entries) >= 2 and 0.3 <= pos[max(entries)] <= 0.6 if entries else False
    # 3 every chorus after a verse is denser (10% more attacks a bar, all parts) or has a part the verse lacks
    ok3 = []
    for i in range(1, n):
        if kinds[i] == "chorus" and kinds[i - 1] in ("verse", "pre"):
            tot = lambda j: sum(T[p][j][0] for p in T)
            ok3.append(tot(i) >= 1.1 * tot(i - 1) or any(present[p][i] and not present[p][i - 1] for p in T))
    out["3 every chorus lifts"] = bool(ok3) and all(ok3)
    # 4 one colour in for choruses, out for verses (after its entry), in two thirds of verse-chorus pairs or more
    ok4 = False
    for p in T:
        if p in DRUMS or mean[p] > 2.5: continue
        pairs = [(i - 1, i) for i in range(1, n) if kinds[i] == "chorus" and kinds[i - 1] == "verse" and first[p] is not None and i - 1 >= first[p] - 1]
        if len(pairs) >= 2:
            good = sum(T[p][c][0] >= 0.8 and T[p][v][0] <= 0.3 for v, c in pairs)
            if good / len(pairs) >= 2 / 3: ok4 = True
    out["4 a colour in and out"] = ok4
    # 5 a change at the turn of a new kind: a bed part falls to a fifth of its level, or a part present before and after moves its median 5 semitones
    ti = kinds.index("bridge") if "bridge" in kinds else (n - 1 - kinds[::-1].index("chorus") if "chorus" in kinds else None)
    ok5 = False
    if ti:
        for p, row in T.items():
            (a, ma), (b, mb) = row[ti - 1], row[ti]
            if mean[p] >= 4 and a > 0 and b <= 0.2 * a: ok5 = True
            if ma is not None and mb is not None and a > 0.3 and b > 0.3 and abs(mb - ma) >= 5: ok5 = True
    out["5 a new kind of change at the turn"] = ok5
    # 6 the end thins: the last section's attacks a bar under the one before, or the bass median down 3 semitones
    tot = lambda j: sum(T[p][j][0] for p in T)
    bass = next((p for p in T if "bass" in p.lower()), None)
    ok6 = n >= 2 and (tot(n - 1) < tot(n - 2) or (bass and T[bass][n - 1][1] is not None and T[bass][n - 2][1] is not None
                                                     and T[bass][n - 1][1] <= T[bass][n - 2][1] - 3))
    out["6 the end thins"] = bool(ok6)
    return out, (secs, T)


if __name__ == "__main__":
    a = sys.argv[1:]; key = a[a.index("--key") + 1] if "--key" in a else None; turns = {}
    for i, x in enumerate(a):
        if x == "--turn": b, k = a[i + 1].split("="); turns[int(b)] = k
    R = O.Rec(O.load(a[0]), key, turns or None)
    res, (secs, T) = check(R)
    print("part     " + " ".join(f"{s[:7]:>8s}" for s, _ in secs))
    for p, row in T.items(): print(f"{p[:8]:8s} " + " ".join(f"{x:4.1f}@{int(m):<3d}" if m is not None else "     .  " for x, m in row))
    for k, v in res.items(): print(("PASS " if v else "fail ") + k)
    print(f"{sum(res.values())} of {len(res)}")
