"""The tune's counts, from a record: notes a sung bar and a second, range, pitches, sixteenths, onsets off the eighth, each section's mean and span.
Usage: read_tune.py record.song.json [...]"""
import json, sys, statistics as st, collections
for f in sys.argv[1:]:
    try:
        r = json.load(open(f)); ns = r["melody"]["notes"]; bar = r["bar"]; tot = len(ns); p = [x["midi"] for x in ns]
        sb = len(set(x["on"] // bar for x in ns)); secs = collections.OrderedDict(); L = collections.OrderedDict()
        for x in ns: secs.setdefault(x["sec"], []).append(x["midi"]); L.setdefault((x["sec"], x["line"]), []).append(x["midi"])
        bs = bar / 12.0 * 60.0 / r["bpm"] if r["metre"] != "6/8" else 2 * 60.0 / r["bpm"]
        leap = max(max(abs(a - b) for a, b in zip(v, v[1:])) if len(v) > 1 else 0 for v in L.values())
        dj = (r["judge7"].get("derived_judge") or {}).get("past_the_old_charge_and_the_derived_judge")
        print(f.split("/")[-2], json.dumps(dict(metre=r["metre"], notes_a_sung_bar=round(tot / sb, 2), notes_a_second=round(tot / sb / bs, 2), range=max(p) - min(p), pitches=len(set(p)),
              sixteenths=round(sum(1 for x in ns if x["dur"] == 3) / tot, 2), off_the_eighth=round(sum(1 for x in ns if x["on"] % 6) / tot, 2), largest_leap_in_a_line=leap,
              pool=dj if dj is not None else r["melody"]["survivors"], in_voice=r["checks"].get("the melody inside the voice"))))
        print("    " + "  ".join(f"{k}: {st.mean(v):.1f} ({min(v)}-{max(v)})" for k, v in secs.items()))
    except Exception as e: print(f, "FAILED", repr(e))
