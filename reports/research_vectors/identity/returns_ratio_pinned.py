"""IDENTITY section 11, the step owed: what a line-counted floor pins. Made-up numbers only.
A song of N lines in k line types, type t heard n_t times (sum n_t = N). Line-counted HELD = sum_t (n_t / N) R(n_t),
R from F3 (first fitted set) with the hearings spread evenly through a song of N lines of 7 s.
Any identity that rises with the number of distinct lines takes the largest k whose best pattern still meets HELD >= h0.
Printed: that k*, and the returns ratio N / k* (the clone test's form part), for N = 10 to 25."""
import importlib.util, os, functools
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("m1", os.path.join(here, "..", "code", "m1_spacing_optimum.py"))
m1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(m1)
P = m1.SETS["PA2005"]
for h0 in (0.05, 0.065, 0.08):
    row = []
    for N in range(10, 26, 3):
        D = 7.0 * N
        R = {n: m1.recall(m1.activation_after([i * (D - 7) / max(n - 1, 1) for i in range(n)] if n > 1 else [D / 2], D, 7, P), P) for n in range(1, N + 1)}
        @functools.lru_cache(None)
        def best(n_left, k_left, cap):          # max sum n R(n) over partitions of n_left into k_left parts each <= cap
            if k_left == 0: return 0.0 if n_left == 0 else -1e9
            return max((n * R[n] + best(n_left - n, k_left - 1, n) for n in range(1, min(cap, n_left - k_left + 1) + 1)), default=-1e9)
        ks = [k for k in range(1, N + 1) if best(N, k, N) / N >= h0]
        k = max(ks) if ks else 0
        row.append(f"N {N}: k* {k}, ratio {N / k:.2f}" if k else f"N {N}: none")
    print(f"h0 {h0}: " + "; ".join(row))
