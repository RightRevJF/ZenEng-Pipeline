"""hook.py: FORMULAS section 8.4, the hook law in dose form (reports/formulas/rules/HOOK_DOSE_RULE.md on formulas at 44544cca),
as HookDose/PREDICTION.md maps it clause by clause. CoCoPops, the bench's 77 records, through pab.py's loader and P-c's lines (read-only).

    python3 hook.py --selftest   units, h and the readers on made-up lines
    python3 hook.py --dry        counts only: songs, lines, units, units by group, songs qualifying; no leap share or rho
    python3 hook.py --run        the reading; refuses unless hook.py and PREDICTION.md are committed, unmodified and pushed"""
import os, sys, json, math, collections
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__)); FWP = os.path.dirname(HERE); JR = os.path.dirname(os.path.dirname(FWP))
sys.path[:0] = [FWP, os.path.join(HERE, "..", "Pc"), os.path.join(JR, "run12", "experiments")]
LINE_OPTS = dict(sung="lead_or_syl", graces="keep", line_def="lyric", boundary="instance", sublabels="section", pickup="merge")
TOL = 1e-6; MIN_NOTES = 5; CAP = 6; MIN_UNITS = 4; MIN_NZ = 20


def is_chorus(name):
    return name.startswith("chorus") or name.startswith("refrain")


def exact(a, b):
    if len(a) != len(b): return False
    for x, y, v, w in zip(a, a[1:], b, b[1:]):
        if y["midi"] - x["midi"] != w["midi"] - v["midi"] or abs(y["dur"] / x["dur"] - w["dur"] / v["dur"]) > TOL: return False
    return True


