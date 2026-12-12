"""pr01b_more.py: PR01b's readings beyond bench2 (pr01b/PREDICTION.md): the second N2 control (P01b_N2_down), N1 (a check of
the code), the mirror (P01_band_ctrl2, a count rule) and the songwriting session's warned case (song 67's verses, design 6).

    python3 pr01b_more.py [--dry]

The guard refuses, before any copy is read against its song, unless BENCH.md, this file, pr01b.py, pr01.py and
pr01b/PREDICTION.md are committed, unmodified and pushed on judging-research, and the luthier-v8-stage1 worktree sits at the pin.
--dry reads coverage only (which copies exist); no cost of a copy is compared with its song's."""
import os, sys, json, gzip, copy, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); JR = os.path.join(os.path.dirname(HERE), "judging_research")
sys.path[:0] = [HERE, os.path.join(JR, "run12", "experiments")]
import common12 as C12
REF = os.environ.get("ZENENG_REF", "/home/claude/lv8"); PIN = "803a4bb6"
DRY = "--dry" in sys.argv
head = subprocess.run(["git", "-C", REF, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
if not head.startswith(PIN): raise SystemExit(f"REFUSED: {REF} is at {head[:8]}, not {PIN}")
if not DRY:
    for p in ("BENCH.md", "pr01b_more.py", "pr01b.py", "pr01.py", "pr01b/PREDICTION.md"):
        if not C12._pushed_clean(os.path.join(HERE, p)): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: nothing joined")
import pr01b as RD, pr01
sys.path.insert(0, os.path.join(REF, "studies", "framework", "order_harmony")); import oh_measures as O
EPS = 1e-9; TOL_N2 = 0.02


def load(path):
    return json.load(gzip.open(path)) if path.endswith(".gz") else json.load(open(path))


def rec_of(rec, path):
    key = turns = None
    if "lead" not in rec and "key" not in rec:
        key, turns = ("Dm", {55: "D"}) if ("gardener" in path or "fourteenth" in path) else ("C", None)
    return O.Rec(rec, key, turns)


def read(path, mod=RD):
    rec = load(path); return mod.analyse(rec, rec_of(rec, path))


def main():
    t1 = json.load(open(os.path.join(REF, "studies/framework/degraded/MANIFEST.json")))
    pr = json.load(open(os.path.join(REF, "studies/framework/probes/MANIFEST.json")))
    ours = {}
    for e in t1:
        if not e["song"].startswith("real"): ours.setdefault(e["song"], e["source"].replace("luthier-v8-stage1:", ""))
    def probe(song, kind):
        return next((e for e in pr if e["song"] == song and e["probe"] == kind and e["strength"] == 1 and e["made"] and e["file"]), None)
    res = dict(pin=PIN, dry=DRY)
    if DRY:
        res["coverage"] = {s: {k: probe(s, k) is not None for k in ("P01b_N2_down", "P01b_N1", "P01_band_ctrl2")} for s in ours}
    else:
        orig = {s: read(os.path.join(REF, src)) for s, src in ours.items()}
        oc = {s: {c: RD.song_cost(A, c) for c in RD.CHANNELS} for s, A in orig.items()}
        # N2 down: the second half of CLEAR's control
        n2 = {}
        for s in ours:
            e = probe(s, "P01b_N2_down")
            if e: c = RD.song_cost(read(os.path.join(REF, e["file"])), "CLEAR"); n2[s] = None if c is None or oc[s]["CLEAR"] is None else c - oc[s]["CLEAR"]
        res["N2_down"] = dict(moves={s: (None if d is None else round(d, 4)) for s, d in n2.items()},
                              moved=sum(1 for d in n2.values() if d is None or abs(d) > TOL_N2), n=len(n2), tol=TOL_N2)
        # N1: a check of the code
        n1 = {}
        for s in ours:
            e = probe(s, "P01b_N1")
            if e:
                A = read(os.path.join(REF, e["file"]))
                n1[s] = {c: (None if RD.song_cost(A, c) is None or oc[s][c] is None else RD.song_cost(A, c) - oc[s][c]) for c in RD.CHANNELS}
        bad = [s for s, d in n1.items() if any(v is None or abs(v) > EPS for v in d.values())]
        res["N1"] = dict(moves={s: {c: (None if v is None else round(v, 6)) for c, v in d.items()} for s, d in n1.items()},
                         code_fault_on=bad, verdict="code reads as written" if not bad else "CODE FAULT: declare in RUNS.md")
        # the mirror, a count rule
        mir = {}
        for s in ours:
            e = probe(s, "P01_band_ctrl2")
            if not e: continue
            want = e["mirror_direction"]["predicted"]; c = RD.song_cost(read(os.path.join(REF, e["file"])), "CLEAR")
            d = None if c is None or oc[s]["CLEAR"] is None else c - oc[s]["CLEAR"]
            ok = d is not None and ((d < -EPS) if want == "CLEAR rises" else (d > EPS))
            mir[s] = dict(predicted=want, share_below=e["mirror_direction"]["share_below"], cost_move=None if d is None else round(d, 4), right=ok)
        r = sum(x["right"] for x in mir.values())
        res["mirror"] = dict(songs=mir, right=f"{r} of {len(mir)}", verdict="holds" if r >= 6 else "fails")
        # the warned case: song 67's verses, design 6
        f67 = os.path.join(REF, "songs/p77/lyric67.design6.song.json"); rec = load(f67); R = rec_of(rec, f67)
        A = RD.analyse(rec, R); vs = [n for n in A["notes"] if (n["sec"] or "").startswith("Verse")]
        g = copy.deepcopy(rec); g["parts"] = {"guitar": rec["parts"]["guitar"]}; g.pop("bass", None)
        A1 = pr01.analyse(g, rec_of(g, f67)); v1 = [n for n, m in zip(A1["notes"], A["notes"]) if (m["sec"] or "").startswith("Verse")]
        res["song67_design6_verses"] = dict(sung_notes=len(vs), parts=A["parts"], streams=A["groups"],
            PR01b_all_parts=round(RD._cost(A, vs, "CLEAR"), 4), PR01b_guitar_alone=round(RD.part_cost(A, vs, "guitar"), 4),
            PR01_guitar_alone=round(pr01._cost(A1, v1, "CLEAR"), 4),
            PR01b_by_part={k: round(RD.part_cost(A, vs, k), 4) for k in A["parts"]},
            PR01b_song=round(RD.song_cost(A, "CLEAR"), 4))
    json.dump(res, open(os.path.join(HERE, "pr01b", "more_dry.json" if DRY else "more.json"), "w"), indent=1)
    print(json.dumps(res, indent=1)[:5000])


if __name__ == "__main__":
    main()
