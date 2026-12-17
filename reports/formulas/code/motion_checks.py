"""MOTION.md, the derivations checked on made-up curves (formulas window, 17 Dec 2026). No song, no data.
Each block shows that a derivation does what it says; none is evidence about music.

The model: x(t) >= 0 is distance from home. While away, a store charges and leaks: at a return at time r,
    E = integral of x(t) k(r - t) dt over the journey,   k = how long tension is carried (decreasing).
Being away costs: b = integral of x(t)^2 dt.   A return is worth v(E).
"""
import numpy as np

rng = np.random.default_rng(1217)
N = 400
t = (np.arange(N) + 0.5) / N                      # a journey of length 1, in N steps
dt = 1.0 / N


def k_exp(u, lam=3.0): return np.exp(-lam * u)
def k_pow(u, d=0.5, delta=0.02): return (u + delta) ** (-d)


print("THEOREM 1. For a given cost, the journey that stores most is the mirror of the memory: x*(t) proportional to k(r - t).")
for name, k in (("exponential memory", k_exp), ("power-law memory", k_pow)):
    kern = k(1.0 - t)
    best = kern / np.sqrt((kern ** 2).sum() * dt)                     # cost 1
    E_best = (best * kern).sum() * dt
    E_rev = (best[::-1] * kern).sum() * dt                            # the same journey walked backwards
    flat = np.ones(N); E_flat = (flat * kern).sum() * dt
    arch = np.sin(np.pi * t); arch /= np.sqrt((arch ** 2).sum() * dt); E_arch = (arch * kern).sum() * dt
    tries = []
    for _ in range(2000):
        x = np.abs(np.cumsum(rng.standard_normal(N))); x /= np.sqrt((x ** 2).sum() * dt)
        tries.append((x * kern).sum() * dt)
    print(f"  {name:20s}: mirror {E_best:.3f} = bound {np.sqrt((kern ** 2).sum() * dt):.3f};  backwards {E_rev / E_best:.2f} of it;  flat {E_flat / E_best:.2f};  "
          f"arch {E_arch / E_best:.2f};  best of 2000 random journeys {max(tries) / E_best:.2f}")

print("\nTHEOREM 2. If a return is worth only what was stored (v = E), the best path never leaves for long; if worth grows faster (v = E^p, p > 1), long journeys pay.")
def G(D, lam=3.0): return (1 - np.exp(-2 * lam * D)) / (2 * lam)
for p in (1.0, 1.5, 2.0):
    row = []
    for n in (1, 2, 4, 8, 32, 128):
        row.append(n * (1.0 / n * G(1.0 / n)) ** (p / 2))             # n equal journeys in time 1, total cost 1
    row = np.array(row) / max(row)
    print(f"  p = {p}: total worth with 1, 2, 4, 8, 32, 128 journeys (best = 1): " + "  ".join(f"{v:.2f}" for v in row))

print("\nTHEOREM 3. The best time away D* is where the elasticity of memory, D k(D)^2 / integral_0^D k^2, equals (2 - p) / p.")
lam = 3.0
for p in (1.2, 1.5, 1.8):
    Ds = np.linspace(0.001, 6, 60000)
    rate = (Ds * G(Ds, lam)) ** (p / 2) / Ds                           # worth per unit time at a fixed cost rate
    D_brute = Ds[np.argmax(rate)]
    el = Ds * np.exp(-2 * lam * Ds) / G(Ds, lam)
    D_law = Ds[np.argmin(np.abs(el - (2 - p) / p))]
    print(f"  p = {p}: by search D* = {D_brute:.3f};  by the law D* = {D_law:.3f}   (in units of the memory's span 1/lambda: {D_law * lam:.2f})")

print("\nTHEOREM 4. With several returns ahead, the best tension is a sum of mirrored memories, one aimed at each return;")
print("           for v = E^2 the strengths are the leading eigenvector of the returns' overlap matrix.")
returns = [(0.0, 0.25), (0.25, 0.5), (0.5, 1.0), (0.0, 1.0)]         # (left home, came home): three journeys and the whole
def basis(lam_by_len=True):
    B = []
    for s, r in returns:
        lam_j = 3.0 / (r - s)                                         # the memory a return closes is as long as its journey
        B.append(np.where((t > s) & (t < r), np.exp(-lam_j * (r - t)), 0.0))
    return np.array(B)
B = basis()
M = B @ B.T * dt
w, V = np.linalg.eigh(M)
q = np.abs(V[:, -1])
x_law = q @ B; x_law /= np.sqrt((x_law ** 2).sum() * dt)
def worth(x): return float((((B * x).sum(1) * dt) ** 2).sum())
x = np.abs(rng.standard_normal(N)); x /= np.sqrt((x ** 2).sum() * dt)
for _ in range(4000):                                                 # climb on the worth at fixed cost
    g = 2 * ((B * x).sum(1) * dt) @ B
    x = np.clip(x + 0.05 * g, 0, None); x /= np.sqrt((x ** 2).sum() * dt)
print(f"  worth by the law {worth(x_law):.4f};  by a blind climb from a random start {worth(x):.4f};  the two curves agree to {np.corrcoef(x, x_law)[0, 1]:.3f}")
print(f"  strengths of the four returns (three journeys, then the whole): " + ", ".join(f"{v:.2f}" for v in q / q.max()))
print(f"  the law's tension just before each return, as a share of its top: " + ", ".join(f"{x_law[int(r * N) - 1] / x_law.max():.2f}" for _, r in returns[:3]))

print("\nTHEOREM 5. Two streams with different memories: each is the mirror of its own. The one remembered longer leaves earlier; both come home together.")
for la, lb in ((1.0, 8.0), (2.0, 4.0)):
    ka, kb = np.exp(-la * (1 - t)), np.exp(-lb * (1 - t))
    ca, cb = (t * ka).sum() / ka.sum(), (t * kb).sum() / kb.sum()
    area = 0.5 * (np.sum(ka[:-1] * np.diff(kb)) - np.sum(kb[:-1] * np.diff(ka)))       # signed area between the two streams
    print(f"  memories {la} and {lb}: centre of the slow stream's tension at {ca:.2f} of the journey, of the quick stream's at {cb:.2f};  signed area between them {area:+.3f} (backwards: {-area:+.3f})")
