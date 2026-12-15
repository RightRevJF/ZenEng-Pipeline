# Needs M2 and M1 code from origin/research-vectors reports/research_vectors/code/ beside it (m2_carried_share.py, m1_spacing_optimum.py).
# Test songs' probe of M3 (15 Dec): made-up forms only, M2's own carry().
import importlib.util, os
s = importlib.util.spec_from_file_location("m2", os.path.join(os.path.dirname(os.path.abspath(__file__)), "m2_carried_share.py")); m2 = importlib.util.module_from_spec(s); s.loader.exec_module(m2)
BAR = 2.0
def read(lines_by_section):
    secs = [sec for sec, _ in lines_by_section]
    lines = [(sec, l) for sec, ls in lines_by_section for l in ls]
    out = {}
    for name, P in m2.m1.SETS.items():
        cl = m2.carry(lines, 2 * BAR, 7, P)[0]; cs = m2.carry(secs, 8 * BAR, 7, P)[0]
        out[name] = (round(cl, 4), round(cs, 4), round((cl + cs) / 2, 4))
    return out
# the pop form: verses all different (through-composed words AND tune), one chorus returning; 12 sections
def pop(chorus_lines):
    f = []
    for i in range(12):
        if i % 2 == 0: f.append((f"V{i}", [f"v{i}{j}" for j in range(4)]))
        else: f.append(("C", chorus_lines))
    return f
print("pop form, verses through-composed, chorus distinct lines ABCD:", read(pop(["a", "b", "c", "d"])))
print("pop form, verses through-composed, chorus AABA:              ", read(pop(["a", "a", "b", "a"])))
print("pop form, verses through-composed, chorus AAAA:              ", read(pop(["a", "a", "a", "a"])))
# verses sharing one tune (strophic verses) and a chorus
def vc(chorus_lines):
    return [("V", ["v0", "v1", "v2", "v3"]) if i % 2 == 0 else ("C", chorus_lines) for i in range(12)]
print("verse-chorus, chorus ABCD:", read(vc(["a", "b", "c", "d"])))
print("verse-chorus, chorus AABA:", read(vc(["a", "a", "b", "a"])))
# a chorus that returns only twice (below n*): does inner repetition still cost?
def rare(chorus_lines):
    return [("C", chorus_lines) if i in (5, 11) else (f"V{i}", [f"v{i}{j}" for j in range(4)]) for i in range(12)]
for name, pat in (("ABCD", ["a", "b", "c", "d"]), ("AABA", ["a", "a", "b", "a"]), ("ABAB", ["a", "b", "a", "b"]), ("AAAA", ["a"] * 4)):
    print("chorus twice only, chorus", name, read(rare(pat)))
