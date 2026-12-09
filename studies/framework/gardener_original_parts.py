"""The original Gardener's parts as notes: songs/p32/build_p32.py (the original's own part-writer) run on the original's voice
(studies/framework/gardener_original.song.json). Adds parts to that record. The pickles it passes through are not committed."""
import json, pickle, sys, subprocess, collections
sys.path[:0] = ["/home/claude/p32"]
import melody_p32 as M
rec = json.load(open("studies/framework/gardener_original.song.json"))
R = pickle.load(open("/home/claude/p32/melody_result.pkl", "rb")); c = dict(R["alive"][0])
by = collections.defaultdict(list)
for n in rec["melody"]["notes"]: by[n["sec"]].append(n)
for s in M.SINGS:
    old = sorted(c[s], key=lambda n: n[0]); new = sorted(by[s], key=lambda n: n["on"]); assert len(old) == len(new), (s, len(old), len(new))
    c[s] = [(n["on"] // 6, n["dur"] // 6, n["midi"], o[3], n["line"]) for n, o in zip(new, old)]
c["hand"] = ["the original's own lines, from the page"]; c["from"] = "the original"; c["fp"] = M.fingerprint(c)
c["by_construction"] = R["by_construction"]; c["search"] = dict(made=R["made"], tries=R["tries"], survivors=R["survivors"], order_fp=R["order_fp"], deaths=dict(R["deaths"]))
c.setdefault("meas", R["alive"][0]["meas"])
pickle.dump(c, open("/home/claude/p32/melody_final.pkl", "wb"))
print(subprocess.run([sys.executable, "/home/claude/p32/build_p32.py"], capture_output=True, text=True).stderr[-600:])
S = pickle.load(open("/home/claude/p32/song_record.pkl", "rb"))
sec_at = lambda on: next(b["sec"] for b in reversed(S["bars"]) if b["start"] <= on)
rec["parts"] = {name: [dict(on=e["on"] * 6, dur=e["dur"] * 6, p=list(e["p"]) if isinstance(e["p"], (list, tuple)) else [e["p"]], sec=sec_at(e["on"])) for e in S[k]] for name, k in (("piano", "pno"), ("cello", "cello"), ("strings", "strings"))}
rec["source"] += "; parts by songs/p32/build_p32.py (the original's part-writer) on this voice"
json.dump(rec, open("studies/framework/gardener_original.song.json", "w"), indent=0)
print({k: len(v) for k, v in rec["parts"].items()})
