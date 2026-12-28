"""Test songs, 28 Dec: does A18's theorem 1 need the clock? Brute force on clockless listeners.
A clockless listener: S states (C = log2 S bits), start state 0, next state f(s, note), response g(s, note).
Claim checked: on x = A^n, every clockless listener with S states has r_n equal to some r_k with n - k <= S
(eventual periodicity), while the 0-bit echo listener on y = A^(n-1) B breaks that. So with the clock
not free, something IS true of x for every listener of that room and false of y."""
import itertools
notes = (0, 1)              # A = 0, B = 1
outs = (0, 1, 2)
for S, n in [(1, 3), (2, 4), (2, 5), (3, 5)]:
    states = range(S)
    keys = [(s, a) for s in states for a in notes]
    bad = 0; total = 0
    for fv in itertools.product(states, repeat=len(keys)):
        f = dict(zip(keys, fv))
        for gv in itertools.product(outs, repeat=len(keys)):
            g = dict(zip(keys, gv)); total += 1
            s, r = 0, []
            for _ in range(n):
                r.append(g[(s, 0)]); s = f[(s, 0)]
            if not any(r[n-1] == r[n-1-p] for p in range(1, S+1) if n-1-p >= 0):
                bad += 1
    echo_y = [0]*(n-1) + [1]
    echo_breaks = not any(echo_y[n-1] == echo_y[n-1-p] for p in range(1, S+1) if n-1-p >= 0)
    print(f"S={S} states, n={n}: listeners {total}, on A^n none breaking the property: {bad == 0}; echo on A^(n-1)B breaks it: {echo_breaks}")