def units(lines):
    """lines: list of dict(words, notes, chorus) in sung order, words non-empty. Lines are joined when they carry the same words
    (P-c's matching) or the same tune exactly (P-c's exact); a unit is a joined class, its source its first hearing.
    h = hearings whose tune is the source's exactly (source counted), capped; near = the class's size, capped;
    h_same = exact hearings with the source's words; h_new = the source and exact hearings with other words."""
    n = len(lines); par = list(range(n))
    def f(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for i in range(n):
        for j in range(i + 1, n):
            if lines[i]["words"] == lines[j]["words"] or exact(lines[i]["notes"], lines[j]["notes"]):
                a, b = f(i), f(j)
                if a != b: par[max(a, b)] = min(a, b)
    cl = collections.defaultdict(list)
    for i in range(n): cl[f(i)].append(i)
    out = []
    for root, mem in sorted(cl.items()):
        src = lines[mem[0]]
        ex = [i for i in mem if exact(lines[i]["notes"], src["notes"])]
        out.append(dict(src=mem[0], notes=src["notes"], chorus=src["chorus"], straddle=len({lines[i]["chorus"] for i in mem}) > 1,
                        h=min(len(ex), CAP), near=min(len(mem), CAP),
                        h_same=min(sum(1 for i in ex if lines[i]["words"] == src["words"]), CAP),
                        h_new=min(1 + sum(1 for i in ex if lines[i]["words"] != src["words"]), CAP)))
    return out


def moves(notes):
    return [b["midi"] - a["midi"] for a, b in zip(notes, notes[1:])]


def leap_share(notes, t=5):
    m = moves(notes); return sum(1 for x in m if abs(x) >= t) / len(m)


def mean_abs(notes):
    return float(np.mean([abs(x) for x in moves(notes)]))


def surprise_fn(U):
    """each move's surprise from the song's own step (signed interval) frequencies, counted over distinct lines (units) only"""
    c = collections.Counter(x for u in U for x in moves(u["notes"])); N = sum(c.values())
    return lambda notes: float(np.mean([-math.log2(c[x] / N) for x in moves(notes)]))


def rho(U, hkey, bold):
    if len(U) < MIN_UNITS or len({u[hkey] for u in U}) < 2: return None
    b = [bold(u["notes"]) for u in U]
    if len(set(b)) < 2: return 0.0
    r = stats.spearmanr([u[hkey] for u in U], b)[0]
    return 0.0 if r is None or np.isnan(r) else float(r)


def sign(rs):
    rs = [r for r in rs if r is not None]; nz = [r for r in rs if abs(r) > 1e-12]; pos = sum(1 for r in nz if r > 0)
    p = float(stats.binomtest(pos, len(nz), 0.5, alternative="greater").pvalue) if nz else 1.0
    return dict(songs=len(rs), zeros=len(rs) - len(nz), positive=pos, negative=len(nz) - pos, p=p,
                median=float(np.median(rs)) if rs else None)


def outcome(t):
    nz = t["positive"] + t["negative"]
    if nz < MIN_NZ: return "under power (no pass): unsettled, printed as read"
    if t["positive"] <= t["negative"]: return "kill (falling)" if t["positive"] < t["negative"] else "kill (by the letter; level)"
    if t["p"] < 0.05: return "pass (rising)"
    if 0.4 <= t["positive"] / nz <= 0.6: return "flat"
    return "unsettled"


def selftest():
    f = 0
    def L(ms, w, ch=False, ds=None): return dict(words=w, chorus=ch, notes=[dict(midi=m, dur=d) for m, d in zip(ms, ds or [1] * len(ms))])
    A = L([60, 62, 64, 65, 67], "a"); A2 = L([62, 64, 66, 67, 69], "b")          # same tune, new words
    A3 = L([60, 62, 64, 65, 72], "a")                                            # same words, varied
    B = L([60, 67, 60, 67, 60], "c"); C = L([60, 60, 60, 60, 60], "d")
    U = units([A, B, A2, A3, C, A])
    got = sorted((len(u["notes"]), u["h"], u["near"], u["h_same"], u["h_new"]) for u in U)
    want = sorted([(5, 3, 4, 2, 2), (5, 1, 1, 1, 1), (5, 1, 1, 1, 1)])
    f += int(got != want)
    if got != want: print("FAIL units", got, want)
    f += int(abs(leap_share(B["notes"]) - 1.0) > 1e-12) + int(abs(leap_share(A["notes"])) > 1e-12)
    f += int(abs(leap_share(L([60, 67, 60, 65, 65], "x")["notes"], 7) - 0.5) > 1e-12)
    s = surprise_fn(U); f += int(not s(B["notes"]) > s(A["notes"]))
    UU = [dict(h=h, notes=n) for h, n in [(1, A["notes"]), (2, B["notes"]), (3, B["notes"]), (1, C["notes"])]]
    f += int(not (rho(UU, "h", leap_share) > 0))
    f += int(rho(UU[:3], "h", leap_share) is not None)
    t = sign([0.5] * 15 + [-0.2] * 5 + [0.0, None]); f += int(t["positive"] != 15 or t["zeros"] != 1 or outcome(t) != "pass (rising)")
    print(f"selftest: 8 checks, {f} failures"); return f


def load():
    import pab, pc
    songs, skipped = pab.load_corpus(); out = {}; nolab = []
    for S in songs:
        if not S["bench"]: continue
        name = os.path.basename(S["path"]).replace(".varms.hum", "")
        if not S["labels"]: nolab.append(name); continue
        lines, sung, info = pab.build_lines(S, LINE_OPTS)
        Ls = [dict(words=pc.words(L["notes"], pab._text), notes=L["notes"], chorus=is_chorus(info["names"][L["sec"]])) for L in lines]
        Ls = [x for x in Ls if x["words"]]
        U = units(Ls)
        out[name] = dict(lines=len(Ls), units_all=len(U), U=[u for u in U if len(u["notes"]) >= MIN_NOTES], short=sum(1 for u in U if len(u["notes"]) < MIN_NOTES))
    return out, skipped, nolab


def main():
    a = sys.argv[1:]
    if "--selftest" in a: sys.exit(selftest())
    D, skipped, nolab = load()
    def grp(x, ch): return [u for u in x["U"] if u["chorus"] == ch]
    if "--dry" in a:
        q = {s: rho([dict(h=u["h"], notes=[dict(midi=0)] * 2) for u in grp(x, False)], "h", lambda n: 0) is not None for s, x in D.items()}
        r = dict(songs=len(D), skipped=skipped, no_labels=nolab, lines=sum(x["lines"] for x in D.values()),
                 units=sum(x["units_all"] for x in D.values()), units_under_5_notes=sum(x["short"] for x in D.values()),
                 units_kept=dict(CHORUS=sum(len(grp(x, True)) for x in D.values()), OTHER=sum(len(grp(x, False)) for x in D.values())),
                 straddling_units=sum(1 for x in D.values() for u in x["U"] if u["straddle"]),
                 h_counts_OTHER=dict(sorted(collections.Counter(u["h"] for x in D.values() for u in grp(x, False)).items())),
                 h_counts_CHORUS=dict(sorted(collections.Counter(u["h"] for x in D.values() for u in grp(x, True)).items())),
                 songs_qualifying_OTHER=sum(q.values()))
        json.dump(r, open(os.path.join(HERE, "dry.json"), "w"), indent=1); print(json.dumps(r, indent=1)); return
    if "--run" in a:
        import common12 as C12
        for p in (os.path.abspath(__file__), os.path.join(HERE, "PREDICTION.md")):
            if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed")
        res = dict(rule="HOOK_DOSE_RULE.md at 44544cca")
        R = {s: rho(grp(x, False), "h", leap_share) for s, x in D.items()}
        t = sign(R.values()); res["of_record"] = dict(test=t, outcome=outcome(t), rho=R)
        B = {}
        def read(hkey, bold, ch=False, drop_top=False):
            rr = {}
            for s, x in D.items():
                U = grp(x, ch)
                if drop_top and U:
                    top = max(range(len(U)), key=lambda i: (U[i][hkey], -i)); U = U[:top] + U[top + 1:]
                rr[s] = rho(U, hkey, bold)
            tt = sign(rr.values()); return dict(test=tt, outcome=outcome(tt))
        B["near_count"] = read("near", leap_share)
        B["h_same_words_only"] = read("h_same", leap_share)
        B["h_new_words_only"] = read("h_new", leap_share)
        B["bold_share_7"] = read("h", lambda n: leap_share(n, 7))
        B["bold_mean_abs_move"] = read("h", mean_abs)
        rq = {}
        for s, x in D.items():
            sf = surprise_fn(x["U"]); rq[s] = rho(grp(x, False), "h", sf)
        tq = sign(rq.values()); B["bold_Q3_surprise"] = dict(test=tq, outcome=outcome(tq))
        B["CHORUS_whole"] = read("h", leap_share, ch=True)
        B["CHORUS_most_heard_left_out"] = read("h", leap_share, ch=True, drop_top=True)
        step = {}
        for s, x in D.items():
            c, o = grp(x, True), grp(x, False)
            if c and o: step[s] = float(np.mean([leap_share(u["notes"]) for u in c]) - np.mean([leap_share(u["notes"]) for u in o]))
        B["step_between_groups"] = dict(songs=len(step), chorus_bolder=sum(1 for v in step.values() if v > 0),
                                        other_bolder=sum(1 for v in step.values() if v < 0), equal=sum(1 for v in step.values() if v == 0),
                                        median=float(np.median(list(step.values()))) if step else None,
                                        p_two_sided=float(stats.binomtest(sum(1 for v in step.values() if v > 0), sum(1 for v in step.values() if v != 0)).pvalue) if step else None)
        lv = {}
        for ch, g in ((False, "OTHER"), (True, "CHORUS")):
            pooled = collections.defaultdict(list); rising = 0; have3 = 0
            for s, x in D.items():
                per = collections.defaultdict(list)
                for u in grp(x, ch):
                    k = "h1" if u["h"] == 1 else "h2_3" if u["h"] <= 3 else "h4+"
                    per[k].append(leap_share(u["notes"])); pooled[k].append(leap_share(u["notes"]))
                if all(per[k] for k in ("h1", "h2_3", "h4+")):
                    have3 += 1; m = [np.mean(per[k]) for k in ("h1", "h2_3", "h4+")]; rising += int(m[0] < m[1] < m[2])
            lv[g] = dict(mean={k: (float(np.mean(v)), len(v)) for k, v in sorted(pooled.items())}, songs_with_three_levels=have3, songs_rising=rising)
        B["three_levels"] = lv
        B["counts"] = dict(songs=len(D), no_labels=nolab, OTHER_songs_read=t["songs"], units_kept_OTHER=sum(len(grp(x, False)) for x in D.values()),
                           units_kept_CHORUS=sum(len(grp(x, True)) for x in D.values()))
        # the rule's two named exceptions to a reading of record
        notes = []
        if res["of_record"]["outcome"].startswith("kill") and B["near_count"]["outcome"].startswith("pass"):
            notes.append("kill on the exact count with a pass on the near count: unsettled by confound 2")
        if res["of_record"]["outcome"] == "flat" and tq["p"] < 0.05 and tq["positive"] + tq["negative"] >= MIN_NZ:
            notes.append("leap share flat where Q3's surprise rises: unsettled, the proxy was blind")
        res["exceptions_applied"] = notes; res["beside"] = B
        json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1)
        print(json.dumps(dict(of_record={k: v for k, v in res["of_record"].items() if k != "rho"}, exceptions=notes, beside=B), indent=1))


if __name__ == "__main__":
    main()
