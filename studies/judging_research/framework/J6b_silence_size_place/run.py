"""J6b (PREDICTION.md): D2 by the silence's length and by place in the song, on CoCoPops, within song, scored by the rule file.
J6's parser, events, responses and fit are imported from ../J6_moments/run.py unchanged. The guard refuses, before any rating is read, unless
PREDICTION.md and this file (and J6's run.py) are committed, unmodified and pushed. --dry puts seeded noise in place of every rating and rms.
Usage: python3 run.py [--dry]   (CoCoPops clone at /home/claude/corp/CoCoPops, outside the repository; CC BY-NC 4.0)."""
import os, sys, math, json, random, collections, importlib.util
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); JR = os.path.dirname(FW)
sys.path[:0] = [os.path.join(JR, "run12", "experiments")]
import common12 as C12
DRY = "--dry" in sys.argv
if not DRY:
    for p in (os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "run.py")):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: no rating read")
spec = importlib.util.spec_from_file_location("j6", os.path.join(FW, "J6_moments", "run.py")); J6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(J6)
K = 7; ALPHA = 0.05 / K; DEFF = 3.0; EFFECT = 0.25; EFFECT_DOSE = 0.10
TESTS = ["ONE", "TWO", "BAR", "DOSE", "CHORUS", "FIRST", "LAST_THIRD"]


def barlen(meter):
    up, lo = meter
    if lo == 8: return up / 3.0
    if lo == 2: return 2.0 * up
    return float(up)


def song_rows(S):
    """per analysable bar in J6's D2 sets: x (1 event, 0 control), the longest D2 silence in beats, places"""
    bars, notes = S["bars"], S["notes"]; nb = len(bars)
    longest = collections.defaultdict(float)
    for n in notes:
        if n["stress"] and n["content"] and n["rest_before"]:
            L = n["gap"] / bars[n["bar"]]["beat"]
            longest[n["bar"]] = max(longest[n["bar"]], L)
    sung = [i for i in S["info"] if S["info"][i]["sung"]]
    first_inst = sung[0] if sung else None
    ts = [b["ts"] for b in bars if b["ts"] is not None]
    t0, t1 = (min(ts), max(ts)) if ts else (0, 0)
    rows = []
    for b, x in S["E"]["SILENCE_BEFORE_WORD"]:
        iid = bars[b]["inst"]
        lab = S["labels"][iid] if iid is not None and 0 <= iid < len(S["labels"]) else ""
        L = longest.get(b) if x == 1 else None
        bl = barlen(bars[b]["meter"])
        grp = None
        if x == 1:
            assert L is not None and L >= 1 - 1e-9
            grp = "ONE" if L < 2 - 1e-9 else ("TWO" if L < bl - 1e-9 else "BAR")
        sect_open = iid is not None and S["info"].get(iid, {}).get("bars", [None])[0] == b
        rows.append(dict(b=b, x=x, L=L, grp=grp, bl=bl, CHORUS=int(lab == "chorus"), FIRST=int(iid is not None and iid == first_inst),
                         LAST_THIRD=int(bars[b]["ts"] is not None and t1 > t0 and bars[b]["ts"] >= t0 + 2.0 / 3.0 * (t1 - t0)), sect_open=sect_open))
    return rows


def fitrows(songs, r, sel, xf, extra=()):
    """rows (song, y, x, FH, SAL, extra...) for J6.fit; covs index into FH, SAL, extra"""
    out = []
    for S in songs:
        R = S["R"][("A", r)]
        for w in S["J6b"]:
            if not sel(w) or w["b"] not in R: continue
            out.append((S["name"], R[w["b"]], xf(w), S["FH"][w["b"]], S["SAL"][w["b"]]) + tuple(f(w) for f in extra))
    return out


def fit_int(songs, r, place):
    """y on x, place, x*place, FH, SAL demeaned within song; returns the x*place coefficient (J6.fit puts the first regressor first)"""
    rows = fitrows(songs, r, lambda w: True, lambda w: w["x"] * w[place], extra=(lambda w: w["x"], lambda w: w[place]))
    return J6.fit(rows, [0, 1, 2, 3])


