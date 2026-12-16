import sys, time, importlib.util
sp = importlib.util.spec_from_file_location("d1", "d1_module.py"); d1 = importlib.util.module_from_spec(sp); sp.loader.exec_module(d1)
t = time.time()
out = d1.ct.run(d1.I, d1.G, d1.MOVES, steps=int(sys.argv[1]), cands=int(sys.argv[2]), n_seeds=int(sys.argv[3]), verbose=True)
print("seconds", round(time.time() - t))
