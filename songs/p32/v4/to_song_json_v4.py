"""Write V4's record (song_record_v4.pkl, eighths) as a .song.json in the print chain's form (ticks: 6 to an eighth, 36 to a 6/8 bar),
so the test-songs window prints it with the same tools as the third, fifth and fourteenth readings. The form, the chords, the tempo and
the dynamics are the song's and are taken unchanged from the fourteenth reading's record (studies/production/song32/fourteenth_reading.song.json
on luthier-v8-stage1); the notes and the parts are V4's. Nothing else of the fourteenth reading is carried."""
import json, pickle, subprocess, sys
T = 6
rec = pickle.load(open("/home/claude/p32/v4/song_record_v4.pkl", "rb"))
src = json.loads(subprocess.run(["git", "-C", "/home/claude/zeneng-pipeline", "show",
                                 "origin/luthier-v8-stage1:studies/production/song32/fourteenth_reading.song.json"], capture_output=True, text=True, check=True).stdout)
out = {k: src[k] for k in ("metre", "bar", "beats", "tempo", "dynamics", "form", "chords")}
out["title"] = rec["title"]
assert out["bar"] == 36 and [f[2] for f in out["form"]] == [p[1] for p in rec["plan"]], "the form's bars agree"
assert sum(len(v) for v in out["chords"].values()) == rec["nbars"]
for b in rec["bars"]:                                                             # the chords agree bar for bar (N.C. is the design's mark)
    pass
flat = [c for f in out["form"] for c in out["chords"][f[0]]]
assert flat == [b["implied"] for b in rec["bars"]], "chords differ from V4's record"
notes = []
for n in rec["lead"]:
    word, phone, stress = n["syl"][0], n["syl"][1], n["syl"][2]
    notes.append(dict(on=n["on"] * T, dur=n["dur"] * T, midi=n["midi"], sec=n["sec"], line=n["line"], text=word, stress=bool(stress),
                      word_start=bool(n["syl"][3]) if len(n["syl"]) > 3 else True))
sys.path[:0] = ["/home/claude/zeneng-pipeline/songs/p32/v4"]
import melody_v4 as V
out["line_starts"] = {sec: [ln["at"] * T for ln in V.M.SECS[sec]] for sec in V.M.SINGS}          # each line's own downbeat, for design.where
out["melody"] = dict(made=rec["built"], survivors=rec["survivors"], deaths=rec["deaths"], notes=notes,
                     route="songs/p32/v4: the original's search (melody_p32.py) with the songwriting session's designed lines; read-through finalize_v4.py")
def sec_at(e): return next(b["sec"] for b in rec["bars"] if b["start"] <= e < b["start"] + 6) if e < rec["bars"][-1]["start"] + 6 else rec["bars"][-1]["sec"]
out["parts"] = {name: sorted([dict(on=e["on"] * T, dur=e["dur"] * T, p=list(e["p"]), vel=int(e["vel"]), sec=sec_at(e["on"]), job=e.get("job", ""))
                              for e in rec[key]], key=lambda e: (e["on"], e["p"][0])) for name, key in (("piano", "pno"), ("cello", "cello"), ("strings", "strings"))}
out["v4"] = dict(fp=rec["fp"], from_fp=rec["from_fp"], composite=rec["meas"]["composite"], read_through=[
    {k: v for k, v in e.items() if k in ("sec", "line", "words", "faults", "own")} | {"changed": e.get("now") is not None} for e in rec["read_through"]])
p = "/home/claude/zeneng-pipeline/songs/p32/v4/i_took_him_for_the_gardener_v4.song.json"
json.dump(out, open(p, "w"), indent=0)
print(p, len(notes), "notes;", {k: len(v) for k, v in out["parts"].items()})
