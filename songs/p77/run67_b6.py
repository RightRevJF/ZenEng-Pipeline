"""run67.py: song 67 on the design route (lib/luthier/design_spec.py, luthier-v8-stage1), with spec line_ends on (899; the maintainer's 11:45).
The route does not set line_ends itself; this runner sets it after design_spec.build and before the engine (said to the maintainer).
    DESIGN_PAPER=1 DESIGN_DIRECTED=0 DESIGN_TURNS=0 python3 run67.py <lib/luthier dir> out.song.json [builds]"""
import sys, os, json
sys.path.insert(0, sys.argv[1]); import design_spec as D
_b = D.build
def build(*a, **k):
    spec, SY = _b(*a, **k); spec["line_ends"] = True; spec["one_bar_share"] = 0.09; spec["kept_rests"] = [[12, 15, 18, 24, 36, 48], [0.2, 0.15, 0.1, 0.25, 0.15, 0.15]]
    import song_from_lyric as SL, word_weight as WW_      # build 6: the rest of the default route's 4/4 rhythm bundle (song_from_lyric.py lines 352-366), which the design route never set
    spec["stressed on the beat, at least"] = json.load(open(os.path.join(sys.argv[1], "..", "..", "tables", "kept_line_ends.json")))["stressed_syllables_on_a_beat_by_song_5_10_25_50_75"][1]      # 911
    spec["all_windows"] = True      # 912
    spec["word_weight"] = dict(place=SL.WORD_PLACE, step=SL.WORD_STEP, again_cost=SL.WORD_AGAIN, length=SL.WORD_LENGTH, last_note=True, short_stress=SL.WORD_SHORT, gate=WW_.table()["fit_percentiles_10_25_50_75_90"][0])      # 879-891, 913
    spec["word_pitch"] = SL.WORD_PITCH      # 847
    return spec, SY      # build 2: 876 at the engine's own ONE_BAR (911); build 5: 870's kept rests, as song_from_lyric.py sets them for every song, so 899 draws the time to the next line from the kept (metre_engine.py line 856)
D.build = build
HERE = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(HERE, "lyric67.json")))
SUNG = {"on I-85 at night": "on I eighty-five at night"}   # the writer's words spelled as sung (the lexicon reads "I-85" as one syllable; build 1)
L["sections"] = [[n, [SUNG.get(x, x) for x in ls]] for n, ls in L["sections"]]; DS = json.load(open(os.path.join(HERE, "design.json")))
N = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
rec = D.run(L, DS, N, judge=os.environ.get("DESIGN_JUDGE", "1") != "0", keep=False); rec.pop("pool", None)
json.dump(rec, open(sys.argv[2], "w"), indent=1, default=float)
print("survivors", rec.get("melody", rec).get("survivors"), "deaths", rec.get("melody", rec).get("deaths"))
