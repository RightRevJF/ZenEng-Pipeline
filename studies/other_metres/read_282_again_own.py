"""749.282: V, verse 2's equal bars, and stressed syllables on a beat in verses after the first.
Usage: read_282_again_own.py record.song.json [...]"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from read_281_variety import read
for p in sys.argv[1:]:
    try:
        j = json.load(open(p)); m = j["melody"]; bar = j["bar"]; B = set(j["beats"])
        ns = [x for x in m["notes"] if x.get("stress") and x["sec"].startswith("Verse") and x["sec"] != "Verse 1"]
        seen = set(); st = []
        for x in m["notes"]:
            if not (x["sec"].startswith("Verse") and x["sec"] != "Verse 1"): continue
        on = sum(1 for x in ns if (x["on"] % bar) in B)
        r = read(p); r.update(later_verse_stressed_on_beat=[on, len(ns), round(on / max(1, len(ns)), 3)], pool=m["survivors"], made=m["made"],
                              own=m["stats"].get("749.282: a line sung again, its rhythm placed for its own words"))
        print(p.split("/")[-2], json.dumps(r))
    except Exception as e: print(p, "FAILED", repr(e))
