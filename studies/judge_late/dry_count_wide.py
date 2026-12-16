"""Dry count only (no pair made, no key): FORMULAS v5 section 12's wide form with the swap fault, on the ten records.
Rules as the formulas window wrote them (23:4x): the earliest against the latest stressed syllable in a verse line (6 notes or more)
that can take the swap (stressed, on a beat, no melisma, followed in the line by an unstressed note that is not a melisma), the line's
first note and its last stressed syllable never sites, the two at least 3 notes apart. Pairs whose two beats differ in strength
(bar's first beat or not) are counted apart. The formulas window's choosing rule, written first: 6 songs or more and the wide form
replaces the present one."""
import json, importlib.util, os
spec = importlib.util.spec_from_file_location("m", os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_late_pairs.py"))
g = {"__file__": spec.origin}; exec(open(spec.origin).read().split("import sys\nif \"--after-P11-passed\"")[0], g)
SONGS, lines_of, can_site = g["SONGS"], g["lines_of"], g["can_site"]
songs_m, songs_d, lm, ld = set(), set(), 0, 0
for s, f in SONGS.items():
    r = json.load(open(f)); L = lines_of(r); N = r["melody"]["notes"]; kinds = {x[0]: x[1] for x in r.get("form") or []}
    for k, ix in L.items():
        if kinds.get(k[0]) != "verse" or len(ix) < 6: continue
        S = [j for j in range(len(ix)) if N[ix[j]].get("stress")]
        if len(S) < 2: continue
        last = S[-1]
        sites = [j for j in S if j != 0 and j != last and can_site(r, ix, j)]
        if len(sites) < 2: continue
        je, jl = sites[0], sites[-1]
        if jl - je < 3: continue
        same = ((N[ix[je]]["on"] % r["bar"]) == 0) == ((N[ix[jl]]["on"] % r["bar"]) == 0)
        if same: lm += 1; songs_m.add(s)
        else: ld += 1; songs_d.add(s)
print(f"beats of equal strength: {lm} lines in {len(songs_m)} songs {sorted(songs_m)}")
print(f"beats of different strength (marked, read apart): {ld} lines in {len(songs_d)} songs {sorted(songs_d)}")
print(f"any: songs {sorted(songs_m | songs_d)} ({len(songs_m | songs_d)})")
