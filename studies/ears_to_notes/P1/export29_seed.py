"""export29_seed.py: P1 pair 8, song 29's delivered verses against the revision that planted the refrain's seed (revise_p29.py, 8 Nov,
after a reviewer's notes, the writer's move 1). The delivered side is the kept pick's record (song29_kept_f10477ea1784.song.json, the raw
pick; the delivered record had hand trims that are not replayed). The revised side applies revise_p29.py's seed to line 1 of verses 1 to 3
(its onsets, lengths and pitches), every other note as delivered. The joins revise_p29.py re-trims are not re-trimmed here; said."""
import sys, os, json, copy, importlib.util
sys.path[:0] = ["/home/claude/p29", "/home/claude/carol", "/home/claude/pop"]
spec = importlib.util.spec_from_file_location("replay29", "/tmp/p1/p29/replay29.py"); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "song29_kept_f10477ea1784.song.json")))
SEED_SL = [-3, -2, -1, 0, 3, 4, 5, 6]; SEED_DU = [1, 1, 1, 2, 1, 1, 1, 3]; SEED_P = [65, 65, 65, 65, 65, 63, 65, 70]
new = copy.deepcopy(R); keep = [n for n in new["melody"]["notes"] if not (n["sec"] in ("Verse 1", "Verse 2", "Verse 3") and n["line"] == 0)]
for sec in ("Verse 1", "Verse 2", "Verse 3"):
    ln = M.SECS[sec][0]; assert len(ln["syl"]) == 8
    for s_, d, p, x in zip(SEED_SL, SEED_DU, SEED_P, ln["syl"]):
        keep.append(dict(on=(ln["at"] + s_) * 6, dur=d * 6, midi=p, sec=sec, line=0, text=x[0], stress=bool(x[2])))
new["melody"]["notes"] = sorted(keep, key=lambda n: n["on"])
R["side"] = "rejected"; R["why"] = "the delivered verses (no seed of the refrain): set aside after a reviewer's notes, the writer's move 1 ('the refrain's seed planted in the verses')"
new["side"] = "kept"; new["why"] = "the revision: line 1 of verses 1 to 3 carries the title line's shape a fourth lower (revise_p29.py)"
json.dump(R, open(os.path.join(HERE, "song29seed_rejected_f10477ea1784.song.json"), "w"), indent=0)
json.dump(new, open(os.path.join(HERE, "song29seed_kept_revision1.song.json"), "w"), indent=0); print("wrote the seed pair")
