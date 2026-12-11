"""PR03 away from home (PREDICTION.md): PROSODY_FIT on the CoCoPops songs, their k5 copies, and test songs' p03_ctrl made in memory.
The guard runs first and refuses, before any record is read, unless PREDICTION.md, this file and ../pr03.py are committed, unmodified and
pushed on judging-research, and the worktree's oh_measures.py, probes.py and degrade.py are the blobs the rule file names.
--dry reads nothing by PR03: it counts the pairs and controls made (coverage only).
Usage: python3 run.py [--dry]   (expects /home/claude/lv8 = origin/luthier-v8-stage1 and run_cocopops.py's output in /home/claude/dl/cocopops)."""
import os, sys, json, copy, subprocess, collections
import numpy as np
from scipy.stats import binom
HERE = os.path.dirname(os.path.abspath(__file__)); BENCH = os.path.dirname(HERE); JR = os.path.join(os.path.dirname(BENCH), "judging_research")
sys.path[:0] = [BENCH, os.path.join(JR, "run12", "experiments")]
import common12 as C12
LV8 = "/home/claude/lv8"; OUT = "/home/claude/dl/cocopops"; FW = os.path.join(LV8, "studies/framework")
BLOBS = {os.path.join(FW, "order_harmony/oh_measures.py"): "cf55fd6215a91871625c532f13a1599d32d23833",
         os.path.join(FW, "probes/probes.py"): "7c3e94b73393c7002eda9b535871aa3a22f4f569",
         os.path.join(FW, "degrade.py"): "e46fc2f37f287bdc70b4ad45d413cb66e967d338"}
DRY = "--dry" in sys.argv
if not DRY:
    for p in (os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "run.py"), os.path.join(BENCH, "pr03.py")):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: no record read")
for p, b in BLOBS.items():
    got = subprocess.run(["git", "hash-object", p], capture_output=True, text=True).stdout.strip()
    if got != b: raise SystemExit(f"REFUSED: {p} blob {got} is not {b}")
sys.path[:0] = [os.path.join(FW, "order_harmony"), FW, os.path.join(FW, "probes")]
import oh_measures as O, degrade as D, probes as P
import pr03

ALPHA = 0.05; EPS = 1e-12; CTRL_TOL = 1e-9


def cost(r):
    turns = {int(b): k for b, k in (r["key"].get("turns") or {}).items()}
    return pr03.song_cost(pr03.analyse(r, O.Rec(r, r["key"]["key"], turns or None)), "FIT")


def control(r):
    Dm = copy.deepcopy(r); V = D.Rec(Dm, r["key"]["key"], r["key"]["turns"]); n, _ = P.p03_ctrl(V, 1, None)
    ch = json.dumps(r, sort_keys=True) != json.dumps(Dm, sort_keys=True)
    bad = P.check(r, Dm, {"lead", "melody"}, "P03_ctrl") if ch else ["unchanged"]
    return (Dm if n and ch and not bad else None), n


def floor(pairs):
    per = collections.defaultdict(list); ties = wrong = left = 0; bys = collections.defaultdict(lambda: [0, 0, 0])
    for p in pairs:
        a, b = p["orig"], p["copy"]
        if a is None or b is None: left += 1; continue
        ok = b - a > EPS; t = abs(b - a) <= EPS
        per[p["song"]].append(ok); ties += t; wrong += (not ok and not t)
        bys[p["kind"]][0] += ok; bys[p["kind"]][1] += 1; bys[p["kind"]][2] += t
    N = len(per); tells = sum(1 for v in per.values() if sum(v) > len(v) / 2)
    allr = [x for v in per.values() for x in v]; n = len(allr); right = sum(allr); share = right / n if n else None
    kc = next((k for k in range(N + 1) if binom.sf(k - 1, N, 0.5) <= ALPHA), None) if N else None
    power = float(binom.sf(kc - 1, N, 0.8)) if kc is not None else 0.0
    pv = float(binom.sf(tells - 1, N, 0.5)) if N else None
    return dict(N_songs=N, tells=tells, k_crit=kc, power=round(power, 3), p_songs=pv, pairs=n, right=right, wrong=wrong, ties=ties, left_out=left,
                share=None if share is None else round(share, 3), p_pairs=float(binom.sf(right - 1, n, 0.5)) if n else None,
                by_kind={k: dict(right=v[0], n=v[1], ties=v[2]) for k, v in sorted(bys.items())})


