"""run_v1.py: PREDICTION_V1.md's rule on P1's places."""
import sys, os, json, statistics
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import load as LD
P1 = os.path.join(HERE, "..", "ears_to_notes", "P1"); ROOT = os.path.join(HERE, "..", "..")
def find(name):
    for d in (P1, ROOT, os.path.join(ROOT, "songs", "p70"), os.path.join(ROOT, "songs", "p59"), os.path.join(ROOT, "studies", "framework"), os.path.join(ROOT, "studies", "production", "song32")):
        f = os.path.join(d, name)
        if os.path.exists(f): return f
    return None
lo, hi, n = LD.band(); print(f"band {lo:.2f} to {hi:.2f} bits a beat ({n} windows of the three nines)")
PL = json.load(open(os.path.join(P1, "PLACES.json"))); tally = {"OUT_OF_BAND": [0, 0, 0], "TIME_FOR_WORD": [0, 0, 0]}
print("| pair | OUT_OF_BAND set aside / kept (mean load) | right? | TIME_FOR_WORD set aside / kept | right? |"); print("|---|---|---|---|---|")
for pid, p in PL.items():
    side = {}
    for s, bk in (("set_aside", "bars_set_aside"), ("kept", "bars_kept")):
        f = find(p[s]) if not os.path.isabs(p[s]) else p[s]
        if f is None: side[s] = None; continue
        rec = json.load(open(f)); key = p.get("key") or ("Dm" if "gardener" in f or "fourteenth" in f else None)
        try: R, ev = LD.events(rec, key, {55: "D"} if key == "Dm" else None)
        except Exception as e: side[s] = None; print(pid, s, "unreadable:", str(e)[:60]); continue
        W = LD.windows(R, ev); bars = set()
        for ln in p["lines"]:
            b = ln.get(bk)
            if b: bars |= set(range(b[0] - 1, b[1]))      # PLACES.json counts bars from 1; the windows from 0 (judging research, 10 Dec 18:31: the first run read each place a bar late)
        w = [x for x in W if x[1] in bars]
        oob = statistics.mean(max(lo - x[3], 0) + max(x[3] - hi, 0) for x in w) if w else None
        want = {(ln["section"], ln["line"]) for ln in p["lines"]}; tw = []
        byline = {}
        for x in ev:
            if x[1] == "words": byline.setdefault((x[3]["sec"], x[3]["line"]), []).append(x)
        for (sec, li), L in R.lines():
            if (sec, li) not in want and (sec, li + 1) not in want: continue
            ws = byline.get((sec, li), [])
            if not ws: continue
            top = max(ws, key=lambda x: x[2]); tw.append(top[3]["dur"] >= statistics.median(nn["dur"] for nn in L))
        side[s] = dict(oob=oob, load=statistics.mean(x[3] for x in w) if w else None, tw=(sum(tw) / len(tw)) if tw else None, n=len(w))
    a, k = side.get("set_aside"), side.get("kept")
    if not a or not k or a["oob"] is None or k["oob"] is None: print(f"| {pid} | not read | | | |"); continue
    r1 = a["oob"] > k["oob"]; tally["OUT_OF_BAND"][0 if r1 else (2 if a["oob"] == k["oob"] else 1)] += 1
    if a["tw"] is not None and k["tw"] is not None: r2 = k["tw"] > a["tw"]; tally["TIME_FOR_WORD"][0 if r2 else (2 if a["tw"] == k["tw"] else 1)] += 1
    else: r2 = None
    print(f"| {pid} | {a['oob']:.3f} / {k['oob']:.3f} ({a['load']:.2f} / {k['load']:.2f}; {a['n']}, {k['n']} windows) | {'yes' if r1 else 'NO'} | {a['tw'] if a['tw'] is None else round(a['tw'], 2)} / {k['tw'] if k['tw'] is None else round(k['tw'], 2)} | {'' if r2 is None else ('yes' if r2 else 'NO')} |")
print({k: f"{v[0]} right, {v[1]} wrong, {v[2]} tied" for k, v in tally.items()})
