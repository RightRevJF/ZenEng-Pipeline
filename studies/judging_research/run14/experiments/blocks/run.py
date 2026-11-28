import os, sys, json, collections, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "..", "run11", "experiments")))
import common11 as C11, common14 as C, features14 as F
def cells_and_form(notes, bpb):
    w = F._with_bpb(bpb, F.F13.window, notes)
    if len(w) < 12: return None
    bars = collections.defaultdict(list)
    for o, d, p in w: bars[int(o // bpb)].append(int(round((o % bpb) * 4)))
    pats = [tuple(sorted(set(bars.get(b, [])))) for b in range(8)]
    lab = {}; form = ""
    for pt in pats:
        if not pt: form += "-"; continue
        if pt not in lab: lab[pt] = "ABCDEFGH"[len(lab)]
        form += lab[pt]
    return [pt for pt in pats if pt], form
def show(pt, bpb): s = ["."] * (bpb * 4); [s.__setitem__(i, "x") for i in pt if i < len(s)]; return "".join(s)
def table(real, eng, bpb):
    rc = collections.Counter(c for r in real for c in r[0]); ec = collections.Counter(c for r in eng for c in r[0]); R, E = sum(rc.values()), sum(ec.values())
    top = [dict(cell=show(c, bpb), real_share=n / R, engine_share=ec[c] / E) for c, n in rc.most_common(20)]
    lr = {c: math.log((rc[c] + 1) / (R + len(rc))) - math.log((ec[c] + 1) / (E + len(ec))) for c in set(rc) | set(ec)}
    over_real = [dict(cell=show(c, bpb), log_ratio=v, real_share=rc[c] / R, engine_share=ec[c] / E) for c, v in sorted(lr.items(), key=lambda t: -t[1]) if rc[c] >= 30][:15]
    over_eng = [dict(cell=show(c, bpb), log_ratio=v, real_share=rc[c] / R, engine_share=ec[c] / E) for c, v in sorted(lr.items(), key=lambda t: t[1]) if ec[c] >= 30][:15]
    rf = collections.Counter(r[1] for r in real); ef = collections.Counter(r[1] for r in eng)
    forms = [dict(form=f, real_share=n / len(real), engine_share=ef[f] / len(eng)) for f, n in rf.most_common(15)]
    eforms = [dict(form=f, engine_share=n / len(eng), real_share=rf[f] / len(real)) for f, n in ef.most_common(8)]
    top10 = [c for c, _ in rc.most_common(10)]
    return dict(real_bars=R, engine_bars=E, distinct_real=len(rc), distinct_engine=len(ec), top_real_cells=top, over_in_real=over_real, over_in_engine=over_eng,
                top_real_forms=forms, top_engine_forms=eforms, top10_real_cover_real=sum(rc[c] for c in top10) / R, top10_real_cover_engine=sum(ec[c] for c in top10) / E,
                distinct_letters_real_mean=float(np.mean([len(set(x[1]) - {'-'}) for x in real])), distinct_letters_engine_mean=float(np.mean([len(set(x[1]) - {'-'}) for x in eng])))
R = C11.rows(verbose=False); RAW = C11.C5.raw_clips(); real44 = []; real34 = []
for r in R:
    for c in r["clips"]:
        a = RAW.get(c["k"]); h = F.from_hooktheory(a, 4) if a else None
        if h: x = cells_and_form(h[0], 4); real44.append(x) if x else None
for k, a in RAW.items():
    h = F.from_hooktheory(a, 3)
    if h: x = cells_and_form(h[0], 3); real34.append(x) if x else None
eng44 = []
for s in ["50", "54", "55", "58", "60", "61", "62", "66"]:
    for e in C.engine_sections(f"/home/claude/dl/run13/b_{s}.json", 4, 400, int(s))[1]:
        x = cells_and_form(e[3], 4); eng44.append(x) if x else None
eng34 = [x for x in (cells_and_form(e[3], 3) for e in C.engine_sections("/home/claude/dl/run14/b68.json", 3, 400, 14)[1]) if x]
T4, T3 = table(real44, eng44, 4), table(real34, eng34, 3)
def per2or4(f):
    b = [i for i in range(len(f)) if f[i] != "-"]; m = [f[i] == f[i - 2] or (i >= 4 and f[i] == f[i - 4]) for i in range(2, len(f)) if f[i] != "-"]
    return float(np.mean(m)) if m else 0.0
top_form = T4["top_real_forms"][0]["form"]; top_eform = T4["top_engine_forms"][0]["form"]
P = dict(P1_top10_cover_real_40_engine_25=bool(T4["top10_real_cover_real"] >= 0.40 and T4["top10_real_cover_engine"] <= 0.25),
         P2_top_real_form_periodic=bool(per2or4(top_form) >= 0.5), top_real_form=top_form,
         P3_engine_top_form_more_letters=bool(len(set(top_eform) - {'-'}) > len(set(top_form) - {'-'})), top_engine_form=top_eform)
json.dump(dict(four_four=T4, three_four=T3, predictions=P), open(os.path.join(HERE, "result.json"), "w"), indent=1)
print(P); print("4/4 top10 cover real %.2f engine %.2f; distinct cells real %d engine %d; letters real %.2f engine %.2f" % (T4["top10_real_cover_real"], T4["top10_real_cover_engine"], T4["distinct_real"], T4["distinct_engine"], T4["distinct_letters_real_mean"], T4["distinct_letters_engine_mean"]))
for t in T4["top_real_cells"][:10]: print("  real", t["cell"], round(t["real_share"], 3), round(t["engine_share"], 3))
for t in T4["over_in_engine"][:6]: print("  engine-heavy", t["cell"], round(t["real_share"], 3), round(t["engine_share"], 3))
for t in T4["top_real_forms"][:8]: print("  form", t["form"], round(t["real_share"], 3), round(t["engine_share"], 3))
print("  engine forms", [(t["form"], round(t["engine_share"], 3)) for t in T4["top_engine_forms"][:5]])
print("3/4: top10 cover real %.2f engine %.2f; letters %.2f vs %.2f" % (T3["top10_real_cover_real"], T3["top10_real_cover_engine"], T3["distinct_letters_real_mean"], T3["distinct_letters_engine_mean"]))
for t in T3["top_real_cells"][:6]: print("  real34", t["cell"], round(t["real_share"], 3), round(t["engine_share"], 3))
