"""Dry counts only (no pair made, no key): how many of the ten records would give a late-is-cheaper pair under each of the
three choices offered at 20:49, with every other rule of make_late_pairs.py v2 unchanged. For the choice, not a build."""
import json, collections, importlib.util, os
spec = importlib.util.spec_from_file_location("m", os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_late_pairs.py"))
src = open(spec.origin).read().split("key = {}")[0]; g = {"__file__": spec.origin}; exec(src, g)
SONGS, lines_of = g["SONGS"], g["lines_of"]
def can_delay(r, n, sh): return n.get("stress") and (n["on"] % r["bar"]) in set(r["beats"]) and n["dur"] > sh and not n.get("melisma")
def can_swap(r, ix, j):
    N = r["melody"]["notes"]; n = N[ix[j]]
    return n.get("stress") and (n["on"] % r["bar"]) in set(r["beats"]) and j + 1 < len(ix) and not n.get("melisma") and not N[ix[j + 1]].get("stress")
for name, test in (("1 a sixteenth (3 ticks)", lambda r, ix, j: can_delay(r, r["melody"]["notes"][ix[j]], 3)),
                   ("2 swap with the next (unstressed) note", can_swap),
                   ("3 as now, an eighth", lambda r, ix, j: can_delay(r, r["melody"]["notes"][ix[j]], 6))):
    songs = []; lines = 0
    for s, f in SONGS.items():
        r = json.load(open(f)); L = lines_of(r); N = r["melody"]["notes"]; kinds = {x[0]: x[1] for x in r.get("form") or []}; got = 0
        for k, ix in L.items():
            if kinds.get(k[0]) != "verse" or len(ix) < 6: continue
            n_ = len(ix); S = [j for j in range(n_) if N[ix[j]].get("stress")]
            if len(S) < 3: continue
            je, jl = S[1], S[-2]
            if je in (0, n_ - 1) or jl in (0, n_ - 1) or jl - je < 3: continue
            if not (test(r, ix, je) and test(r, ix, jl)): continue
            if ((N[ix[je]]["on"] % r["bar"]) == 0) != ((N[ix[jl]]["on"] % r["bar"]) == 0): continue
            if (N[ix[-1]].get("text") or "").lower() == (N[ix[-2]].get("text") or "").lower(): continue
            got += 1
        lines += got
        if got: songs.append(s)
    print(f"{name}: {lines} lines in {len(songs)} songs {songs}")
