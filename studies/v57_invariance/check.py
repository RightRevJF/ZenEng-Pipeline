"""v57 invariance test (asked by the outside audit, 1 Jan; adopted 17:25). For each lyric, three builds:
   OLD   the engine as it stood before any v57 change (a worktree at the commit given), the lyric as it is;
   BLANK the engine now, the lyric as it is;
   FULL  the engine now, the lyric with every new field filled in (sung_by, room_range, says, turns_at).
Compared: the whole song record (every note, the made / survivors / deaths counts, the pick's fingerprint and charge, every
stat of every rule, the chords, the bass, the band), the MIDI file byte for byte, and what the run prints. The record holds
the count of builds made and killed by each gate and the pick's fingerprint, so a changed candidate order, a changed random
draw or a changed gate shows as a changed record. Allowed to differ: the three new fields themselves (intake,
melody.lines_made, melody.lines_of) against OLD; intake alone between BLANK and FULL.
   python3 studies/v57_invariance/check.py <old engine dir> <now engine dir> lyric.json [lyric.json ...]"""
import json, sys, os, subprocess, shutil, tempfile, hashlib

ENV = dict(os.environ)
for kv in filter(None, os.environ.get("V57_SWITCHES", "").split(",")):      # trial switches set for all three builds, as a kept song's record shows them: V57_SWITCHES="LUTHIER_MELISMA_FOLLOW=1,LUTHIER_BAR_MEMORY=1"
    k, v = kv.split("=", 1); ENV[k] = v


def build(engine, lyric, tag, fill):
    d = tempfile.mkdtemp(prefix="v57inv_"); L = json.load(open(lyric))
    if fill:
        names = [n for n, _ in L["sections"]]
        L["sung_by"] = {n: ("all" if ("chorus" in n.lower() or "refrain" in n.lower() or "tag" in n.lower()) else "one") for n in names}; L["sung_by"][names[-1]] = "both"
        L["room_range"] = [57, 72]; L["says"] = "A made-up sentence of what the song says."; L["turns_at"] = [f"{names[len(names) // 2]}:1", f"{names[-1]}:2"]
    p = os.path.join(d, "x.json"); json.dump(L, open(p, "w"))
    r = subprocess.run([sys.executable, os.path.join(engine, "lib", "luthier", "song_from_lyric.py"), p, "200", "4"], capture_output=True, text=True, cwd=engine, env=ENV)
    rec = json.load(open(os.path.join(d, "x.song.json"))); mid = hashlib.sha256(open(os.path.join(d, "x.song.mid"), "rb").read()).hexdigest()
    out = r.stdout.replace(d, "<dir>"); shutil.rmtree(d); return rec, mid, out

def strip(rec, keys):
    rec = json.loads(json.dumps(rec))
    if "intake" in keys: rec.pop("intake", None)
    for k in ("lines_made", "lines_of"):
        if k in keys: rec["melody"].pop(k, None)
    return rec

old, now, lyrics = sys.argv[1], sys.argv[2], sys.argv[3:]; ok = True
for ly in lyrics:
    o = build(old, ly, "old", False); b = build(now, ly, "blank", False); f = build(now, ly, "full", True)
    a1 = strip(o[0], ("intake", "lines_made", "lines_of")) == strip(b[0], ("intake", "lines_made", "lines_of")); a2 = o[1] == b[1]; a3 = o[2] == b[2]
    b1 = strip(b[0], ("intake",)) == strip(f[0], ("intake",)); b2 = b[1] == f[1]; b3 = b[2] == f[2]
    ok &= all((a1, a2, a3, b1, b2, b3))
    print(f"{os.path.basename(ly):22s} notes {len(b[0]['melody']['notes']):4d}  made {b[0]['melody']['made']}  OLD=BLANK: record {a1} midi {a2} printed {a3} | BLANK=FULL: record {b1} midi {b2} printed {b3} | filled sung_by {len(f[0]['intake']['sung_by'])} sections, notes {len(f[0]['intake']['notes'])}")
print("switches:", os.environ.get("V57_SWITCHES") or "none (the defaults)"); print("ALL THE SAME" if ok else "A DIFFERENCE: SEE ABOVE")
