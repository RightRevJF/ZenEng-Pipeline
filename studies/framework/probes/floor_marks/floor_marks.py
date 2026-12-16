"""The floors' pass marks (PREDICTION_P12b.md, section 3, committed first): each B2-passed floor's lowest value among the three
nines (songs 52, 54, 55), read with build_checks.read from the worktree of luthier-v8-stage1. No copy is read here.
    python3 floor_marks.py <worktree of luthier-v8-stage1>     writes FLOOR_MARKS.json"""
import sys, os, json, importlib.util
lv8 = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
s = importlib.util.spec_from_file_location("bc", os.path.join(lv8, "lib", "luthier", "build_checks.py")); bc = importlib.util.module_from_spec(s); s.loader.exec_module(bc)
NINES = {"song52": "studies/production/rated_records/song52_the_room_next_door.record.json",
         "song54": "studies/production/rated_records/song54_the_man_mama_prayed_id_be.record.json",
         "song55": "studies/production/rated_records/song55_your_yard_man.record.json"}
FLOORS = ["LINE_END_HOLD", "STRESS_BEAT", "RETURN_KEPT", "PART_MOTION", "SUPPORT", "FIT_NO_PITCH", "FIT_ACCENT"]
vals = {}
for song, p in NINES.items():
    r = bc.read(json.load(open(os.path.join(REPO, p))))
    vals[song] = {k: r.get(k) for k in FLOORS}
marks = {k: min(v[k] for v in vals.values() if v[k] is not None) if any(v[k] is not None for v in vals.values()) else None for k in FLOORS}
json.dump({"marks": marks, "nines": vals, "source": "build_checks.read at the worktree given; the lowest of the three nines"}, open(os.path.join(HERE, "FLOOR_MARKS.json"), "w"), indent=1)
print(json.dumps(marks, indent=1)); print(json.dumps(vals, indent=1))
