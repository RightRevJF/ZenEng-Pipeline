"""749.291's test: parts_mode 'song' on lyric 76's and lyric 70's draft designs and again_own records; marks of PREDICTION_291_parts_voice.md."""
import json, sys, os, copy
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path[:0] = [os.path.join(ROOT, "lib", "luthier")]
import parts as PW
def viol(rec, parts):
    mel = sorted(rec["melody"]["notes"], key=lambda n: n["on"]); v1 = v2 = 0
    def sounding(t): return next((n for n in mel if n["on"] <= t < n["on"] + n["dur"]), None)
    ons = {}
    for n in mel: ons.setdefault(n["on"], set()).add(n["midi"] % 12)
    for name, P in parts.items():
        for e in P:
            v = sounding(e["on"])
            if v is None: continue
            v1 += sum(1 for q in e["p"] if q >= v["midi"] - 2)
            v2 += sum(1 for q in e["p"] if e["on"] == v["on"] and q % 12 in ons.get(e["on"], ()))
    return v1, v2
out = {}; m2 = m3 = True
for name, d, r in (("76", "songs/p86/design.json", "songs/p86/again_own/lyric76.again_own.song.json"), ("70", "songs/p80/design.json", "songs/p80/again_own/lyric70.again_own.song.json")):
    D = json.load(open(os.path.join(ROOT, d))); R = json.load(open(os.path.join(ROOT, r)))
    base, _ = PW.write(R, copy.deepcopy(D)); hl, _ = PW.write(R, dict(copy.deepcopy(D), parts_mode="hymn_lead"))
    song, hon = PW.write(R, dict(copy.deepcopy(D), parts_mode="song"))
    same_hl = json.dumps(base, sort_keys=True) == json.dumps(hl, sort_keys=True)
    b1, b2 = viol(R, base); a1, a2 = viol(R, song)
    bars_b = {k: {e["on"] // R["bar"] for e in v} for k, v in base.items()}; bars_a = {k: {e["on"] // R["bar"] for e in v} for k, v in song.items()}
    m2 &= a1 == 0 and a2 == 0; m3 &= bars_b == bars_a
    out[name] = dict(hymn_lead_same_as_none=same_hl, before=dict(V1=b1, V2=b2), after=dict(V1=a1, V2=a2), step=[h for h in hon if h[0] == "voice"][0][2], bars_kept=bars_b == bars_a)
json.dump(out, open(os.path.join(ROOT, "studies/production/test_291_parts_voice.json"), "w"), indent=1)
for k, v in out.items(): print(k, v)
print(("MET   " if all(v["hymn_lead_same_as_none"] for v in out.values()) else "MISSED") + " 1 (hymn_lead) unchanged; song 32 by its own test")
print(("MET   " if m2 else "MISSED") + " 2 song mode: no V1 or V2 left"); print(("MET   " if m3 else "MISSED") + " 3 every bar keeps a note")
