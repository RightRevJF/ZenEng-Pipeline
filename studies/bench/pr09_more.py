"""pr09_more.py: PR09's reported readings (pr09/PREDICTION.md, "Reported by pr09_more.py"; decides nothing).

    python3 pr09_more.py [--dry]

Per song and probe copy: groups, spans, line-group counts, the changed line's groups before and after, OVERFULL's moves;
songwriting's case, song 45 (P1 pair 19) by name; the page's own B1 on the five "goes nowhere" pairs (from pr09/result.json).
Same guard as bench2.py; --dry prints coverage only (no copy is compared with its song, no side or place read)."""
import os, sys, json, gzip, subprocess, statistics, collections
HERE = os.path.dirname(os.path.abspath(__file__)); JR = os.path.join(os.path.dirname(HERE), "judging_research")
sys.path[:0] = [HERE, os.path.join(JR, "run12", "experiments")]
import common12 as C12
import pr09 as P
REF = os.environ.get("ZENENG_REF", "/home/claude/lv8"); PIN = "803a4bb6"
DRY = "--dry" in sys.argv
head = subprocess.run(["git", "-C", REF, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
if not head.startswith(PIN): raise SystemExit(f"REFUSED: {REF} is at {head[:8]}, not {PIN}")
if not DRY:
    for p in ("BENCH.md", "bench2.py", "pr09.py", "pr09_more.py", "pr09/PREDICTION.md", "pr09/result.json"):
        if not C12._pushed_clean(os.path.join(HERE, p)): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed")
sys.path.insert(0, os.path.join(REF, "studies", "framework", "order_harmony")); import oh_measures as O
P1 = os.path.join(REF, "studies", "ears_to_notes", "P1")
NOWHERE = ["8", "17", "18", "19", "20"]


def load(path):
    return json.load(gzip.open(path)) if path.endswith(".gz") else json.load(open(path))


def rec_of(path):
    rec = load(path); key = turns = None
    if "lead" not in rec and "key" not in rec:
        key, turns = ("Dm", {55: "D"}) if ("gardener" in path or "fourteenth" in path) else ("C", None)
    return rec, O.Rec(rec, key, turns)


def ref_path(p):
    if os.path.isabs(p): p = p.replace("/home/claude/zeneng-pipeline/", "")
    for d in (P1, REF):
        f = os.path.join(d, p)
        if os.path.exists(f): return f
    return None


def summ(A):
    sp = [g["span"] for g in A["groups"] if g["span"] is not None]
    return dict(bpm=A["bpm"], voice_notes=A["n_voice"], boundaries=A["kinds"], groups=len(sp),
                over_2s=sum(s > 2 for s in sp), over_3s=sum(s > 3 for s in sp),
                median_span=round(statistics.median(sp), 2) if sp else None, longest=round(max(sp), 2) if sp else None,
                line_groups=dict(sorted(collections.Counter(l["groups"] for l in A["lines"]).items())),
                costs={c: (None if P.song_cost(A, c) is None else round(P.song_cost(A, c), 4)) for c in P.CHANNELS})


def line_groups(A, R, key):
    ns = [n for (k, ns) in R.lines() if k == key for n in ns]
    bars = {R.bar_of(n["on"]) for n in ns}; lo = min(n["on"] for n in ns); hi = max(n["on"] + n["dur"] for n in ns)
    gs = [g for g in A["groups"] if g["end"] > lo and g["first"] < hi]
    return dict(line=list(key), notes=len(ns), groups=[dict(n=g["n"], span=None if g["span"] is None else round(g["span"], 2)) for g in gs])


def main():
    out = {}
    t1 = json.load(open(os.path.join(REF, "studies/framework/degraded/MANIFEST.json")))
    pr = json.load(open(os.path.join(REF, "studies/framework/probes/MANIFEST.json")))
    ours = collections.OrderedDict()
    for e in t1:
        if not e["song"].startswith("real"): ours.setdefault(e["song"], e["source"].replace("luthier-v8-stage1:", ""))
    songs = {}
    for s, src in ours.items():
        rec, R = rec_of(os.path.join(REF, src)); A = P.analyse(rec, R)
        row = dict(original=summ(A))
        if DRY: row = dict(original=dict(groups=len(A["groups"]), lines=len(A["lines"])))
        for kind in ("P09_groups_fused", "P09_ctrl"):
            e = next((e for e in pr if e["song"] == s and e["probe"] == kind and e["made"] and e["file"]), None)
            if e is None: row[kind] = None; continue
            rc, Rc = rec_of(os.path.join(REF, e["file"])); Ac = P.analyse(rc, Rc)
            if DRY: row[kind] = dict(groups=len(Ac["groups"])); continue
            o = dict(R.lines()); c = dict(Rc.lines())
            changed = [k for k in c if [(n["on"], n["dur"], n["midi"]) for n in c[k]] != [(n["on"], n["dur"], n["midi"]) for n in o.get(k, [])]]
            row[kind] = dict(summ(Ac), changed_lines=[dict(before=line_groups(A, R, k), after=line_groups(Ac, Rc, k)) for k in changed],
                             overfull_move=None if P.song_cost(A, "OVERFULL") is None else round(P.song_cost(Ac, "OVERFULL") - P.song_cost(A, "OVERFULL"), 4),
                             group_span_move=None if P.song_cost(A, "GROUP_SPAN") is None else round(P.song_cost(Ac, "GROUP_SPAN") - P.song_cost(A, "GROUP_SPAN"), 4))
        songs[s] = row
    out["songs"] = songs

    # songwriting's case: song 45, P1 pair 19
    PL = json.load(open(os.path.join(P1, "PLACES.json"))); p = PL["19"]; s45 = {}
    for side, bk in (("set_aside", "bars_set_aside"), ("kept", "bars_kept")):
        f = ref_path(p[side])
        if f is None: s45[side] = None; continue
        rec, R = rec_of(f); A = P.analyse(rec, R)
        if DRY: s45[side] = dict(readable=True); continue
        places = []
        for ln in p["lines"]:
            b = ln.get(bk)
            if not b: continue
            bars0 = set(range(b[0] - 1, b[1]))
            places.append(dict(bars=b, what={k: v for k, v in ln.items() if not k.startswith("bars")},
                               groups=[dict(n=g["n"], span=None if g["span"] is None else round(g["span"], 2)) for g in A["groups"] if g["bars"] & bars0],
                               line_groups=[l["groups"] for l in A["lines"] if l["bars"] & bars0]))
        s45[side] = dict(song=summ(A), places=places)
    out["song45_pair19"] = s45

    # the page's own B1: the five "goes nowhere" pairs
    if not DRY:
        res = json.load(open(os.path.join(HERE, "pr09", "result.json"))); nw = {}
        for c in P.CHANNELS:
            prs = {i: res["B1"][c]["pairs"][i] for i in NOWHERE}; r = sum(x["right"] for x in prs.values())
            nw[c] = dict(right=f"{r} of 5", ties=sum(x["tie"] for x in prs.values()),
                         pairs={i: dict(set_aside=x["set_aside"], kept=x["kept"], right=x["right"]) for i, x in prs.items()})
        nw["page_B1_on_OVERFULL"] = "met" if int(nw["OVERFULL"]["right"][0]) >= 4 else ("not met" if int(nw["OVERFULL"]["right"][0]) <= 2 else "unsettled")
        out["goes_nowhere"] = nw
    json.dump(out, open(os.path.join(HERE, "pr09", "more_dry.json" if DRY else "more.json"), "w"), indent=1, default=lambda x: sorted(x) if isinstance(x, set) else float(x))
    print(json.dumps(out, default=lambda x: sorted(x) if isinstance(x, set) else float(x))[:5000])


if __name__ == "__main__":
    main()
