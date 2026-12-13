"""PR06b's B3 on CoCoPops (PREDICTION.md, committed before this file): refrains after a higher section, OPEN (its last chord not I)
against CLOSED (on I), arousal at the refrain's first two bars against the song's other refrains.

    python3 run.py --dry    groups and power from notes and chords only; J6's parse replaces every rating with seeded noise
    python3 run.py          the run (guard first: PREDICTION.md, this file and J6's run.py committed, unmodified and pushed)

Inputs, read-only, outside the repository: the CoCoPops clone at /home/claude/corp/CoCoPops (CC BY-NC 4.0)."""
import os, sys, glob, json, math, random, collections, importlib.util
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); BENCH = os.path.dirname(HERE); JR = os.path.join(os.path.dirname(BENCH), "judging_research")
sys.path[:0] = [os.path.join(JR, "run12", "experiments")]
import common12 as C12
DATA = "/home/claude/corp/CoCoPops/Billboard/Data"
DRY = "--dry" in sys.argv
J6P = os.path.join(JR, "framework", "J6_moments", "run.py")
if not DRY:
    for p in (os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "run.py"), J6P, os.path.join(HERE, "dry.json")):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: no rating joined")
_spec = importlib.util.spec_from_file_location("j6run", J6P); J6 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(J6)

K = 2; ALPHA = 0.05 / K; MARGIN = -0.05; EFFECT = 0.25; SD = 1.0; RATERS = ("mean", 0, 1, 2, 3)


def is_ref(lab):
    return lab.startswith(("chorus", "refrain"))


def groups(S):
    """-> list of refrains: dict(iid, label, kind in OPEN / CLOSED / ordinary, dh, last chord)"""
    ids = list(S["insts"].keys()); out = []
    for k, iid in enumerate(ids):
        lab = S["labels"][iid] if iid < len(S["labels"]) else ""
        if not is_ref(lab): continue
        row = dict(iid=iid, label=lab, kind="ordinary", dh=None, last=None)
        if k > 0:
            L = ids[k - 1]; hL, hR = S["info"][L]["med"], S["info"][iid]["med"]
            if hL is not None and hR is not None:
                row["dh"] = hL - hR
                if hL >= hR + 2:
                    bs = set(S["insts"][L]); end = max(bs)
                    ch = [c for c in S["chords"] if c["bar"] in bs] or [c for c in S["chords"] if c["bar"] <= end]
                    if ch:
                        c = ch[-1]; row["last"] = c["sym"]
                        row["kind"] = "CLOSED" if (c["deg"] == 1 and not c["acc"]) else "OPEN"
        out.append(row)
    return out


def zbars(S, r):
    bars = S["bars"]; ok = [i for i, b in enumerate(bars) if b["ok"]]
    y = np.array([np.mean(bars[i]["A"]) if r == "mean" else bars[i]["A"][r] for i in ok], float)
    s = y.std(); z = (y - y.mean()) / s if s > 0 else y * 0
    return dict(zip(ok, z))


def value(S, iid, zb):
    v = [zb[b] for b in S["insts"][iid][:2] if b in zb]
    return float(np.mean(v)) if v else None


def power(n):
    if n < 2: return 0.0
    return float(stats.norm.cdf(EFFECT / (SD / math.sqrt(n)) - stats.norm.ppf(1 - ALPHA)))


