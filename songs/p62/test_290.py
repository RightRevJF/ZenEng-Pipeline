"""749.290's test, mark 1: song 52's harmony (songs/p62/build_p62.py, harm68) reproduced by lib/luthier/harmony.py on the same record.
The adapter (song 52's record into the engine's shape, its chord tones per bar from build_p62.TONES) is the test's, not the engine's."""
import pickle, json, sys, os
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(H, "..", ".."))
sys.path[:0] = [os.path.join(ROOT, "lib", "luthier"), H]
import harmony as HM
R = pickle.load(open(f"{H}/song_record.pkl", "rb"))
import importlib.util as u
TONES = {"Dadd9": {2, 6, 9, 4}, "Gmaj7": {7, 11, 2, 6}, "Dadd9/F#": {2, 6, 9, 4}, "Asus4": {9, 2, 4}, "D/F#": {2, 6, 9}, "Em9": {4, 7, 11, 2, 6}, "Bm7": {11, 2, 6, 9},
         "A": {9, 1, 4}, "Gadd9": {7, 11, 2, 9}, "F#m7": {6, 9, 1, 4}, "Cadd9": {0, 4, 7, 2}, "G/B": {7, 11, 2}, "A7sus4": {9, 2, 4, 7}, "Bbmaj7": {10, 2, 5, 9}}   # build_p62.py's table, verbatim
rec = dict(form=[[s, "x", nb] for s, nb, *_ in R["plan"]], bar=36, beats=[0, 18], bar_tones=[TONES[b["chord"]] for b in R["bars"]],
           melody=dict(notes=[dict(n) for n in R["lead"]]))
design = {"key": {"start": "D major"}, "harmony": [
    {"voice": "high", "job": "line", "places": [{"sections": ["Chorus 1", "Chorus 2", "Last Chorus"], "lines": [5]}, {"sections": ["Last Chorus"]}]},
    {"voice": "low", "job": "ooh", "places": [{"sections": ["Chorus 1", "Chorus 2", "Last Chorus"], "lines": [5]}, {"sections": ["Last Chorus"]}]}]}
harm, hon = HM.write(rec, design)
k = lambda e: (e["on"], e["dur"], e["midi"])
hi_eq = sorted(map(k, harm["harmony high"])) == sorted(map(k, R["harm_hi"])); lo_eq = sorted(map(k, harm["harmony low"])) == sorted(map(k, R["harm_lo"]))
out = dict(high=dict(mine=len(harm["harmony high"]), ref=len(R["harm_hi"]), equal=hi_eq), low=dict(mine=len(harm["harmony low"]), ref=len(R["harm_lo"]), equal=lo_eq), honoured=hon)
json.dump(out, open(f"{H}/test_290.json", "w"), indent=1)
print(("MET   " if hi_eq and lo_eq else "MISSED") + f" 1 song 52 reproduced: high {len(harm['harmony high'])}/{len(R['harm_hi'])} equal {hi_eq}; low {len(harm['harmony low'])}/{len(R['harm_lo'])} equal {lo_eq}")