def main():
    rng = random.Random(20261210)
    import glob
    files = sorted(glob.glob(os.path.join(J6.DATA, "*.varms.hum"))); songs = []; skipped = {}
    for f in files:
        try:
            S = J6.parse(f, rng); J6.words_and_stress(S); J6.features(S); S["R"] = J6.responses(S); S["E"], S["X"] = J6.events(S)
            S["J6b"] = song_rows(S); songs.append(S)
        except Exception as e:
            skipped[os.path.basename(f)] = str(e)[:120]
    z1 = stats.norm.ppf(1 - ALPHA); z2 = stats.norm.ppf(1 - ALPHA / 2)
    res = dict(rule="PREDICTION.md", dry=DRY, K=K, alpha=ALPHA, songs=len(songs), skipped=skipped, tests={}, readings={})

    def counts(sel_e, sel_c):
        by = collections.defaultdict(lambda: [0, 0])
        for S in songs:
            for w in S["J6b"]:
                if w["x"] == 1 and sel_e(w): by[S["name"]][0] += 1
                elif w["x"] == 0 and sel_c(w): by[S["name"]][1] += 1
        both = {s: v for s, v in by.items() if v[0] and v[1]}
        return sum(v[0] for v in both.values()), sum(v[1] for v in both.values()), len(both)

    for t in TESTS:
        o = {}
        if t in ("ONE", "TWO", "BAR"):
            sel = lambda w, t=t: w["x"] == 0 or w["grp"] == t
            ne, nc, g = counts(lambda w, t=t: w["grp"] == t, lambda w: True)
            pw = float(stats.norm.cdf(EFFECT / math.sqrt(DEFF * (1 / ne + 1 / nc)) - z1)) if ne and nc else 0.0
            o.update(n_event=ne, n_control=nc, songs_both=g)
            fr = lambda r: J6.fit(fitrows(songs, r, sel, lambda w: w["x"]), [0, 1]); side = 1
        elif t == "DOSE":
            sel = lambda w: w["x"] == 1
            by = collections.defaultdict(list)
            for S in songs:
                for w in S["J6b"]:
                    if w["x"] == 1: by[S["name"]].append(math.log2(w["L"]))
            xs = np.concatenate([np.array(v) - np.mean(v) for v in by.values()]) if by else np.array([])
            vx = float(xs.var()) if len(xs) else 0.0
            pw = float(stats.norm.cdf(EFFECT_DOSE / math.sqrt(DEFF / (len(xs) * vx)) - z1)) if vx > 0 else 0.0
            o.update(n=len(xs), var_x=round(vx, 3), songs=len(by))
            fr = lambda r: J6.fit(fitrows(songs, r, sel, lambda w: math.log2(w["L"])), [0, 1]); side = 1
        else:
            pl = t
            cin = counts(lambda w, pl=pl: w[pl] == 1, lambda w, pl=pl: w[pl] == 1); cout = counts(lambda w, pl=pl: w[pl] == 0, lambda w, pl=pl: w[pl] == 0)
            ns = [cin[0], cin[1], cout[0], cout[1]]
            pw = float(stats.norm.cdf(EFFECT / math.sqrt(DEFF * sum(1 / n for n in ns)) - z2)) if all(ns) else 0.0
            o.update(event_in=cin[0], control_in=cin[1], songs_in=cin[2], event_out=cout[0], control_out=cout[1], songs_out=cout[2])
            fr = lambda r, pl=pl: fit_int(songs, r, pl); side = 2
        o["power"] = round(pw, 3); o["counted"] = pw >= 0.2
        f = fr("mean")
        if f and math.isfinite(f["t"]):
            p = float(stats.t.sf(f["t"], f["df"])) if side == 1 else float(2 * stats.t.sf(abs(f["t"]), f["df"]))
            o.update(beta=f["beta"], se=f["se"], t=f["t"], df=f["df"], G=f["G"], n_rows=f["n"], p=p, sided=side)
            o["raters"] = [(fr(r) or {}).get("beta") for r in (0, 1, 2, 3)]
            same = sum(1 for x in o["raters"] if x is not None and (x > 0) == (f["beta"] > 0) and x != 0)
            o["raters_same_sign"] = same
            if not o["counted"]: v = "reading only (power below 0.2)"
            elif side == 1:
                v = "killed" if f["beta"] <= 0 else ("holds (a lead)" if p < ALPHA and same >= 3 else "unsettled")
            else:
                v = ("differs: " + ("larger" if f["beta"] > 0 else "smaller") + " in " + t) if p < ALPHA and same >= 3 else "no difference shown"
        else: v = "no estimate"
        o["verdict"] = v; res["tests"][t] = o
        print(t, {k: (round(x, 4) if isinstance(x, float) else x) for k, x in o.items() if k != "raters"}, flush=True)

    # readings
    def rd(name, sel, xf=lambda w: w["x"]):
        f = J6.fit(fitrows(songs, "mean", sel, xf), [0, 1]) or {}
        n_e = sum(1 for S in songs for w in S["J6b"] if sel(w) and w["x"] == 1 and w["b"] in S["R"][("A", "mean")])
        res["readings"][name] = dict(events=n_e, **{k: v for k, v in f.items()})
    for pl in ("CHORUS", "FIRST", "LAST_THIRD"):
        rd(f"D2 within {pl}", lambda w, pl=pl: w[pl] == 1); rd(f"D2 outside {pl}", lambda w, pl=pl: w[pl] == 0)
    rd("BAR, one bar (under two bars) vs control", lambda w: w["x"] == 0 or (w["grp"] == "BAR" and w["L"] < 2 * w["bl"] - 1e-9))
    rd("BAR, two bars or more vs control", lambda w: w["x"] == 0 or (w["grp"] == "BAR" and w["L"] >= 2 * w["bl"] - 1e-9))
    rd("BAR without section-opening bars vs control (control also without)", lambda w: not w["sect_open"] and (w["x"] == 0 or w["grp"] == "BAR"))
    grp_n = collections.Counter(w["grp"] for S in songs for w in S["J6b"] if w["x"] == 1)
    res["group_counts"] = dict(grp_n)
    json.dump(res, open(os.path.join(HERE, "result_dry.json" if DRY else "result.json"), "w"), indent=1, default=float)
    fm = lambda x: "-" if x is None else (("%.3f" % x) if isinstance(x, float) else str(x))
    L = ["| # | test | power | counted | n | beta (sd) | se | p | raters same sign | verdict |", "|" + "---|" * 10]
    for i, t in enumerate(TESTS, 1):
        o = res["tests"][t]
        n = (f"{o.get('n_event')} / {o.get('n_control')} ({o.get('songs_both')} songs)" if t in ("ONE", "TWO", "BAR") else
             (f"{o.get('n')} event bars, {o.get('songs')} songs" if t == "DOSE" else
              f"in {o.get('event_in')}/{o.get('control_in')}, out {o.get('event_out')}/{o.get('control_out')}"))
        L.append(f"| {i} | {t} | {o['power']} | {o['counted']} | {n} | {fm(o.get('beta'))} | {fm(o.get('se'))} | {fm(o.get('p'))} | {o.get('raters_same_sign', '-')} of 4 | {o['verdict']} |")
    L += ["", "Readings (not verdicts):"] + [f"- {k}: beta {v.get('beta', float('nan')):.3f}, se {v.get('se', float('nan')):.3f}, {v['events']} event bars" for k, v in res["readings"].items()]
    L += ["", f"Event bars by group: {dict(grp_n)}. Songs read: {len(songs)}; skipped: {len(skipped)}."]
    open(os.path.join(HERE, "table_dry.md" if DRY else "table.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
