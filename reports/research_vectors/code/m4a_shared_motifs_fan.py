"""M4 draft: shared material between two section types, transfer (more hearings of a shared motif) against
interference (a shared motif as a cue has two successors: ACT-R's fan). Model only; made-up forms."""
import importlib.util, math, random, sys
s = importlib.util.spec_from_file_location("m1", __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "m1_spacing_optimum.py")); m1 = importlib.util.module_from_spec(s); s.loader.exec_module(m1)

BAR = 2.0; NSEC = 12; M = 16      # 12 sections alternating V, C; 16 one-bar motifs a section; 384 s
def build(shared):
    """shared: set of positions i (0..15) where C uses V's motif i."""
    V = [f"v{i}" for i in range(M)]
    C = [V[i] if i in shared else f"c{i}" for i in range(M)]
    seq, sec = [], []
    for k in range(NSEC):
        t = "V" if k % 2 == 0 else "C"
        for x in (V if t == "V" else C):
            seq.append(x); sec.append(t)
    return seq, sec

def score(shared, P, S=2.0, W=1.0, R=7):
    seq, sec = build(shared)
    D = len(seq) * BAR
    on = {}
    for i, x in enumerate(seq): on.setdefault(x, []).append(i * BAR)
    B = {x: m1.activation_after(t, D, R, P) for x, t in on.items()}
    succ = {}; ctx = {}
    for i, x in enumerate(seq):
        ctx.setdefault(sec[i], set()).add(x)
        if i + 1 < len(seq) and sec[i + 1] == sec[i]:
            succ.setdefault(x, set()).add(seq[i + 1])
    items = list(B)
    tot = n = 0
    for i in range(1, len(seq)):
        if sec[i] != sec[i - 1]: continue          # steps inside a section, cued by the last motif and the section
        cue, here, target = seq[i - 1], sec[i], seq[i]
        def A(k):
            a = B[k]
            if k in succ.get(cue, ()): a += (W / 2) * (S - math.log(len(succ[cue])))
            if k in ctx[here]: a += (W / 2) * (S - math.log(len(ctx[here])))
            return a
        num = math.exp(A(target) / P["s"])
        den = math.exp(P["tau"] / P["s"]) + sum(math.exp(A(k) / P["s"]) for k in items)
        tot += num / den; n += 1
    return tot / n

if __name__ == "__main__":
    rng = random.Random(4)
    for name, P in m1.SETS.items():
        for S in (1.5, 2.0, 3.0):
            runs = [score(set(range(k)), P, S) for k in range(0, M + 1, 2)]
            scat = []
            for k in range(0, M + 1, 2):
                vals = [score(set(rng.sample(range(M), k)), P, S) for _ in range(4)]
                scat.append(sum(vals) / len(vals))
            kr = 2 * max(range(len(runs)), key=lambda j: runs[j]); ks = 2 * max(range(len(scat)), key=lambda j: scat[j])
            print(f"{name:8s} S {S}: shared as one run from the start, k* {kr:2d}  " + " ".join(f"{v:.3f}" for v in runs))
            print(f"{'':8s}        shared scattered,            k* {ks:2d}  " + " ".join(f"{v:.3f}" for v in scat))
