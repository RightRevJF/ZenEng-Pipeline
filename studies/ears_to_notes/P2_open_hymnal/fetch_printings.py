"""fetch_printings.py <openhymnal Complete dir> <out.json>: Hymnary's printings for each tune name (CSV export; 6 s a request; resumes)."""
import sys, os, re, json, glob, time, csv, io, urllib.request, urllib.parse
D, OUT = sys.argv[1], sys.argv[2]; got = json.load(open(OUT)) if os.path.exists(OUT) else {}; t0 = time.time()
names = set()
for f in sorted(glob.glob(os.path.join(D, "*", "*.abc"))):
    m = re.search(r"\nC:\s*Music:\s*'([^']+)'", open(f, errors="ignore").read())
    if m: names.add(re.sub(r"\s*\(.*?\)", "", m.group(1)).strip().upper())
for nm in sorted(names):
    if nm in got: continue
    if time.time() - t0 > float(sys.argv[3]) if len(sys.argv) > 3 else False: break
    url = "https://hymnary.org/tunes?" + urllib.parse.urlencode({"qu": f'tuneTitle:"{nm}" in:tunes', "export": "csv"})
    try:
        txt = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research (one request per six seconds)"}), timeout=40).read().decode("utf8", "ignore")
        rows = list(csv.DictReader(io.StringIO(txt))) if txt.startswith("tuneTitle") else None
        got[nm] = None if rows is None else [dict(title=r["tuneTitle"], n=int(r["totalInstances"] or 0), key=r["tuneKey"], meter=r["meter"], incipit=r["incipit"]) for r in rows]
    except Exception as e: got[nm] = {"error": str(e)[:80]}
    json.dump(got, open(OUT, "w")); time.sleep(6)
print(len(got), "of", len(names), "fetched;", sum(1 for v in got.values() if isinstance(v, list) and v), "with rows")
