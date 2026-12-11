"""run_pr05.py: PREDICTION.md's checks. python3 run_pr05.py"""
import sys, os, json, glob, statistics
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import lp as LP
ROOT = os.path.join(HERE, "..", "..", ".."); P1 = os.path.join(ROOT, "studies", "ears_to_notes", "P1")
def find(name):
    if os.path.isabs(name): return name
    for d in (P1, ROOT, os.path.join(ROOT, "songs", "p70"), os.path.join(ROOT, "studies", "framework"), os.path.join(ROOT, "studies", "production", "song32")):
        if os.path.exists(os.path.join(d, name)): return os.path.join(d, name)
def keyof(f): return ("Dm", {55: "D"}) if ("gardener" in f or "fourteenth" in f) else (None, None)
res = {}
for H in (10, 40):
    PL = json.load(open(os.path.join(P1, "PLACES.json"))); tally = [0, 0, 0]; own = [0, 0, 0]; rows = []
    for pid, p in PL.items():
        cost = {}
        for s, bk in (("set_aside", "bars_set_aside"), ("kept", "bars_kept")):
            f = find(p[s]); k, t = keyof(f); d = LP.lp(LP.load(f), k, t, H); bars = set()
            for ln in p["lines"]:
                b = ln.get(bk)
                if b: bars |= set(range(b[0] - 1, b[1]))
            if not p["lines"] or not bars: bars = set(d)
            x = [sum(d[b]) for b in bars if b in d]; cost[s] = -statistics.mean(x) if x else None
        a, k = cost["set_aside"], cost["kept"]
        i = 2 if (a is None or k is None or a == k) else (0 if a > k else 1); tally[i] += 1
        if pid in ("1", "2", "8", "16", "17", "19"): own[i] += 1
        rows.append((pid, a, k, ["yes", "NO", "tie"][i]))
    print(f"\nB1, H = {H} bars: {tally[0]} right, {tally[1]} wrong, {tally[2]} tied; the writer's six: {own[0]} right, {own[1]} wrong, {own[2]} tied")
    for r in rows: print(f"  pair {r[0]:4s} cost set aside {r[1]:+.3f} kept {r[2]:+.3f}  {r[3]}")
    S = [("song52", "studies/production/rated_records/song52_the_room_next_door.record.json"), ("song54", "studies/production/rated_records/song54_the_man_mama_prayed_id_be.record.json"), ("song55", "studies/production/rated_records/song55_your_yard_man.record.json"),
         ("song70", "songs/p80/lyric70.run.song.json"), ("song76", "songs/p86/lyric76.run.song.json"), ("gardener_V3", "studies/production/song32/fourteenth_reading.song.json"), ("gardener_original", "studies/framework/gardener_original.song.json")]
    late = lambda d: (lambda bs: statistics.mean(sum(d[b]) for b in bs[int(0.7 * len(bs)):]))(sorted(d)); whole = lambda d: statistics.mean(sum(x) for x in d.values())
    rep2 = rep_order = shuf2 = ctrl = 0; print(f"probes, H = {H}: song | late LP: song, repeat s1, repeat s2 | whole LP: song, shuffle s1, shuffle s2, tempo ctrl")
    for name, f in S:
        k, t = keyof(f); o = LP.lp(LP.load(os.path.join(ROOT, f)), k, t, H); g = lambda tag: LP.lp(LP.load(os.path.join(ROOT, "studies", "framework", "probes", name, f"{name}__{tag}.json.gz")), k, t, H)
        r1, r2, s1, s2, tc = g("P05_repeat_s1"), g("P05_repeat_s2"), g("P05_shuffle_s1"), g("P05_shuffle_s2"), g("P05_tempo_ctrl_s1")
        rep2 += late(r2) < late(o); rep_order += late(r2) < late(r1); shuf2 += whole(s2) < whole(o); ctrl += abs(whole(tc) - whole(o)) < 0.02
        print(f"  {name:18s} | {late(o):.3f} {late(r1):.3f} {late(r2):.3f} | {whole(o):.3f} {whole(s1):.3f} {whole(s2):.3f} {whole(tc):.3f}")
    print(f"  repeat s2 below the song: {rep2}/7; s2 below s1: {rep_order}/7; shuffle s2 below the song: {shuf2}/7; tempo control unchanged: {ctrl}/7")
    res[H] = dict(B1=tally, own=own, rows=rows, repeat_s2=rep2, repeat_order=rep_order, shuffle_s2=shuf2, tempo_ctrl=ctrl)
json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1)