def main():
    rng = random.Random(20261210); songs = []
    for f in sorted(glob.glob(os.path.join(DATA, "*.varms.hum"))):
        S = J6.parse(f, rng)
        if len(S["notes"]) < 2: continue
        J6.words_and_stress(S); J6.features(S); S["G"] = groups(S); songs.append(S)
    res = dict(rule="PREDICTION.md", dry=DRY, K=K, alpha=ALPHA, songs=len(songs))
    zb0 = {S["name"]: zbars(S, "mean") for S in songs}
    # realised N: refrains read (two analysable bars or one) with another read refrain in the song; the noise ratings change no coverage
    cnt = collections.Counter(); songs_in = collections.defaultdict(set); listing = []
    for S in songs:
        read = [g for g in S["G"] if value(S, g["iid"], zb0[S["name"]]) is not None]
        for g in S["G"]:
            cnt[(g["kind"], "all")] += 1
            if g in read and len(read) >= 2:
                cnt[(g["kind"], "counted")] += 1
                if g["kind"] != "ordinary":
                    songs_in[g["kind"]].add(S["name"]); listing.append(dict(song=S["name"], label=g["label"], kind=g["kind"], dh=g["dh"], last=g["last"]))
    res["counts"] = {f"{k} {w}": v for (k, w), v in sorted(cnt.items())}
    res["N_songs"] = {k: len(songs_in[k]) for k in ("OPEN", "CLOSED")}
    res["power"] = {k: round(power(len(songs_in[k])), 3) for k in ("OPEN", "CLOSED")}
    res["counted_tests"] = [k for k in ("OPEN", "CLOSED") if res["power"][k] >= 0.2]
    res["grouped"] = listing
    if DRY:
        json.dump(res, open(os.path.join(HERE, "dry.json"), "w"), indent=1, default=float)
        print(json.dumps({k: res[k] for k in ("songs", "counts", "N_songs", "power", "counted_tests")})); return
    # ---- the run: ratings joined ----
    out = {}
    for r in RATERS:
        per = {"OPEN": collections.defaultdict(list), "CLOSED": collections.defaultdict(list)}; rows = []
        for S in songs:
            zb = zbars(S, r); vals = {g["iid"]: value(S, g["iid"], zb) for g in S["G"]}
            read = [g for g in S["G"] if vals[g["iid"]] is not None]
            if len(read) < 2: continue
            for g in read:
                if g["kind"] == "ordinary": continue
                others = [vals[h["iid"]] for h in read if h["iid"] != g["iid"]]
                d = vals[g["iid"]] - float(np.mean(others)); per[g["kind"]][S["name"]].append(d)
                if r == "mean": rows.append(dict(song=S["name"], label=g["label"], kind=g["kind"], dh=g["dh"], last=g["last"], d=round(d, 3)))
        o = {}
        for kind, against in (("OPEN", MARGIN), ("CLOSED", 0.0)):
            ds = np.array([np.mean(v) for v in per[kind].values()], float); n = len(ds)
            if n < 2: o[kind] = dict(n=n, mean=float(ds.mean()) if n else None); continue
            m = float(ds.mean()); se = float(ds.std(ddof=1) / math.sqrt(n)); t = (m - against) / se if se > 0 else float("nan")
            p = float(stats.t.sf(t, n - 1)) if kind == "OPEN" else float(stats.t.cdf(t, n - 1))
            o[kind] = dict(n=n, mean=round(m, 4), se=round(se, 4), t=round(t, 3), p_one_sided=p)
        if r == "mean": o["rows"] = rows
        out[str(r)] = o
    m = out["mean"]; V = {}
    for kind, what in (("OPEN", "not lower (non-inferiority at -0.05)"), ("CLOSED", "lower")):
        x = m[kind]
        if res["power"][kind] < 0.2: V[kind] = f"below power ({res['power'][kind]}): a reading only"
        elif x.get("p_one_sided") is None: V[kind] = "unreadable"
        else: V[kind] = ("holds: " if x["p_one_sided"] < ALPHA else "not shown: ") + what
    om, cm = m["OPEN"].get("mean"), m["CLOSED"].get("mean")
    sign = None if om is None or cm is None else ("page's direction (OPEN above CLOSED)" if om > cm else "against the page (OPEN at or below CLOSED)")
    V["kill"] = (("killed: " if om <= cm else "not killed: ") + sign) if (sign and min(res["power"].values()) >= 0.2) else f"not applied (power under 0.2); direction read: {sign}"
    V["raters_OPEN_above_CLOSED"] = sum(1 for r in (0, 1, 2, 3) if out[str(r)]["OPEN"].get("mean") is not None and out[str(r)]["CLOSED"].get("mean") is not None
                                        and out[str(r)]["OPEN"]["mean"] > out[str(r)]["CLOSED"]["mean"])
    res["by_rater"] = out; res["verdict"] = V
    json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
    print(json.dumps(dict(N=res["N_songs"], power=res["power"], verdict=V, mean={k: {q: m[k].get(q) for q in ("n", "mean", "se", "p_one_sided")} for k in ("OPEN", "CLOSED")},
                          raters={r: {k: out[str(r)][k].get("mean") for k in ("OPEN", "CLOSED")} for r in ("0", "1", "2", "3")}), default=float))


if __name__ == "__main__":
    main()
