"""749.278: the three arms on the seen 6/8 lyrics.  python3 read_278_arms.py DIR -> RESULT_278_arms.json and a table (LUTHIER_TABLE_6_8 set as the package sets it)"""
import os, sys, json, subprocess, collections
HERE = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1]; out = {}; rows = []; WATCHED = {"notes a bar", "onsets on the beat", "onsets on the first beat"}
for n in (52, 61, 50, 49, 58, 73, 74, 75):
    o = {}
    for a, nm in (("s", "stock"), ("m", "mixed 0.5"), ("f", "formula")):
        f = f"{D}/{a}{n}/lyric{n}.song.json"
        try:
            j = json.load(open(f)); z = j.get("judge7") or {}; r = json.loads(subprocess.run([sys.executable, os.path.join(HERE, "read_package.py"), f.replace(".song.json", ".json"), f, "none"], capture_output=True, text=True).stdout)
            ns = [x for x in j["melody"]["notes"] if x.get("melisma") != "second"]; by = collections.defaultdict(list)
            for x in ns: by[(x["sec"], x["line"])].append(x)
            bs = 60.0 / j["bpm"] * 3; fast = max(len(v) / (max(1e-9, (max(x["on"] + x["dur"] for x in v) - min(x["on"] for x in v)) / 36.0 * bs)) for v in by.values() if len(v) >= 3)
            dj = z.get("derived_judge") or {}; st = j["melody"].get("stats") or {}
            o[nm] = dict(pool=dj.get("past_the_old_charge_and_the_derived_judge"), living=r["pick"]["living"], living_inside_the_judge_in_100=dj.get("living_passing_in_100"), marks_missed=[m for m in r["missed"] if m not in WATCHED], watched_missed=[m for m in r["missed"] if m in WATCHED], pick=j["melody"]["pick"], notes_a_bar=r["pick"]["notes_a_bar"], onsets_on_the_beat=r["pick"]["onsets_on_the_beat"], onsets_on_the_first_beat=r["pick"]["onsets_on_the_first_beat"], range=r["pick"]["range"], in_the_voice=r["pick"]["inside_the_voice"], leap=r["pick"]["leap_past_an_octave_in_a_line"], title_on_time_least=min(r["title lines"]["on_time_in_100"].values()) if r["title lines"]["on_time_in_100"] else None, deaths_840_in_10=r["pick"]["deaths_840_in_10"], notes_a_second_in_the_busiest_line_watched=round(fast, 2), old_distance_watched=z.get("pick_distance"), formula_share_in_the_record=j["spec"].get("formula_share"), lines_by_formula=st.get("749.278: a line set by the formula"), lines_from_the_stock=st.get("653: a line in a kept window"))
        except Exception as e: o[nm] = dict(error=repr(e))
    out[str(n)] = o
    for nm in ("stock", "mixed 0.5", "formula"):
        v = o[nm]; rows.append(f"| {n} | {nm} | " + ("could not be read: " + v["error"] + " |" if "error" in v else f"{v['pool']} | {v['living']} | {', '.join(v['marks_missed']) or 'none'} | {', '.join(v['watched_missed']) or 'none'} | {v['notes_a_bar']} | {v['onsets_on_the_beat']} | {v['onsets_on_the_first_beat']} | {v['range']} | {v['title_on_time_least']} | {v['notes_a_second_in_the_busiest_line_watched']} | {v['old_distance_watched']} |"))
json.dump(out, open(os.path.join(HERE, "RESULT_278_arms.json"), "w"), indent=1)
print("| Words | Arm | Pool | Living | Marks missed | Watched Essen figures outside | Notes a bar | On the beat | First beat | Range | Title lines on time, least | Notes a second, busiest line (watched) | Old distance (watched) |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|"); print("\n".join(rows))
