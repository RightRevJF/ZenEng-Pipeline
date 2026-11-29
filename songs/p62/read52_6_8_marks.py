"""Song 52's engine record (songs/p62/lyric52.song.json, the unset engine) read against the 6/8 pick marks used for songs 69 to 79.
Reads the record only: nothing is built, nothing unseen is run. The marks that need a fresh population of builds
(title lines on time, silence before a title line, again drawn fresh, living) cannot be read from a record and are listed as such.
python3 songs/p62/read52_6_8_marks.py <worktree of luthier-v8-stage1>"""
import os, sys, json
WT = sys.argv[1]; sys.path[:0] = [os.path.join(WT, p) for p in ("studies/other_metres", "lib/luthier", "lib/carol", "tables/metre_atlas")]
import numpy as np, atlas_build as AB, chord_writer as C
HERE = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(HERE, "lyric52.json"))); R = json.load(open(os.path.join(HERE, "lyric52.song.json"))); sp = R["spec"]
rest = sp.get("title_entry_rest") or {}
phr = sum(sum(v) for v in sp["slots"].values()) - (sum(b - a for a, b in rest.values()) if rest else 0)
m = R["melody"]; j = R["judge7"]; nn = sorted(m["notes"], key=lambda n: n["on"]); ns = [[n["on"], n["dur"], n["midi"]] for n in nn]
r = AB.readings(ns, 36, [0, 18], 18); st = [n for n in nn if n["stress"] and n.get("melisma") != "second"]
d = m["deaths"]; d780 = sum(v for k, v in d.items() if "780" in k); d840 = sum(v for k, v in d.items() if k.startswith("840"))
V = C.VOICES[L.get("voice", "tenor")]
pick = dict(made=m["made"], living=m["survivors"], pool=j.get("pass_the_gate"), deaths_780_in_10=round(10 * d780 / m["made"], 2),
            deaths_840_in_10=round(10 * d840 / max(1, m["made"] - d780), 2), bars_of_sung_phrases=phr, notes_a_bar=round(len(ns) / phr, 3),
            onsets_on_the_beat=round(r["onsets on the beat"], 3), onsets_on_the_first_beat=round(r["onsets on the bar's first beat"], 3),
            stressed_on_the_first_beat=round(float(np.mean([n["on"] % 36 == 0 for n in st])), 3), range=r["range"],
            inside_the_voice=bool(V[0] <= min(x[2] for x in ns) and max(x[2] for x in ns) <= V[1]),
            leap_past_an_octave_in_a_line=bool(any(a["sec"] == b["sec"] and a["line"] == b["line"] and abs(b["midi"] - a["midi"]) > 12 for a, b in zip(nn, nn[1:]))))
# derived judge (749.271), on the pick's sung notes
mid = [x[2] for x in ns]; pcs = len(set(p % 12 for p in mid)); rng = max(mid) - min(mid)
from collections import Counter
top = Counter(mid).most_common(1)[0][1] / len(mid); moves = [abs(b - a) for a, b in zip(mid, mid[1:]) if b != a]
step = sum(1 for x in moves if x <= 2) / max(1, len(moves))
derived = dict(J2_range=rng, J2_needs=9 if pcs >= 5 else 10, J2_met=rng >= (9 if pcs >= 5 else 10), pitch_classes=pcs,
               J4_commonest_pitch_share=round(top, 3), J4_met=top <= 0.43, J5_steps_share_of_moves=round(step, 3), J5_met=step > 0.5,
               J3_beat_order="not read here (needs the judge's own reader)")
marks = {"pool 10 or more": pick["pool"] is not None and pick["pool"] >= 10, "living 30 or more": pick["living"] >= 30,
         "deaths on 780 and 840 under one in ten": pick["deaths_780_in_10"] < 1 and pick["deaths_840_in_10"] < 1,
         "in the voice": pick["inside_the_voice"], "no leap past an octave in a line": not pick["leap_past_an_octave_in_a_line"]}
watched = {"notes a bar 3.60 to 4.33": 3.60 <= pick["notes_a_bar"] <= 4.33, "onsets on the beat 0.389 or more": pick["onsets_on_the_beat"] >= 0.389,
           "on the first beat 0.211 or more": pick["onsets_on_the_first_beat"] >= 0.211}
out = dict(record="songs/p62/lyric52.song.json", pick=pick, derived_judge=derived, marks_met=marks, essen_watched=watched,
           not_readable_from_a_record=["title lines on time", "silence before a title line", "again drawn fresh (712)", "731"],
           missed=[k for k, v in {**marks, **watched}.items() if not v] + [k for k in ("J2_met", "J4_met", "J5_met") if not derived[k]])
print(json.dumps(out, indent=1))
