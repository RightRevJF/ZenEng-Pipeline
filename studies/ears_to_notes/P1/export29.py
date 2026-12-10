"""export29.py: P1 pairs from song 29 (PLAN_ears_to_notes.md). Replays songs/p29/melody_p29.py as Window 91 did (500 builds at the run's seed,
every survivor kept, the after-the-run verse-4 floor switched off so the two rejected picks survive), reproduces the report to the fingerprint,
and writes the kept pick and the two picks the writer set aside as print-chain records (12 ticks to a quarter) with the run's chords.
    cd /home/claude/p29 && python3 export29.py   (needs /tmp/p1/p29/replay_result.pkl from replay29.py)"""
import sys, os, pickle, json, importlib.util, collections
sys.path[:0] = ["/home/claude/p29", "/home/claude/carol", "/home/claude/pop"]
spec = importlib.util.spec_from_file_location("replay29", "/tmp/p1/p29/replay29.py"); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
R = pickle.load(open("/tmp/p1/p29/replay_result.pkl", "rb"))
by = {c["fp"]: c for c in R["alive"]}
OUT = os.path.dirname(os.path.abspath(__file__))
T = 6                                    # an eighth slot = 6 ticks
form, chords = [], collections.OrderedDict()
for b in M.BARS:
    if not form or form[-1][0] != b["sec"]: form.append([b["sec"], "chorus" if "Refrain" in b["sec"] else ("verse" if "Verse" in b["sec"] else ("bridge" if "Bridge" in b["sec"] else "instrumental")), 0])
    form[-1][2] += 1; chords.setdefault(b["sec"], []).append(b["chord"])
def record(c, side, why):
    notes = []
    for s in M.SINGS:
        for n in c[s]:
            on, d, p, syl, li = n
            notes.append(dict(on=on * T, dur=d * T, midi=p, sec=s, line=li, text=syl[0], stress=bool(syl[2])))
    return dict(title="The Breath That Made the World (song 29)", side=side, why=why, fp=c["fp"], composite=c["meas"]["composite"], metre="3/4", bar=36,
                key={"tonic_midi": 61, "mode": "major", "turns": {"Verse 4": "Eb"}}, form=form, chords=dict(chords), melody=dict(notes=sorted(notes, key=lambda n: n["on"])),
                source=dict(script="songs/p29/melody_p29.py", replay="Window 91's: 500 built, 755 attempts, 406 survivors, order " + R["order_fp"], seed=20261107 + 29))
pairs = [("f10477ea1784", "kept", "the writer's pick: the third by the composite, taken because verse 4 must climb to the refrains' Eb5 (test report: 'the first two picks kept the lifted verse below the refrains and the third was taken')"),
         ("d0468c4ead05", "rejected", "set aside by the writer: verse 4 tops at C5 or D5, under the refrains' Eb5 (Window 91; the hand floor 'verse 4 reaches Eb5')"),
         ("f9f381fbf3e0", "rejected", "set aside by the writer: as above")]
for fp, side, why in pairs:
    json.dump(record(by[fp], side, why), open(os.path.join(OUT, f"song29_{side}_{fp}.song.json"), "w"), indent=0)
    print("wrote", side, fp, "verse 4 top", max(n[2] for n in by[fp]["Verse 4"]))
