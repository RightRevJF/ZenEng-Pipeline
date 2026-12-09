"""Whole-song readings (coord/PLAN_the_framework.md, the maintainer's part): every measure we hold, read on every section of a record and on
its parts, from one place. Reads only; ranks nothing; no measure here has passed the plan's proof.

    whole_song.py record.song.json tonic_pc [Section=pc ...]      tonic_pc: the calibration tonic (relative major), e.g. 5 for D minor;
                                                                  Section=pc overrides it from that section on (a key change)
What it prints:
  melody, per verse and the refrain after it: the composite's terms (old_composite.score), or the gate that drops the pair
  melody, per section and whole: Module 0.4's readings (steps, leaps, gap-fill, tessitura), repeats, range
  sameness: distinct line shapes over lines; share of the song's four-note cells (contour and rhythm) that have sounded before
  parts, per section: notes a bar; onsets a bar off the voice's onsets; bars that move (4 onsets or more); and the spread of these across sections
"""
import json, sys, collections, statistics
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import old_composite as OC, design_judge as J

def read(rec, tonic, turns=None):
    bar = rec["bar"]; turns = turns or {}; ns = rec["melody"]["notes"]; pit = lambda n: n.get("midi", n.get("p"))
    secs = collections.OrderedDict()
    for n in ns: secs.setdefault(n["sec"], []).append(n)
    kind = {f[0]: f[1] for f in rec["form"]}; order = [f[0] for f in rec["form"]]; bars = {f[0]: f[2] for f in rec["form"]}
    tp = {}; cur = tonic
    for s in order:
        cur = turns.get(s, cur); tp[s] = cur
    out = dict(pairs=[], sections=[], parts=[])
    sung = [s for s in order if s in secs]
    for i, s in enumerate(sung):                                   # each verse with the next refrain or chorus (or bridge with the next section)
        if kind[s] not in ("verse", "bridge"): continue
        h = next((t for t in sung[i + 1:] if kind[t] in ("refrain", "chorus")), None)
        if h is None: continue
        t3 = lambda S: [(n["on"], n["dur"], pit(n)) for n in secs[S]]
        try: d, m = OC.score(t3(s), t3(h), bar, tp[s])
        except Exception as e: d, m = ("error", str(e)[:40]), None
        out["pairs"].append(dict(verse=s, refrain=h, dropped=d, **(m or {})))
    def lines_of(S):
        d = collections.OrderedDict()
        for n in S: d.setdefault((n["sec"], n["line"]), []).append(dict(p=pit(n)))
        return d
    for s in sung + ["WHOLE"]:
        L = lines_of(ns if s == "WHOLE" else secs[s]); r, inside = J.invariants(L); ps = [x["p"] for v in L.values() for x in v]
        out["sections"].append(dict(section=s, **r, range=max(ps) - min(ps), outside=[k for k, v in inside.items() if not v]))
    L = lines_of(ns); shapes = [tuple(b["p"] - a["p"] for a, b in zip(v, v[1:])) for v in L.values()]
    seen = set(); again = tot = 0
    for v in [secs[s] for s in sung]:
        lv = collections.OrderedDict()
        for n in v: lv.setdefault(n["line"], []).append(n)
        for w in lv.values():
            for k in range(len(w) - 3):
                c = (tuple((pit(w[k + j + 1]) > pit(w[k + j])) - (pit(w[k + j + 1]) < pit(w[k + j])) for j in range(3)), tuple(w[k + j]["dur"] for j in range(4)))
                tot += 1; again += c in seen
            for k in range(len(w) - 3):
                seen.add((tuple((pit(w[k + j + 1]) > pit(w[k + j])) - (pit(w[k + j + 1]) < pit(w[k + j])) for j in range(3)), tuple(w[k + j]["dur"] for j in range(4))))
    out["sameness"] = dict(lines=len(shapes), distinct_line_shapes=len(set(shapes)), cells=tot, cells_heard_before=round(again / max(1, tot), 3))
    von = collections.defaultdict(set)
    for n in ns: von[n["sec"]].add(n["on"])
    for name, P in (rec.get("parts") or {}).items():
        rows = []
        for s in order:
            ev = [e for e in P if e.get("sec") == s]; on = sorted({e["on"] for e in ev}); b = max(1, bars[s])
            perbar = collections.Counter(o // bar for o in on)
            rows.append(dict(section=s, onsets_a_bar=round(len(on) / b, 2), off_the_voice_a_bar=round(sum(1 for o in on if o not in von[s]) / b, 2),
                             bars_that_move=round(sum(1 for c in perbar.values() if c >= 4) / b, 2), silent_bars=round(1 - len(perbar) / b, 2)))
        dens = [r["onsets_a_bar"] for r in rows]
        out["parts"].append(dict(part=name, sections=rows, mean_onsets_a_bar=round(statistics.mean(dens), 2), spread_across_sections=round(statistics.pstdev(dens), 2)))
    return out

def show(R):
    print("melody, each verse with its refrain (the composite's terms):")
    for p in R["pairs"]:
        if p["dropped"]: print(f"  {p['verse']:10} + {p['refrain']:10} DROPPED at {p['dropped'][0]} ({p['dropped'][1]})")
        else: print(f"  {p['verse']:10} + {p['refrain']:10} composite {p['composite']:.3f}  real {p['realness']:.2f} surprise {p['surprise']:.2f} CMP {p['CMP']:.2f} memory {p['memory']:.2f} fit {p['fit']:.2f} beta {p['beta']:.2f}")
    print("melody, by section (Module 0.4):")
    for s in R["sections"]: print(f"  {s['section']:10} steps {s['steps']:.2f} leaps {s['leaps']:.2f} repeats {s['repeats']:.2f} thirds {s['thirds']:.2f} gap-fill {s['gapfill']:.2f} tess {s['tessitura']:.2f} range {s['range']:>2}  outside: {', '.join(s['outside']) or 'none'}")
    print("sameness:", R["sameness"])
    for p in R["parts"]:
        print(f"{p['part']}: mean onsets a bar {p['mean_onsets_a_bar']}, spread across sections {p['spread_across_sections']}")
        for r in p["sections"]: print(f"  {r['section']:10} onsets/bar {r['onsets_a_bar']:>5} off the voice {r['off_the_voice_a_bar']:>5} bars that move {r['bars_that_move']:.2f} silent bars {r['silent_bars']:.2f}")

if __name__ == "__main__":
    rec = json.load(open(sys.argv[1])); turns = {a.split("=")[0]: int(a.split("=")[1]) for a in sys.argv[3:]}
    show(read(rec, int(sys.argv[2]), turns))
