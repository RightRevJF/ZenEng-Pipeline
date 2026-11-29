"""749.290's test, marks 2 and 3: lib/luthier/harmony.py on lyric 70's again_own record (3/4, B-flat major) and lyric 76's (6/8, C major),
with test designs (not proposed for the songs): high on the last sung section, low on its last four lines; and a key turn mid-span."""
import json, sys, os, collections
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path[:0] = [os.path.join(ROOT, "lib", "luthier"), os.path.join(ROOT, "songs", "p62")]
import harmony as HM, harm68
def notes_of(rec): return sorted((n for n in rec["melody"]["notes"] if n.get("melisma") != "second"), key=lambda n: n["on"])
def readings(span, part):
    harm68.BAR, harm68.BEAT = 36, 18
    return harm68.readings(span, [dict(on=e["on"], dur=e["dur"], midi=e["midi"]) for e in part])
out = {}; ok_all = True
for name, path, key in (("70 (3/4, B-flat)", "songs/p80/again_own/lyric70.again_own.song.json", "Bb major"), ("76 (6/8, C)", "songs/p86/again_own/lyric76.again_own.song.json", "C major")):
    rec = json.load(open(os.path.join(ROOT, path)))
    last = [s for s, k, _ in rec["form"] if k not in ("intro", "outro", "instrumental", "turn")][-1]
    nl = len(rec["spec"]["slots"][last])
    design = {"key": {"start": key}, "harmony": [{"voice": "high", "job": "line", "sections": [last]}, {"voice": "low", "job": "ooh", "sections": [last], "lines": list(range(nl - 3, nl + 1))}]}
    harm, hon = HM.write(rec, design); ctx = HM._Ctx(rec, design)
    span_hi = [n for n in notes_of(rec) if n["sec"] == last]; span_lo = [n for n in span_hi if n["line"] >= nl - 4]
    rh, rl = readings(span_hi, harm["harmony high"]), readings(span_lo, harm["harmony low"])
    sc = HM.scale_of(key)
    in_key = all(e["midi"] % 12 in sc or e["midi"] % 12 in ctx.tones_at(e["on"]) for p in harm.values() for e in p)
    above = all(3 <= h["midi"] - n["midi"] <= 9 for h, n in zip(harm["harmony high"], span_hi))
    below = all(e["midi"] < min(n["midi"] for n in span_lo if n["on"] < e["on"] + e["dur"] and n["on"] + n["dur"] > e["on"]) for e in harm["harmony low"])
    m2 = rh["parallel fifths or octaves"] == 0 and rl["parallel fifths or octaves"] == 0 and rh["moves with the lead (similar)"] <= 0.5 and rl["moves with the lead (similar)"] <= 0.5 and above and below and in_key
    ok_all &= m2
    out[name] = dict(section=last, high=len(harm["harmony high"]), low=len(harm["harmony low"]), parallels=[rh["parallel fifths or octaves"], rl["parallel fifths or octaves"]],
                     similar=[round(rh["moves with the lead (similar)"], 3), round(rl["moves with the lead (similar)"], 3)], high_3rd_to_6th_above=above, low_under=below, in_key_or_chord=in_key, mark2=m2)
# mark 3: a key turn mid-span (76's last section; C major to A minor's relative... a real change: C major to D major at its line 5)
rec = json.load(open(os.path.join(ROOT, "songs/p86/again_own/lyric76.again_own.song.json"))); last = "Verse 6"
design = {"key": {"start": "C major", "turns": [{"at": {"section": last, "line": 5}, "to": "F major"}]}, "harmony": [{"voice": "high", "job": "line", "sections": [last]}]}
harm, _ = HM.write(rec, design); ctx = HM._Ctx(rec, design); t5 = HM.where({"section": last, "line": 5}, rec)["tick"]
strong = lambda e: True
before = [e for e in harm["harmony high"] if e["on"] < t5]; after = [e for e in harm["harmony high"] if e["on"] >= t5]
m3 = all(e["midi"] % 12 in HM.scale_of("C major") or e["midi"] % 12 in ctx.tones_at(e["on"]) for e in before) and all(e["midi"] % 12 in HM.scale_of("F major") or e["midi"] % 12 in ctx.tones_at(e["on"]) for e in after)
out["key turn (76 verse 6, C to F at line 5)"] = dict(before=len(before), after=len(after), mark3=m3,
    weak_scale_notes_after_in_F=sum(1 for e in after if e["midi"] % 12 not in ctx.tones_at(e["on"]) and e["midi"] % 12 in HM.scale_of("F major")))
json.dump(out, open(os.path.join(ROOT, "studies/production/test_290_metres.json"), "w"), indent=1)
for k, v in out.items(): print(k, v)
print(("MET   " if ok_all else "MISSED") + " 2 other metres and keys"); print(("MET   " if m3 else "MISSED") + " 3 a key turn")
