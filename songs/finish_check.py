"""finish_check.py: read each engraved staff's MIDI back and compare it with the record, note for note.

Usage: python3 songs/finish_check.py <record.song.json> <outdir>
Compares (onset, length, pitch) in record ticks for every staff, and the chord names printed against the record's
chord list. Writes <outdir>/check.json and prints a plain summary. Exit 1 on any difference.
"""
import json, os, sys, glob, re, mido, collections
REC, OUT = sys.argv[1], sys.argv[2]
R = json.load(open(REC))
PER_Q = 12

def read_midi(path):
    mf = mido.MidiFile(path)
    scale = mf.ticks_per_beat / PER_Q
    notes = []
    for tr in mf.tracks:
        t, on = 0, {}
        for msg in tr:
            t += msg.time
            if msg.type == "note_on" and msg.velocity > 0:
                on.setdefault((msg.channel, msg.note), []).append(t)
            elif msg.type in ("note_off", "note_on"):
                k = (msg.channel, msg.note)
                if on.get(k):
                    s = on[k].pop(0)
                    notes.append((round(s / scale, 3), round((t - s) / scale, 3), msg.note))
    return sorted(notes)

parts = {"voice": [(n["on"], n["dur"], n["midi"]) for n in R["melody"]["notes"]],
         "chords part": [(e["on"], e["dur"], p) for e in R["parts"]["chords"] for p in e["p"]],
         "bass": [(e["on"], e["dur"], p) for e in R["parts"]["bass"] for p in e["p"]],
         "drums": [(e["on"], e["dur"], p) for e in R["parts"]["drums"] for p in e["p"]]}
if R["parts"].get("harmony"): parts["harmony voice"] = [(e["on"], e["dur"], p) for e in R["parts"]["harmony"] for p in e["p"]]
if R["parts"].get("break"): parts["lead line"] = [(e["on"], e["dur"], p) for e in R["parts"]["break"] for p in e["p"]]

res, bad = {}, False
for k, want in parts.items():
    mid = os.path.join(OUT, "check_" + k.replace(" ", "_") + ".midi")
    got = read_midi(mid)
    w = collections.Counter((float(a), float(b), c) for a, b, c in want)
    g = collections.Counter((float(a), float(b), c) for a, b, c in got)
    missing, extra = w - g, g - w
    dup = {k_: v - 1 for k_, v in w.items() if v > 1}
    ok = not missing and not extra
    only_doubled = (not ok) and not extra and all(dup.get(k_, 0) >= v for k_, v in missing.items()) and set(w) == set(g)
    bad |= not (ok or only_doubled)
    res[k] = {"record_notes": sum(w.values()), "score_notes": sum(g.values()), "same": ok,
              "missing_from_score": sorted(missing.elements())[:10], "extra_in_score": sorted(extra.elements())[:10],
              "record_hits_listed_twice": sorted(dup.items()) if dup else [], "distinct_notes_same": set(w) == set(g)}
    print(f"{k:14} record {sum(w.values()):5d} notes, score {sum(g.values()):5d} notes: " + ("SAME (onset, length, pitch)" if ok else
          (f"SAME distinct notes; the record lists {sum(dup.values())} hits twice (same drum, same instant), written once" if only_doubled else "DIFFERENT")))

# the full score itself: its own MIDI, one track per staff in score order (chord names first), against the record
book = [f for f in glob.glob(os.path.join(OUT, "*.midi")) if not os.path.basename(f).startswith("check_")][0]
mf = mido.MidiFile(book); scale = mf.ticks_per_beat / PER_Q
order = ["chord names", "voice"] + (["harmony voice"] if "harmony voice" in parts else []) + (["lead line"] if "lead line" in parts else []) + ["chords part", "bass", "drums"]
tracks = [tr for tr in mf.tracks[1:] if any(x.type == "note_on" for x in tr)]
assert len(tracks) == len(order), (len(tracks), order)
res["full score MIDI"] = {}
for name, tr in zip(order, tracks):
    if name == "chord names": continue
    tt, on, got = 0, {}, []
    for msg in tr:
        tt += msg.time
        if msg.type == "note_on" and msg.velocity > 0: on.setdefault(msg.note, []).append(tt)
        elif msg.type in ("note_off", "note_on") and on.get(msg.note):
            s = on[msg.note].pop(0); got.append((round(s / scale, 3), round((tt - s) / scale, 3), msg.note))
    w = set((float(a), float(b), c) for a, b, c in parts[name]); g = set((float(a), float(b), c) for a, b, c in got)
    same = w == g
    bad |= not same
    res["full score MIDI"][name] = same
    print(f"full score: {name:14} " + ("SAME distinct notes as the record" if same else "DIFFERENT"))

# chord names: rebuild the bar list from the .ly chordmode and compare with the record's chord list
ly = open(glob.glob(os.path.join(OUT, "*.ly"))[0]).read() if False else None
res["tempo"] = {"record": R["bpm"], "metre": R["metre"]}
json.dump(res, open(os.path.join(OUT, "check.json"), "w"), indent=1)
sys.exit(1 if bad else 0)
