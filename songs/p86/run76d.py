"""run76d.py: song 76 (the writer's design, 16 Dec) on the design route (lib/luthier/design_spec.py, luthier-v8-stage1). Since 749.307 the route sets the 4/4 rhythm bundle itself.
    DESIGN_PAPER=1 DESIGN_DIRECTED=0 DESIGN_TURNS=0 PYTHONHASHSEED=0 python3 run76d.py <lib/luthier dir> out.song.json [builds]"""
import sys, os, json
sys.path.insert(0, sys.argv[1]); import design_spec as D
HERE = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(HERE, "lyric76.json"))); DS = json.load(open(os.path.join(HERE, "design_writer.json")))
N = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
rec = D.run(L, DS, N, judge=os.environ.get("DESIGN_JUDGE", "1") != "0", keep=False); rec.pop("pool", None)
json.dump(rec, open(sys.argv[2], "w"), indent=1, default=float)
print("survivors", rec.get("melody", rec).get("survivors"), "deaths", rec.get("melody", rec).get("deaths"))
