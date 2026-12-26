"""Exactness (rule 17a), 24 Dec: kinds as MODES of the heard spread (Maye, Werker and Gerken's bimodal vs unimodal),
not as a split ratio. Each value is heard blurred by the ear's resolution h (in octaves of length); the kinds are the
peaks of the blurred spread. h is TOLD (named, not yet taken from the literature). Made-up songs only."""
import math
from one_page_check import song1, song2
from open_load import lines_of
def modes(v, h):
    x = [math.log2(t) for t in v]; lo, hi = min(x) - 3*h, max(x) + 3*h
    g = [lo + i*(hi-lo)/2000 for i in range(2001)]
    f = [sum(math.exp(-((t-c)/h)**2/2) for c in x) for t in g]
    pk = [g[i] for i in range(1, 2000) if f[i] > f[i-1] and f[i] >= f[i+1]]
    return [round(2**p, 2) for p in pk]
lens = lambda s: [d for ln, r in lines_of(s)[0] for _, d, _ in ln]
sets = {"song 1 lengths": lens(song1), "song 2 lengths": lens(song2),
        "page P lengths": [.5]*6 + [.75, 1.25] + [1.5]*6,
        "page U lengths": [.5,.75,1,1,1,1.25,1.5,.75,1,1,1.25,1,.75,1.25],
        "song 1 spans": [4,4,8,4,4], "song 2 spans": [4.5,8,5.5,4]}
H = [0.1, 0.25, 0.4]
print("kinds (peak centres) at blur h, in octaves:")
for k, v in sets.items():
    print(f"  {k:16s}" + "".join(f" | h={h}: {len(modes(v,h))} {modes(v,h)}" for h in H))
