"""How many different tunes a section's lines carry. Usage: read_lines.py record.song.json [...]"""
import json, sys, collections
for f in sys.argv[1:]:
    ns = json.load(open(f))["melody"]["notes"]; d = collections.OrderedDict()
    for x in ns: d.setdefault((x["sec"], x["line"]), []).append((x["midi"], x["dur"]))
    out = []
    for sec in dict.fromkeys(k[0] for k in d):
        L = [tuple(v) for k, v in d.items() if k[0] == sec]; P = [tuple(p for p, _ in v) for v in L]
        out.append(f"{sec}: {len(set(P))}/{len(L)}")
    print(f.split("/")[-2], "(different pitch lines / lines)", "  ".join(out))
