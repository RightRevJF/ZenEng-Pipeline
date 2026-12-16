"""nines_parts_check.py: reads a record's arrangement against NINES_PARTS.md's rules 1 to 6 (songwriting session, 9 Dec 2026).

A design check, not evidence: the rules were read off the three nines, so the nines pass by construction. Its use is to hold the next
song's build to its designed arrangement, and to show where a drawn arrangement (songs 70, 76) falls short.

    python3 nines_parts_check.py <record.json> [--key Dm] [--turn 55=D] [--coded-9dec]

Rules 4 to 6 mended 15 Dec (test songs, NINES_PARTS_coded_form.md; songwriting's yes, 19:50), from the next song on:
  4 is "n/a" where no colour has two verse-to-chorus pairs after its entry (k of n applicable), not a miss;
  5 reads the turn by runs of 2 bars: a bed part at a fifth of its level before the turn in any run passes;
  6 reads the end either way: the last sung section (up to its last sung note) against the one before, or the bars after the
    last sung note (an Outro or Tag) against the last sung section.
--coded-9dec gives the 9 Dec coded form, to reproduce a past reading. Past readings stand as read.
"""
import sys, os, json, statistics, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oh_measures as O

DRUMS = ("drums", "perc", "percussion")
CODED_9DEC = "--coded-9dec" in sys.argv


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
    if CODED_9DEC:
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
    else:
        # 4 (mended): as coded, but n/a when no colour has two verse-to-chorus pairs after its entry
        ok4, applicable = False, False
        for p in T:
            if p in DRUMS or mean[p] > 2.5: continue
            pairs = [(i - 1, i) for i in range(1, n) if kinds[i] == "chorus" and kinds[i - 1] == "verse" and first[p] is not None and i - 1 >= first[p] - 1]
            if len(pairs) >= 2:
                applicable = True
                good = sum(T[p][c][0] >= 0.8 and T[p][v][0] <= 0.3 for v, c in pairs)
                if good / len(pairs) >= 2 / 3: ok4 = True
        out["4 a colour in and out"] = ok4 if applicable else None
        # 5 (mended): the turn read by runs of 2 bars
        ti = kinds.index("bridge") if "bridge" in kinds else (n - 1 - kinds[::-1].index("chorus") if "chorus" in kinds else None)
        ok5 = False
        if ti:
            bounds = starts[1:] + [end]
            b0, b1 = R.bar_of(starts[ti]), R.bar_of(bounds[ti] - 1)
            for p, row in T.items():
                (a, ma), (b, mb) = row[ti - 1], row[ti]
                if ma is not None and mb is not None and a > 0.3 and b > 0.3 and abs(mb - ma) >= 5: ok5 = True
                if mean[p] >= 4 and a > 0:
                    per = collections.Counter(R.bar_of(e["on"]) for e in R.parts[p] if e.get("dur", 0) > 0 and e.get("p"))
                    for k in range(b0, max(b0, b1 - 1) + 1):
                        run = [per[x] for x in (k, k + 1) if x <= b1]
                        if run and sum(run) / len(run) <= 0.2 * a: ok5 = True
        out["5 a new kind of change at the turn"] = ok5
        # 6 (mended): the end thins either way it is read: the last sung section (its bars only up to the last sung note, so an
        # Outro is not merged into it) against the section before; or, where bars follow the last sung note (an Outro or Tag),
        # those bars against the last sung section
        lastsung = R.bar_of(max(x["on"] for x in R.notes))
        bnd = starts[1:] + [end]
        def bars_of(j, cap=None):
            z = R.bar_of(bnd[j] - 1) if cap is None else min(cap, R.bar_of(bnd[j] - 1))
            return list(range(R.bar_of(starts[j]), z + 1))
        parts = [p for p in R.parts if isinstance(R.parts[p], list)]
        def rate(bars_):
            s_ = set(bars_)
            return sum(1 for p in parts for e in R.parts[p] if e.get("dur", 0) > 0 and (e.get("p") or p in DRUMS) and R.bar_of(e["on"]) in s_) / len(bars_) if bars_ else 0.0
        def med(bars_, p):
            s_ = set(bars_); ps = [q for e in R.parts[p] if e.get("dur", 0) > 0 and e.get("p") and R.bar_of(e["on"]) in s_ for q in e["p"]]
            return statistics.median(ps) if ps else None
        bass = next((p for p in T if "bass" in p.lower()), None)
        def thins(later, earlier):
            lo = bass is not None and med(later, bass) is not None and med(earlier, bass) is not None and med(later, bass) <= med(earlier, bass) - 3
            return rate(later) < rate(earlier) or lo
        last = bars_of(n - 1, lastsung)
        okA = n >= 2 and thins(last, bars_of(n - 2))
        tail = list(range(lastsung + 1, len(R.bars)))
        okB = bool(tail) and thins(tail, last)
        out["6 the end thins"] = bool(okA or okB)
    return out, (secs, T)


if __name__ == "__main__":
    a = sys.argv[1:]; key = a[a.index("--key") + 1] if "--key" in a else None; turns = {}
    for i, x in enumerate(a):
        if x == "--turn": b, k = a[i + 1].split("="); turns[int(b)] = k
    R = O.Rec(O.load(a[0]), key, turns or None)
    res, (secs, T) = check(R)
    print("part     " + " ".join(f"{s[:7]:>8s}" for s, _ in secs))
    for p, row in T.items(): print(f"{p[:8]:8s} " + " ".join(f"{x:4.1f}@{int(m):<3d}" if m is not None else "     .  " for x, m in row))
    for k, v in res.items(): print(("n/a  " if v is None else "PASS " if v else "fail ") + k)
    app = [v for v in res.values() if v is not None]
    print(f"{sum(app)} of {len(app)} applicable" + (f" ({len(res) - len(app)} n/a)" if len(app) < len(res) else ""))
