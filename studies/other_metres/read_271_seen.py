"""749.271: the seen 6/8 lyrics with and without the derived judge.  python3 read_271_seen.py DIR (holding u<N>/ and d<N>/ records) [OUT.json] -> SEEN_271.json (or OUT.json) and a table"""
import os, sys, json, subprocess, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, "..", "..", "lib", "luthier")]
import metre_engine as M
D, U = sys.argv[1], sys.argv[2]; out = {}; rows = []
def watched(j):
    sp = j["spec"]; E = M.Engine(sp); ns = [dict(on=n["on"], dur=n["dur"], p=n["midi"], sec=n["sec"], line=n["line"]) for n in j["melody"]["notes"] if n.get("melisma") != "second"]; secs = []
    for n in ns:
        if n["sec"] not in secs: secs.append(n["sec"])
    d16 = []; ra = []; fa = []
    for sc in secs:
        v = [n for n in ns if n["sec"] == sc]; bars = collections.OrderedDict()
        for n in sorted(v, key=lambda n: n["on"]): bars.setdefault(n["on"] // E.BAR, []).append(n["on"] % E.BAR)
        if len(bars) >= 16: d16.append(len(set(tuple(x) for x in list(bars.values())[:16])))
        if len(bars) >= 8: r = E.readings(v); ra.append(r["bars on a rhythm already sung"]); fa.append(r["bars on a figure already sung"])
    return dict(bar_rhythms_in_16_bars_by_section=d16, rhythm_again_by_section_median=round(float(np.median(ra)), 3), figure_again_by_section_median=round(float(np.median(fa)), 3))
for n in (52, 61, 50, 49, 58):
    o = {}
    for a, base in (("without", U), ("with", D)):
        f = f"{base}/{'u' if a == 'without' else 'd'}{n}/lyric{n}.song.json"; j = json.load(open(f)); z = j["judge7"]; r = json.loads(subprocess.run([sys.executable, os.path.join(HERE, "read_package.py"), f.replace(".song.json", ".json"), f, "none"], capture_output=True, text=True).stdout)
        o[a] = dict(pool=(z["derived_judge"].get("then_past_the_two_on_beat_floors", z["derived_judge"]["past_the_old_charge_and_the_derived_judge"]) if a == "with" else z["pass_the_gate"]), derived_judge=z.get("derived_judge"), pick=j["melody"]["pick"], old_distance_of_the_pick_watched=z["pick_distance"], marks_missed=r["missed"], pick_figures=r["pick"], judge_ran=r["judge_ran"], switch_in_the_record=bool(j["spec"].get("judge_derived")), watched=watched(j))
    out[str(n)] = o; w = o["with"]; u = o["without"]
    rows.append(f"| {n} | {u['pool']} | {w['pool']} | {'the same' if w['pick'] == u['pick'] else 'another'} | {', '.join(w['marks_missed']) or 'none'} | {w['pick_figures']['onsets_on_the_beat']} ({u['pick_figures']['onsets_on_the_beat']}) | {w['pick_figures']['onsets_on_the_first_beat']} ({u['pick_figures']['onsets_on_the_first_beat']}) | {w['pick_figures']['range']} ({u['pick_figures']['range']}) | {w['old_distance_of_the_pick_watched']} ({u['old_distance_of_the_pick_watched']}) | {w['watched']['bar_rhythms_in_16_bars_by_section']} | {w['watched']['rhythm_again_by_section_median']}, {w['watched']['figure_again_by_section_median']} | {w['derived_judge']['J2']}, {w['derived_judge']['J3']}, {w['derived_judge']['J4']}, {w['derived_judge']['J5']} |")
json.dump(out, open(os.path.join(HERE, sys.argv[3] if len(sys.argv) > 3 else "SEEN_271.json"), "w"), indent=1)
print("| Song's words | Pool without | Pool with | Pick | 6/8 marks the pick misses with the switch | Onsets on the beat, with (without) | On the first beat | Range | Old distance, watched | Bar rhythms in 16 bars, by section | Rhythm again, figure again, by section | Living builds inside J2, J3, J4, J5, in 100 |\n|---|---|---|---|---|---|---|---|---|---|---|---|"); print("\n".join(rows))
