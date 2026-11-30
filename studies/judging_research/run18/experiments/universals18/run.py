"""universals18 (PREDICTION.md; notes only, no outcome): the paper's T1 (where hits sit against the oral-transmission attractors), the
Listener's Law 3 (leaps land on long notes) and the peak scores' notes side (ROOM, BIG, LOCK: hits against the engine). Engine: run 18
builds (seeds 4600 + song), sections as clips; for the peak scores only builds after the first 150 of a seeded shuffle (the Inventor
piloted on builds 0-59)."""
import os, sys, json, random, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
for d in ("run11", "run14"): sys.path.insert(0, os.path.normpath(os.path.join(EXP, "..", "..", d, "experiments")))
import common11 as C11, features14 as F14, lakh14 as L
import law3 as L3, peak18 as PK
SONGS = ["50", "54", "55", "58", "60", "61", "62", "66"]
H = json.load(open("/home/claude/dl/run15/hook15.json"))["within44"]; RAW = C11.C5.raw_clips()
def t1(clips):
    """clips: list of note lists (on, dur, pitch) in beats; intervals within phrases (split at rests of 1 beat or more)."""
    iv = []; dn = up = 0
    for c in clips:
        c = sorted(c)
        for a, b in zip(c[:-1], c[1:]):
            if b[0] - (a[0] + a[1]) >= 1.0: continue
            i = b[2] - a[2]; iv.append(i)
    iv = np.array(iv); a = np.abs(iv); nz = a[a > 0]
    hist = collections.Counter(nz.tolist()); mode = max(hist, key=hist.get) if hist else None
    return dict(n=int(len(iv)), mean_abs=float(a.mean()), share_over7=float((a > 7).mean()), nonzero_mode=int(mode), next_modes=[int(k) for k, _ in hist.most_common(4)],
                desc2_over_asc2=float((iv == -2).sum() / max((iv == 2).sum(), 1)), desc_share_1to3=float(((iv < 0) & (a <= 3) & (a >= 1)).sum() / max(((a >= 1) & (a <= 3)).sum(), 1)))
# real Hooktheory clips (whole clips), grouped by song for Law 3
byv = collections.defaultdict(list); hook_clips = []
for k, v in H.items():
    a = RAW.get(k); h = F14.from_hooktheory(a, 4) if a else None
    if h is None or len(h[0]) < 8: continue
    ns = [(float(o), float(d), int(p)) for o, d, p in h[0]]; hook_clips.append((k, ns)); byv[v["vid"]].append((ns, v.get("beat_sec")))
songs_h = [([c for c, _ in cl], float(np.median([b for _, b in cl if b]))) if any(b for _, b in cl) else ([c for c, _ in cl], None) for cl in byv.values()]
# Lakh skylines: a seeded sample of 1,000 songs (first file each), 8-bar-free whole skyline
S = json.load(open("/home/claude/dl/run12/lakh_notes_side.json")); random.Random(18).shuffle(S); lakh_clips = []
for s in S[:1000]:
    tid, md5 = s["tids"][0], s["md5s"][0]
    try: ns = L.skyline(os.path.join(L.LPD, tid[2], tid[3], tid[4], tid, md5 + ".npz"))
    except Exception: continue
    if len(ns) >= 12: lakh_clips.append([(float(o), float(d), int(q)) for o, d, q in ns])
# engine sections
eng_secs = []; eng_songs = []; eng_peak = []
for s in SONGS:
    d = json.load(open(f"/home/claude/dl/run18/e_{s}.json")); B = d["BEAT"]; bs = 60.0 / d["bpm"]; bl = d["builds"][:]; random.Random(int(s)).shuffle(bl)
    for bi, b in enumerate(bl):
        secs = collections.OrderedDict()
        for on, p, dur, sec, line, st in b: secs.setdefault(sec, []).append((on / B, (dur or 0) / B, int(p)))
        cl = [v for v in secs.values() if len(v) >= 8]
        if bi < 150: eng_secs += cl; eng_songs.append((cl, bs))
        elif bi < 400: eng_peak += [(s, c) for c in cl]
out = dict(T1=dict(hooktheory=t1([c for _, c in hook_clips]), lakh=t1(lakh_clips), engine=t1(eng_secs)))
R, ratio, D = L3.law3(songs_h); Re, ratio_e, De = L3.law3(eng_songs)
out["law3"] = dict(hooktheory=dict(R=R, landing_ratio=ratio, D_median=float(np.median(D)), n_songs=len(D), R_band_half_double=L3.law3_R_band(songs_h)),
                   engine=dict(R=Re, landing_ratio=ratio_e, D_median=float(np.median(De)) if De else None, n_songs=len(De)))
rng = random.Random(18); pick = rng.sample(hook_clips, 1500); ep = random.Random(19).sample(eng_peak, min(1500, len(eng_peak)))
sr = [PK.scores(c) for _, c in pick]; se = [PK.scores(c) for _, c in ep]
med = lambda L, k: float(np.nanmedian([x[k] for x in L]))
out["peak_notes"] = {k: dict(real=med(sr, k), engine=med(se, k), diff_points=100 * (med(sr, k) - med(se, k)),
                     engine_songs_below_real_median=int(sum(np.nanmedian([x[k] for (s, _), x in zip(ep, se) if s == ss]) < med(sr, k) for ss in SONGS))) for k in ("R1", "BIG", "LOCK")}
out["counts"] = dict(hook_clips=len(hook_clips), hook_songs=len(songs_h), lakh_songs=len(lakh_clips), engine_sections_t1=len(eng_secs), engine_peak_sections=len(ep))
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
