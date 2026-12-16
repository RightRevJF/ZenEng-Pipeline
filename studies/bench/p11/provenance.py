"""p11/provenance.py: before the run, each P11 copy against its pin original: which fields differ (no measure is read)."""
import json, gzip, os, collections
REF = "/home/claude/lv8"; ROOT = "/home/claude/lv8p11"
t1 = json.load(open(os.path.join(REF, "studies/framework/degraded/MANIFEST.json")))
src = {}
for e in t1:
    if not e["song"].startswith("real"): src.setdefault(e["song"], e["source"].replace("luthier-v8-stage1:", ""))
man = json.load(open(os.path.join(ROOT, "studies/framework/probes/P11_MANIFEST.json")))
def diff(a, b, path, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in set(a) | set(b): diff(a.get(k), b.get(k), path + (k,), out)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)): diff(x, y, path + ("#",), out)
    elif a != b: out[path] += 1
ok = True
for e in man:
    if not e.get("made"): print(e["song"], "not made"); continue
    o = json.load(open(os.path.join(REF, src[e["song"]]))); c = json.load(gzip.open(os.path.join(ROOT, e["file"])))
    out = collections.Counter(); diff(o, c, (), out)
    leaf = {p[-1] for p in out}; want = {"on"} if "swap" in e["probe"] else {"midi"}
    good = bool(out) and leaf <= want
    ok &= good
    print(e["song"], e["probe"], dict(out), "OK" if good else "UNEXPECTED")
print("ALL OK" if ok else "NOT OK")
