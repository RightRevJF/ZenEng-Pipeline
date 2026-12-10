"""run_keyheld.py: PREDICTION_keyheld.md's reading. P2's KEY_HELD (last stressed syllable >= 1.5 x the line's median note) at each pair's
place (PLACES.json), kept against set aside; sign test. Pair 15 read over the whole song, apart."""
import os, sys, json, statistics, collections
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "framework", "order_harmony")); import oh_measures as O
PL = json.load(open(os.path.join(HERE, "PLACES.json")))
def lines(R):
    d = collections.OrderedDict()
    for n in R.notes: d.setdefault((n["sec"], n["line"] + 1), []).append(n)
    return d
def held(ns):
    st = [n for n in ns if n["stress"]]
    if not st: return None
    return st[-1]["dur"] >= 1.5 * statistics.median(n["dur"] for n in ns)
def share(path, keys):
    L = lines(O.Rec(O.load(path if path.startswith("/") else os.path.join(HERE, path)), None)); v = [held(L[k]) for k in keys if k in L and held(L[k]) is not None]
    return (sum(v) / len(v), len(v)) if v else (None, 0)
rows = []; HAND = {"8", "19"}
for k, p in PL.items():
    keys = [(l["section"], l["line"]) for l in p["lines"]]
    a, na = share(p["set_aside"], keys); b, nb = share(p["kept"], keys)
    s = 1.0 if b > a else (0.5 if b == a else 0.0); rows.append((k, a, na, b, nb, s))
    print(f"pair {k:>3}: set aside {a:.2f} ({na} lines) | kept {b:.2f} ({nb}) | {'kept above' if s == 1 else ('tie' if s == .5 else 'kept below')}")
def sign(rs):
    w = sum(r[5] for r in rs); n = len(rs); k = int(w + 0.5) if w % 1 else int(w)
    p = sum(comb(n, i) for i in range(k, n + 1)) / 2 ** n; return w, n, p
w, n, p = sign(rows); print(f"all {n}: kept above in {w} (one-sided p {p:.3f}) -> {'PASS' if w >= 8 else 'not passed'} (rule: 8 of 11)")
r2 = [r for r in rows if r[0] not in HAND]; w2, n2, p2 = sign(r2); print(f"without the hand-edit pairs: {w2} of {n2} (p {p2:.3f}) -> {'PASS' if w2 >= 7 else 'not passed'} (rule: 7 of 9)")
g = "../../framework/gardener_original.song.json"
import glob
v3 = glob.glob(os.path.join(HERE, "../../production/song32/*V3*.song.json")) + glob.glob(os.path.join(HERE, "../../production/song32/**/*v3*.song.json"), recursive=True)
if os.path.exists(os.path.join(HERE, g)) and v3:
    for lab, f in (("original (kept)", os.path.join(HERE, g)), ("V3 (set aside)", v3[0])):
        L = lines(O.Rec(O.load(f), None)); v = [held(x) for x in L.values() if held(x) is not None]; print(f"pair 15, whole song, {lab}: {sum(v)/len(v):.2f} of {len(v)} lines ({os.path.basename(f)})")
else: print("pair 15: records not found", v3)
