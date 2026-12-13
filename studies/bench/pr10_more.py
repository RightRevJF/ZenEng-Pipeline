"""pr10_more.py: PR10's reported readings (pr10/PREDICTION.md, "Reported by pr10_more.py"; decides nothing).

    python3 pr10_more.py [--dry]

Per song: tempo, line rates, bits a word; the probed line in the song and both copies, and which way any control move went;
songwriting's case, song 45 (P1 pair 19), both sides at the songbook's quarter = 72.
Same guard as bench2.py; --dry prints coverage only (no copy is compared with its song, no side or place read)."""
import os, sys, json, gzip, subprocess, statistics, collections, copy
HERE = os.path.dirname(os.path.abspath(__file__)); JR = os.path.join(os.path.dirname(HERE), "judging_research")
sys.path[:0] = [HERE, os.path.join(JR, "run12", "experiments")]
import common12 as C12
import pr10 as P
REF = os.environ.get("ZENENG_REF", "/home/claude/lv8"); PIN = "803a4bb6"
DRY = "--dry" in sys.argv
head = subprocess.run(["git", "-C", REF, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
if not head.startswith(PIN): raise SystemExit(f"REFUSED: {REF} is at {head[:8]}, not {PIN}")
if not DRY:
    for p in ("BENCH.md", "bench2.py", "pr09.py", "pr10.py", "pr10_more.py", "pr10/PREDICTION.md", "pr10/result.json"):
        if not C12._pushed_clean(os.path.join(HERE, p)): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed")
sys.path.insert(0, os.path.join(REF, "studies", "framework", "order_harmony")); import oh_measures as O
P1 = os.path.join(REF, "studies", "ears_to_notes", "P1")
SONG45_BPM = 72                                                     # songs/p49/songbook.md, fixed in the rule file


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


def r2(x):
    return None if x is None else round(x, 2)


def summ(A):
    rs = sorted(l["rate"] for l in A["lines"] if l["rate"] is not None)
    bw = [b for l in A["lines"] for _, b in l["words"]]
    return dict(bpm=A["bpm"], lines_with_words=sum(1 for l in A["lines"] if l["words"]),
                median_rate=r2(statistics.median(rs)) if rs else None, p90_rate=r2(rs[int(0.9 * (len(rs) - 1))]) if rs else None,
                max_rate=r2(max(rs)) if rs else None, over_19_5=sum(r > 19.5 for r in rs), over_39=sum(r > 39 for r in rs),
                median_bits_a_word=r2(statistics.median(bw)) if bw else None,
                costs={c: (None if P.song_cost(A, c) is None else round(P.song_cost(A, c), 4)) for c in P.CHANNELS})


def line_of(A, key):
    l = next((l for l in A["lines"] if (l["sec"], l["line"]) == tuple(key)), None)
    if l is None: return None
    return dict(line=list(key), words=[[w, round(b, 2)] for w, b in l["words"]], bits=r2(l["bits"]), seconds=r2(l["dur"]), word_rate=r2(l["rate"]))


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
        row = dict(original=dict(lines=len(A["lines"])) if DRY else summ(A))
        for kind in ("P10_double", "P10_slow_ctrl"):
            e = next((e for e in pr if e["song"] == s and e["probe"] == kind and e["made"] and e["file"]), None)
            if e is None: row[kind] = None; continue
            rc, Rc = rec_of(os.path.join(REF, e["file"])); Ac = P.analyse(rc, Rc)
            o = dict(R.lines()); c = dict(Rc.lines())
            changed = [k for k in c if [(n["on"], n["dur"]) for n in c[k]] != [(n["on"], n["dur"]) for n in o.get(k, [])]]
            if DRY: row[kind] = dict(changed_lines=[list(k) for k in changed]); continue
            a, b = P.song_cost(A, "OVER_RATE"), P.song_cost(Ac, "OVER_RATE")
            mv = None if a is None or b is None else round(b - a, 4)
            row[kind] = dict(changed_lines=[dict(song=line_of(A, k), copy=line_of(Ac, k)) for k in changed], over_rate_move=mv,
                             direction=None if mv is None else ("rose" if mv > 1e-9 else ("fell" if mv < -1e-9 else "still")),
                             mean_rate_move=None if P.song_cost(A, "MEAN_RATE") is None else round(P.song_cost(Ac, "MEAN_RATE") - P.song_cost(A, "MEAN_RATE"), 3))
        songs[s] = row
    out["songs"] = songs

    # songwriting's case: song 45, P1 pair 19, both sides at the songbook's tempo (reported, not credited)
    PL = json.load(open(os.path.join(P1, "PLACES.json"))); p = PL["19"]; s45 = dict(bpm=SONG45_BPM)
    for side, bk in (("set_aside", "bars_set_aside"), ("kept", "bars_kept")):
        f = ref_path(p[side])
        if f is None: s45[side] = None; continue
        rec, R = rec_of(f); rec = copy.deepcopy(rec); rec["qbpm"] = SONG45_BPM; A = P.analyse(rec, R)
        if DRY: s45[side] = dict(readable=A["bpm"] is not None); continue
        places = []
        for ln in p["lines"]:
            b = ln.get(bk)
            if not b: continue
            bars0 = set(range(b[0] - 1, b[1]))
            places.append(dict(bars=b, what=ln.get("words"), section=ln.get("section"),
                               lines=[line_of(A, (l["sec"], l["line"])) for l in A["lines"] if l["bars"] & bars0 and l["words"]],
                               costs={c: (None if P.place_cost(A, bars0, c) is None else round(P.place_cost(A, bars0, c), 4)) for c in P.CHANNELS}))
        s45[side] = dict(song=summ(A), places=places)
    out["song45_pair19"] = s45
    json.dump(out, open(os.path.join(HERE, "pr10", "more_dry.json" if DRY else "more.json"), "w"), indent=1, default=lambda x: sorted(x) if isinstance(x, set) else float(x))
    print(json.dumps(out, default=lambda x: sorted(x) if isinstance(x, set) else float(x))[:6000])


if __name__ == "__main__":
    main()
