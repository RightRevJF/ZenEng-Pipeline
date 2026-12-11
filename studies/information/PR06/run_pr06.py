import sys, os, json, statistics
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import fl as F
ROOT = os.path.join(HERE, "..", "..", ".."); P1 = os.path.join(ROOT, "studies", "ears_to_notes", "P1")
S = [("song52", "studies/production/rated_records/song52_the_room_next_door.record.json"), ("song54", "studies/production/rated_records/song54_the_man_mama_prayed_id_be.record.json"), ("song55", "studies/production/rated_records/song55_your_yard_man.record.json"),
     ("song70", "songs/p80/lyric70.run.song.json"), ("song76", "songs/p86/lyric76.run.song.json"), ("gardener_V3", "studies/production/song32/fourteenth_reading.song.json"), ("gardener_original", "studies/framework/gardener_original.song.json")]
kt = lambda f: ("Dm", {55: "D"}) if ("gardener" in f or "fourteenth" in f) else (None, None)
for tau in (20.0, 60.0):
    for delta in (1.0, 2.0):
        tag = " (OF RECORD)" if (tau, delta) == (20.0, 1.0) else ""; pr = pc = 0; np_ = 0; print(f"\n== tau {tau:.0f} s, delta {delta:.0f}{tag}")
        for name, f in S:
            k, t = kt(f); o = F.felt(F.load(os.path.join(ROOT, f)), k, t, tau); co = F.cost(o, delta); line = f"  {name:18s} cost {co:5.2f}  refrains FL " + " ".join(f"{x[4]:+.1f}" for x in o if x[1] and x[4] is not None)
            pp = os.path.join(ROOT, "studies", "framework", "probes", name, f"{name}__P06_refrain_low_s1.json.gz")
            if os.path.exists(pp): c2 = F.cost(F.felt(F.load(pp), k, t, tau), delta); np_ += 1; pr += c2 > co; line += f" | probe cost {c2:5.2f} {'marks' if c2 > co else 'NO'}"
            cp = os.path.join(ROOT, "studies", "framework", "probes", name, f"{name}__P02_ctrl_transpose_s1.json.gz")
            k2 = ("Em", {55: "E"}) if k else (None, None); c = F.felt(F.load(cp), k2[0], k2[1], tau); d = max(abs(a[4] - b[4]) for a, b in zip(o, c) if a[4] is not None and b[4] is not None); pc += d < 0.01; line += f" | control max dFL {d:.3f}"
            print(line)
        print(f"  probe marks {pr} of {np_}; control unmoved {pc} of 7")
        if tag:
            PL = json.load(open(os.path.join(P1, "PLACES.json")))
            def find(n):
                for dd in (P1, ROOT, os.path.join(ROOT, "songs", "p70")):
                    if os.path.exists(os.path.join(dd, n)): return os.path.join(dd, n)
            for pid in ("17", "20", "21", "1", "2"):
                p = PL[pid]; m = {}
                for s in ("set_aside", "kept"):
                    o = F.felt(F.load(find(p[s])), None, None, tau); r = [x[4] for x in o if x[1] and x[4] is not None]; m[s] = (statistics.mean(r) if r else None, F.cost(o, delta))
                print(f"  pair {pid:3s} mean refrain FL set aside {m['set_aside'][0]:+.2f} kept {m['kept'][0]:+.2f} | cost {m['set_aside'][1]:.2f} / {m['kept'][1]:.2f}" + ("   (song 29: printed, not credited)" if pid in ("1", "2") else ""))
