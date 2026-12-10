"""fetch_p2c.py <openhymnal Complete dir> <out.json> [seconds budget]: Hymnary's CSV tune export for every name of every tune (each 'or'
alternative) and for the tune's incipit (first ten degrees, 'incipit:' search). One request every six seconds; resumes; raw output stays
outside the repository."""
import sys, os, re, json, glob, time, csv, io, urllib.request, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import style_and_names as S, hymn_parse_f as H
D, OUT = sys.argv[1], sys.argv[2]; BUDGET = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
got = json.load(open(OUT)) if os.path.exists(OUT) else {}; t0 = time.time(); qs = []
for f in sorted(glob.glob(os.path.join(D, "*", "*.abc"))):
    txt = open(f, errors="replace").read(); names, y, _ = S.names_year(txt)
    if not names: continue
    for nm in names: qs.append(f'tuneTitle:"{nm}" in:tunes')
    try: inc = S.incipit(H.parse(f))[:10]
    except Exception: inc = ""
    if len(inc) == 10: qs.append(f"incipit:{inc} in:tunes")
for q in dict.fromkeys(qs):
    if q in got: continue
    if time.time() - t0 > BUDGET: break
    url = "https://hymnary.org/tunes?" + urllib.parse.urlencode({"qu": q, "export": "csv"})
    try:
        txt = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research (one request per six seconds)"}), timeout=40).read().decode("utf8", "ignore")
        rows = list(csv.DictReader(io.StringIO(txt))) if txt.startswith("tuneTitle") else None
        got[q] = None if rows is None else [dict(title=r["tuneTitle"], auth=r["tuneAuthNumber"], n=int(r["totalInstances"] or 0), key=r["tuneKey"], meter=r["meter"], incipit=r["incipit"]) for r in rows]
    except Exception as e: got[q] = {"error": str(e)[:80]}
    json.dump(got, open(OUT, "w")); time.sleep(6)
print(len(got), "of", len(dict.fromkeys(qs)), "queries fetched")
