import os, sys, time, importlib.util, numpy as np
sp = importlib.util.spec_from_file_location("v", "v_listeners_module.py"); v = importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
print("mode", v.MODE)
for f, W in v.FAMS.items():
    P = np.array([v.ct.PART_VALUES(v.ct.SHAPE(s)) for s in W[:200]]).mean(0)
    print("family", f, "mean parts", dict(zip(v.ct.PART_NAMES, np.round(P, 2))))
x = v.ct.GEN(v.ct.GEN_SEED); t = time.time(); print("V on the first generator song", v.I(x), "s", round(time.time() - t, 2))
t = time.time(); v.ct.run(v.I, v.G, v.MOVES, steps=int(sys.argv[1]), cands=int(sys.argv[2]), n_seeds=int(sys.argv[3]))
print("seconds", round(time.time() - t))
