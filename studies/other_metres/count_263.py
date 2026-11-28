"""PREDICTION_263.md.  python3 studies/other_metres/count_263.py RECORD.song.json ... -> RESULT_263.json"""
import os, sys, json, gzip, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "loop_less_reading")]
import hooktheory_tables as HT
def repetition(s, n=3):
    seen = set(); rep = tot = 0
    for i in range(len(s) - n + 1):
        g = tuple(s[i:i + n]); tot += 1; rep += g in seen; seen.add(g)
    return rep / tot if tot else 0.0
def ch_rep(seq):
    m = []
    for x in seq:
        if not m or m[-1] != x: m.append(x)
    return repetition(m) if len(m) >= 4 else None
q = lambda v: [round(float(x), 3) for x in np.percentile(v, [25, 50, 75])] if len(v) else None
D = json.load(gzip.open(HT.SRC)); songs = collections.defaultdict(lambda: collections.defaultdict(list))
for k, x in D.items():
    a = x["annotations"]; m = a["meters"]
    if len(m) != 1 or "HARMONY" not in x["tags"] or HT.left_out(x["hooktheory"]) or not a.get("harmony"): continue
    sig = (m[0]["beats_per_bar"], m[0]["beat_unit"])
    if sig not in ((4, 4), (3, 4), (6, 8)): continue
    bpb = sig[0]; h = sorted(a["harmony"], key=lambda c: c["onset"]); ch = [(c["onset"], (c["root_pitch_class"], tuple(c["root_position_intervals"]))) for c in h]
    span = h[-1]["offset"] - h[0]["onset"]; bars = span / bpb
    if bars < 2: continue
    changes = sum(1 for a_, b_ in zip(ch, ch[1:]) if a_[1] != b_[1]); al = (x.get("alignment") or {}).get("refined") or (x.get("alignment") or {}).get("user"); secs = None
    if al and len(al["beats"]) >= 2: secs = (al["times"][-1] - al["times"][0]) / (al["beats"][-1] - al["beats"][0]) * span
    first8 = [c for o, c in ch if o - h[0]["onset"] < 8 * bpb]; r8 = ch_rep(first8) if bars >= 8 else None
    songs["%d/%d" % sig][(x["hooktheory"]["artist"], x["hooktheory"]["song"])].append(dict(cpb=changes / bars, cps=changes / secs if secs else None, r8=r8, bars=bars))
out = {"clips by metre, by song": {}}
for sig, S in songs.items():
    cpb = [float(np.mean([c["cpb"] for c in v])) for v in S.values()]; cps = [float(np.mean([c["cps"] for c in v if c["cps"]])) for v in S.values() if any(c["cps"] for c in v)]; r8 = [float(np.mean([c["r8"] for c in v if c["r8"] is not None])) for v in S.values() if any(c["r8"] is not None for c in v)]
    out["clips by metre, by song"][sig] = dict(songs=len(S), changes_a_bar_quartiles=q(cpb), changes_a_second_quartiles=q(cps), songs_with_8_bars=len(r8), chord_repetition_first_8_bars_quartiles=q(r8), the_same_90th=round(float(np.percentile(r8, 90)), 3) if r8 else None)
c = out["clips by metre, by song"]; out["mark a"] = dict(factor_3_4_over_4_4=round(c["3/4"]["changes_a_bar_quartiles"][1] / c["4/4"]["changes_a_bar_quartiles"][1], 3), sound=bool(c["3/4"]["changes_a_bar_quartiles"][1] >= 0.5 and c["4/4"]["changes_a_bar_quartiles"][1] >= 0.5 and c["3/4"]["songs"] >= 100), factor_6_8=round(c["6/8"]["changes_a_bar_quartiles"][1] / c["4/4"]["changes_a_bar_quartiles"][1], 3) if "6/8" in c else None, per_second_factor_3_4=round(c["3/4"]["changes_a_second_quartiles"][1] / c["4/4"]["changes_a_second_quartiles"][1], 3))
eng = collections.defaultdict(list); per = {}
for f in sys.argv[1:]:
    j = json.load(open(f)); nm = f.split("/")[-2]; per[nm] = {}
    for sec, bars in j["chords"].items():
        kind = "verse" if sec.startswith("Verse") else "chorus" if sec.startswith("Chorus") else None
        if not kind: continue
        seq = [t for b in bars for t in b.split()]; s8 = [t for b in bars[:8] for t in b.split()]; ch_ = sum(1 for a_, b_ in zip(seq, seq[1:]) if a_ != b_)
        d = dict(bars=len(bars), changes_a_bar=round(ch_ / len(bars), 3), rep_first_8=ch_rep(s8), rep_whole=ch_rep(seq)); per[nm][sec] = d; eng[kind].append(d)
out["engine, seen pop 3/4 picks"] = {k: dict(sections=len(v), changes_a_bar_quartiles=q([d["changes_a_bar"] for d in v]), rep_first_8_quartiles=q([d["rep_first_8"] for d in v if d["rep_first_8"] is not None]), sections_with_too_few_chords_in_8_bars=sum(d["rep_first_8"] is None for d in v), rep_whole_section_quartiles=q([d["rep_whole"] for d in v if d["rep_whole"] is not None])) for k, v in eng.items()}
if eng.get("verse"):
    ev = out["engine, seen pop 3/4 picks"]["verse"]["rep_first_8_quartiles"]; out["mark b"] = dict(engine_verses_median_first_8=ev[1] if ev else None, clips_3_4_75th=c["3/4"]["chord_repetition_first_8_bars_quartiles"][2], loops_more=bool(ev and ev[1] > c["3/4"]["chord_repetition_first_8_bars_quartiles"][2]))
out["engine, by record"] = per
json.dump(out, open(os.path.join(HERE, "RESULT_263.json"), "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "engine, by record"}, indent=1))
