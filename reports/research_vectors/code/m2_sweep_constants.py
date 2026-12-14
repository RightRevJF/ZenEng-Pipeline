import importlib.util, itertools, numpy as np
s = importlib.util.spec_from_file_location("m2", __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "m2_carried_share.py")); m2 = importlib.util.module_from_spec(s); s.loader.exec_module(m2)
L, S = 8.0, 22
ks = []; gains = []; edge = 0
for a, c, h, sd, tau in itertools.product((0.10, 0.167, 0.25), (0.1, 0.232, 0.374, 0.5), (0.01, 0.031, 0.1), (0.252, 0.4), (-0.669, -0.3, -1.0)):
    P = dict(a=a, c=c, s=sd, tau=tau, h=h)
    rr = [m2.carry(m2.round_robin(S, k), L, 7, P)[0] for k in range(1, S + 1)]
    k = int(np.argmax(rr)) + 1; ks.append(k)
    gains.append((rr[k-1] / rr[0], rr[k-1] / rr[-1]))
    if k in (1, S): edge += 1
ks = np.array(ks); g = np.array(gains)
print("settings", len(ks), "; k* at an edge (1 or all-distinct):", edge)
print("k* distribution:", {int(v): int((ks == v).sum()) for v in np.unique(ks)})
print("CARRY at k* over k=1: median %.2f, range %.2f-%.2f; over k=S: median %.2f, range %.2f-%.2f" % (np.median(g[:,0]), g[:,0].min(), g[:,0].max(), np.median(g[:,1]), g[:,1].min(), g[:,1].max()))
# uneven allocation at k=3 (one type takes most slots)
for name, P in m2.m1.SETS.items():
    even = m2.carry(m2.round_robin(S, 3), L, 7, P)[0]
    pat = []
    for i in range(S):  # type 0 every other slot, types 1,2 alternate the rest: 11,6,5
        pat.append(0 if i % 2 == 0 else (1 if (i // 2) % 2 == 0 else 2))
    uneven = m2.carry(pat, L, 7, P)[0]
    print(name, "k=3 even shares %.3f; one unit holding half the song %.3f" % (even, uneven))
print("--- edge cases")
for a, c, h, sd, tau in itertools.product((0.10, 0.167, 0.25), (0.1, 0.232, 0.374, 0.5), (0.01, 0.031, 0.1), (0.252, 0.4), (-0.669, -0.3, -1.0)):
    P = dict(a=a, c=c, s=sd, tau=tau, h=h)
    rr = [m2.carry(m2.round_robin(S, k), L, 7, P)[0] for k in (1, 2)]
    if rr[0] >= rr[1]: print(a, c, h, sd, tau)
