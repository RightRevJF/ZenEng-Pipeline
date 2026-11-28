"""PREDICTION_K2_both_ways.md: reads the six pool files and writes RESULT_K2_both_ways.json.  python3 read_K2_both_ways.py DIR"""
import json, sys, os
D = sys.argv[1]; was = {"55": [91.2, 91.2, 96.8], "49": [94.4, 99.6, 94.4]}; out = {}
for ly in ("55", "49"):
    for i, sd in enumerate((13, 14, 15)):
        j = json.load(open(f"{D}/{ly}_s{sd}.json")); p = j["pool"]; t = p["K2_the_tables_way"]; pk = j["pick"]
        out[f"{ly} seed {sd}"] = dict(slot_bars=t["slot_bars"], pool_K2_median_slot=p["median"]["notes_a_bar"], pool_K2_median_table=p["median"]["notes_a_bar_table"], pool_bars_with_a_note_median=p["median"]["bars_with_a_note"], K2_met_slot=p["meeting_in_100"]["notes_a_bar"], K2_met_table=t["met_in_100"], six_slot=p["meeting_all_six_in_100"], six_table=t["six_in_100"], six_in_RESULT_261=was[ly][i], same_run=p["meeting_all_six_in_100"] == was[ly][i],
            side_slot=p["meeting_all_six_in_100"] >= 76.2 and 2.38 <= p["median"]["notes_a_bar"] <= 3.85, side_table=t["six_in_100"] >= 76.2 and 2.38 <= p["median"]["notes_a_bar_table"] <= 3.85, pick={k: pk["figs"][k] for k in ("notes_a_bar", "notes_a_bar_table", "bars_with_a_note")})
out["pools that change side"] = sum(v["side_slot"] != v["side_table"] for v in out.values()); out["all the same run"] = all(v["same_run"] for v in out.values() if isinstance(v, dict))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "RESULT_K2_both_ways.json"), "w"), indent=1); print(json.dumps(out, indent=1))
