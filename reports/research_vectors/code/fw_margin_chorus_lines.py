import importlib.util
s = importlib.util.spec_from_file_location("m2", __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "m2_carried_share.py")); m2 = importlib.util.module_from_spec(s); s.loader.exec_module(m2)
BAR = 2.0
def song(form, chorus_pat, verse_pat=(0, 1, 2, 3), bridge_pat=(0, 1, 2, 3)):
    lines = []; secs = []
    for sec in form:
        pat = {"C": chorus_pat, "V": verse_pat, "B": bridge_pat}[sec]
        for j in pat: lines.append((sec, j))
        secs.append(sec)
    return lines, secs
for form in ("VCVCBCC", "VCVCVCBCC", "CVCVCBCC"):
    for name, P in m2.m1.SETS.items():
        out = []
        for pat in ((0, 1, 2, 3), (0, 0, 1, 0), (0, 1, 0, 1), (0, 1, 0, 2)):
            lines, secs = song(form, pat)
            cl = m2.carry(lines, 2 * BAR, 7, P)[0]          # line scale (2-bar lines)
            cs = m2.carry(secs, 8 * BAR, 7, P)[0]           # section scale
            out.append((pat, cl, cs))
        base = out[0][1]
        print(form, name, "  ".join(f"{''.join('ABCD'[i] for i in p)}: line {cl:.3f} ({(cl/base-1)*100:+.0f}%)" for p, cl, cs in out))
