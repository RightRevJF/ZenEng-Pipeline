import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import common14 as C
H = json.load(open("/home/claude/dl/run14/hook14.json"))["within44"]; names = sorted(next(iter(H.values()))["f"])
Xr = C.mat([v["f"] for v in H.values()], names); ix = {n: i for i, n in enumerate(names)}
q = lambda n, p: float(np.nanpercentile(Xr[:, ix[n]], p))
thrA = q("rhythm_rep3", 25); thrB = q("unison_share", 75)
SONGS = ["50", "54", "55", "58", "60", "61", "62", "66"]; secs = {}
for s in SONGS: secs[s] = C.engine_sections(f"/home/claude/dl/run13/b_{s}.json", 4, 400, int(s))[1]
WATCH = ["unison_share", "top_pc_share", "phrase_notes", "phrase_range", "rhythm_rep3"]
out = dict(thresholds=dict(A_rhythm_rep3_at_least=thrA, B_unison_share_at_most=thrB), real_medians={n: q(n, 50) for n in WATCH}, songs={})
for s in SONGS:
    others = np.vstack([C.mat([e[2] for e in secs[t]], names) for t in SONGS if t != s]); score = C.fit(Xr, others)
    E = secs[s]; Xe = C.mat([e[2] for e in E], names); sc = score(Xe); b = np.array([e[0] for e in E])
    builds = sorted(set(b.tolist()))
    def bval(col): v = {k: np.nanmedian(Xe[b == k, ix[col]]) for k in builds}; return v
    real_b = {k: float(np.median(sc[b == k])) for k in builds}; rr = bval("rhythm_rep3"); un = bval("unison_share"); W = {n: bval(n) for n in WATCH}
    def summ(keep):
        ks = [k for k in builds if keep(k)]
        if not ks: return dict(kept_share=0.0)
        return dict(kept_share=len(ks) / len(builds), realness_median=float(np.median([real_b[k] for k in ks])), **{n: float(np.median([W[n][k] for k in ks])) for n in WATCH})
    out["songs"][s] = dict(builds=len(builds), all=summ(lambda k: True), A=summ(lambda k: rr[k] >= thrA), B=summ(lambda k: un[k] <= thrB), AB=summ(lambda k: rr[k] >= thrA and un[k] <= thrB))
S = out["songs"]; R = out["real_medians"]
def toward(n, g): return sum(1 for s in SONGS if S[s][g].get("kept_share", 0) > 0 and abs(S[s][g][n] - R[n]) < abs(S[s]["all"][n] - R[n]))
out["predictions"] = dict(
    P1_A_keeps_10pct_in_6_of_8=sum(S[s]["A"]["kept_share"] >= 0.10 for s in SONGS) >= 6,
    P2_A_realness_up_0_5=bool(np.median([S[s]["A"]["realness_median"] - S[s]["all"]["realness_median"] for s in SONGS if S[s]["A"].get("kept_share")]) >= 0.5),
    P3_A_phrase_notes_toward_real_songs=toward("phrase_notes", "A"),
    P4_B_keeps_10pct_in_6_of_8=sum(S[s]["B"]["kept_share"] >= 0.10 for s in SONGS) >= 6,
    P5_B_realness_up_0_5=bool(np.median([S[s]["B"]["realness_median"] - S[s]["all"]["realness_median"] for s in SONGS if S[s]["B"].get("kept_share")]) >= 0.5))
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
print(json.dumps(out["thresholds"]), out["real_medians"]); print(out["predictions"])
for s in SONGS:
    a = S[s]; print(s, "kept A %.2f B %.2f AB %.2f" % (a["A"]["kept_share"], a["B"]["kept_share"], a["AB"].get("kept_share", 0)),
                    "| realness all %.2f A %.2f B %.2f AB %s" % (a["all"]["realness_median"], a["A"].get("realness_median", np.nan), a["B"].get("realness_median", np.nan), a["AB"].get("realness_median")),
                    "| phrase_notes all %.1f A %.1f | unison all %.2f A %.2f" % (a["all"]["phrase_notes"], a["A"].get("phrase_notes", np.nan), a["all"]["unison_share"], a["A"].get("unison_share", np.nan)))
