import importlib.util, itertools
s = importlib.util.spec_from_file_location("m2", __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "m2_carried_share.py")); m2 = importlib.util.module_from_spec(s); s.loader.exec_module(m2)
BAR = 2.0          # seconds a bar (4/4 at 120)
NSEC = 12          # 12 sections of 8 bars = 192 s
LINE_PATTERNS = {"4 distinct lines (ABCD)": [0,1,2,3], "AABA": [0,0,1,0], "ABAB": [0,1,0,1], "AAAA": [0,0,0,0]}
def form(ks, interleave=True):
    return [i % ks for i in range(NSEC)] if interleave else [i * ks // NSEC for i in range(NSEC)]
print("sections 8 bars, lines 2 bars, song 192 s; reading at 7 days")
for name, P in m2.m1.SETS.items():
    rows = []
    for ks in (1, 2, 3, 4, 6, 12):
        for lp, pat in LINE_PATTERNS.items():
            secs = form(ks)
            lines = [(sec, pat[j]) for sec in secs for j in range(4)]
            c_line = m2.carry(lines, 2 * BAR, 7, P)[0]
            c_sec = m2.carry(secs, 8 * BAR, 7, P)[0]
            rows.append((ks, lp, c_line, c_sec, (c_line + c_sec) / 2))
    best = max(rows, key=lambda r: r[4])
    print(f"== {name}: best mean over the two scales: {best[0]} section types, lines {best[1]}: line {best[2]:.3f}, section {best[3]:.3f}, mean {best[4]:.3f}")
    for r in sorted(rows, key=lambda r: -r[4])[:6]:
        print(f"   {r[0]:2d} section types, {r[1]:24s} line-scale {r[2]:.3f}  section-scale {r[3]:.3f}  mean {r[4]:.3f}")
    for r in rows:
        if r[0] in (1, 12) and r[1] in ("AAAA", "4 distinct lines (ABCD)"):
            print(f"   extreme: {r[0]:2d} section types, {r[1]:24s} {r[2]:.3f} {r[3]:.3f} {r[4]:.3f}")
