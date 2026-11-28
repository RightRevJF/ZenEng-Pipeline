import sys, os, json, random
ROOT = "/home/claude/lutro"; os.chdir(os.path.join(ROOT, "studies/other_metres"))
sys.path[:0] = [os.path.join(ROOT, "studies/other_metres"), os.path.join(ROOT, "lib/luthier"), os.path.join(ROOT, "lib/carol"), os.path.join(ROOT, "tables/metre_atlas")]
import song_from_lyric as SL, metre_engine as M
rec_p, lyr_p, N, seed, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
R = json.load(open(os.path.join(ROOT, rec_p))); L = json.load(open(os.path.join(ROOT, lyr_p))); sp = json.loads(json.dumps(R["spec"]))
E = M.Engine(sp); E.as_sung = lambda ns_: SL.melisma_notes(ns_, L, set(sp["scale"]), key="p", how=sp.get("how"), cap=None, share=None, clash=None, relocate=False)[0]
rng = random.Random(seed); keep = []; dead = 0
for _ in range(N):
    c, err = E.build(rng)
    if err or E.gates(c): dead += 1; continue
    keep.append([[n["on"], n["p"], n.get("dur"), n["sec"], n["line"], int(bool(n.get("stress")))] for n in E.as_sung(c["notes"])])
json.dump(dict(record=rec_p, metre=R["metre"], scale=sp["scale"], BAR=E.BAR, BEAT=E.BEAT, made=N, dead=dead, builds=keep,
               pick=[[n["on"], n["midi"], n["dur"], n["sec"], n["line"]] for n in R["melody"]["notes"]], tonic_midi=R["key"]["tonic_midi"]), open(out, "w"))
print(rec_p, "survivors", len(keep), "dead", dead, "BAR", E.BAR, "BEAT", E.BEAT, "scale", sp["scale"])
