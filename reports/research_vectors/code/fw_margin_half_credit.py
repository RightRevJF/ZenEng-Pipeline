"""The margin pair A B C D against A A B A, with the repeated A lines carrying new words: each hearing of tune A after the first
within a chorus counts at weight `credit` (1 = full, 0.5 = half), returns of the whole chorus counted fully. Line scale, 7 days."""
import importlib.util, math, os
here = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("m1", os.path.join(here, "m1_spacing_optimum.py")); m1 = importlib.util.module_from_spec(s); s.loader.exec_module(m1)
LINE = 4.0
def p_weighted(times, w, D, R, P):
    d = []
    for i, t in enumerate(times):
        if i == 0: d.append(P["a"]); continue
        acc = sum(w[j] * (t - times[j]) ** (-d[j]) for j in range(i))
        d.append(P["c"] * acc + P["a"])
    T = D + P["h"] * R * 86400
    return m1.recall(math.log(sum(w[i] * (T - times[i]) ** (-d[i]) for i in range(len(times)))), P)
def carry(form, pat, P, credit):
    slots = []
    for sec in form:
        p = pat if sec == "C" else (0, 1, 2, 3)
        seen = set()
        for j in p:
            w = credit if (sec == "C" and j in seen) else 1.0   # a repeated tune inside one chorus, new words
            seen.add(j); slots.append(((sec, j), w))
    D = len(slots) * LINE
    times, ws = {}, {}
    for i, (u, w) in enumerate(slots):
        times.setdefault(u, []).append(i * LINE); ws.setdefault(u, []).append(w)
    p = {u: p_weighted(times[u], ws[u], D, 7, P) for u in times}
    return sum(p[u] for u, _ in slots) / len(slots)
for form in ("VCVCBCC", "VCVCVCBCC", "CVCVCBCC", "VCVC", "VCVCVC"):
    row = []
    for name, P in m1.SETS.items():
        for cr in (1.0, 0.5):
            a = carry(form, (0, 1, 2, 3), P, cr); b = carry(form, (0, 0, 1, 0), P, cr)
            row.append(f"{name[:3]} {cr}: {(b/a-1)*100:+.1f}%")
    print(f"{form:10s} chorus x{form.count('C')}: AABA against ABCD  " + "  ".join(row))