def main():
    man = json.load(open(os.path.join(OUT, "MANIFEST.json")))
    res = dict(rule="PREDICTION.md", dry=DRY, alpha=ALPHA, blobs={os.path.relpath(p, LV8): b for p, b in BLOBS.items()}, originals={}, k5=[], k10=[], control=[])
    recs = {s: json.load(open(os.path.join(OUT, "records", f"{s}.song.json"))) for s in man["songs"]}
    ctrls = {}
    for s, r in recs.items():
        c, n = control(r); ctrls[s] = c; res["control"].append(dict(song=s, made=c is not None, lines_moved=n))
    if DRY:
        k5 = [e for e in man["copies"] if e["file"] and e["kind"] == "k5_even_rhythm"]
        k10 = [e for e in man["copies"] if e["file"] and e["kind"] == "k10_keyword_passing"]
        print(f"DRY: {len(recs)} songs; k5 copies {len(k5)} on {len({e['song'] for e in k5})} songs; k10 copies {len(k10)}; "
              f"controls made {sum(1 for c in ctrls.values() if c is not None)}")
        return
    for s, r in recs.items(): res["originals"][s] = cost(r)
    for e in man["copies"]:
        if not e["file"]: continue
        k = e["kind"]
        if k not in ("k5_even_rhythm", "k10_keyword_passing"): continue
        row = dict(song=e["song"], kind=f"{k.split('_')[0]} s{e['strength']}", clean=e["clean"], orig=res["originals"][e["song"]],
                   copy=cost(json.load(open(e["file"]))))
        res["k5" if k.startswith("k5") else "k10"].append(row)
    moved = 0; cread = 0
    for c in res["control"]:
        if ctrls[c["song"]] is None: continue
        c["orig"] = res["originals"][c["song"]]; c["copy"] = cost(ctrls[c["song"]])
        if c["orig"] is None or c["copy"] is None: c["differs"] = None; continue
        cread += 1; c["differs"] = abs(c["copy"] - c["orig"]) > CTRL_TOL; moved += c["differs"]
    F5 = floor(res["k5"]); F10 = floor(res["k10"])
    ctrl_ok = moved <= 0.25 * cread
    if F5["share"] is None: verdict = "unreadable"
    elif not ctrl_ok or F5["share"] < 0.60 or F5["tells"] <= F5["N_songs"] / 2: verdict = "out"
    elif F5["power"] >= 0.2 and F5["p_songs"] < ALPHA and F5["share"] >= 0.75: verdict = "passes the floor"
    else: verdict = "unsettled"
    ov = [v for v in res["originals"].values() if v is not None]
    res["verdict"] = dict(k5=F5, k10_reported=F10, control=dict(read=cread, moved=moved, rule_met=ctrl_ok), verdict=verdict,
                          originals_read=len(ov), originals_mean_fit=round(-float(np.mean(ov)), 3) if ov else None)
    json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1)
    v = res["verdict"]
    L = ["| test | N songs | tell | power | p (songs) | pairs | right | wrong | ties | left out | share | verdict |", "|" + "---|" * 12]
    for nm, f, vd in (("k5 (counted)", F5, verdict), ("k10 (reported)", F10, "-")):
        L.append(f"| {nm} | {f['N_songs']} | {f['tells']} | {f['power']} | {f['p_songs']:.2e} | {f['pairs']} | {f['right']} | {f['wrong']} | {f['ties']} | {f['left_out']} | {f['share']} | {vd} |")
    L += ["", "By strength: " + "; ".join(f"{k} {d['right']}/{d['n']} ({d['ties']} tie)" for k, d in {**F5['by_kind'], **F10['by_kind']}.items()),
          f"Control (p03_ctrl in memory): {moved} of {cread} moved by more than {CTRL_TOL}; rule met: {ctrl_ok}",
          f"Originals: FIT read on {v['originals_read']} of {len(recs)}, mean {v['originals_mean_fit']}"]
    open(os.path.join(HERE, "table.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    main()
