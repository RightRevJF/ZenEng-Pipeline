"""Research vectors, 26 Dec (THE_ONE_STATE question 2: the check with teeth). Do the one rule's settled cuts fall where
the listener is least sure of the next note (Hansen et al. 2021)? The entropy is from a separate, one-way next-note
model (an IDyOM-like short-term model): after note i, the chance of note i+1 as (class, kind) from the notes 1..i
only, by orders 2, 1 and 0 blended Witten-Bell fashion, with an escape to all symbols heard plus one new. It does not
see any cut, so the check is not read off what it checks. For each song: the AUC of entropy at the one rule's ends
against at every other note (0.5 = no relation; 1 = every end is surer to be a high-entropy place than any non-end),
and the same for the_cut_after's ends. The last note (the song's end) is left out. Touches no gated file."""
import io, contextlib, math
from collections import Counter, defaultdict
with contextlib.redirect_stdout(io.StringIO()):
    import the_one_rule as R
    from the_one_rule3 import one_rule3
    from the_cut_after import cut_after
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
def entropies(sym):
    out = []
    for i in range(len(sym) - 1):
        seen = sym[:i + 1]; alphabet = set(seen); V = len(alphabet) + 1      # + one unheard symbol
        def dist(order):
            ctx = tuple(seen[len(seen) - order:]) if order else ()
            c = Counter(seen[j + order] for j in range(len(seen) - order) if tuple(seen[j:j + order]) == ctx) if order else Counter(seen)
            return c
        p = {s: 1.0 / V for s in list(alphabet) + ["<new>"]}
        for order in (0, 1, 2):
            if order > i: break
            c = dist(order); n = sum(c.values()); t = len(c)
            if n == 0: continue
            lam = n / (n + t)
            p = {s: lam * c.get(s, 0) / n + (1 - lam) * p[s] for s in p}
        z = sum(p.values()); out.append(-sum(v / z * math.log2(v / z) for v in p.values() if v > 0))
    return out
def auc(pos, neg):
    if not pos or not neg: return float("nan")
    return sum((a > b) + 0.5 * (a == b) for a in pos for b in neg) / (len(pos) * len(neg))
if __name__ == "__main__":
    print("AUC of next-note entropy at ends against other notes (0.5 = none): the one rule (prior + figures) / the_cut_after")
    allr, alla = [], []
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        nts = flat(sing(s, 0, 1)); sym = R.features(nts)[0]; H = entropies(sym); n = len(H)
        er = set(one_rule3(nts, 1, True)[0]); ea = set(cut_after(nts)[0])
        ar = auc([H[i] for i in range(n) if i in er], [H[i] for i in range(n) if i not in er])
        aa = auc([H[i] for i in range(n) if i in ea], [H[i] for i in range(n) if i not in ea])
        hr = sum(H[i] for i in range(n) if i in er) / max(1, len([i for i in range(n) if i in er])); hn = sum(H[i] for i in range(n) if i not in er) / max(1, len([i for i in range(n) if i not in er]))
        allr.append(ar); alla.append(aa)
        print(f"song {name}: one rule AUC {ar:.2f} (mean entropy at ends {hr:.2f} bits, elsewhere {hn:.2f}); the_cut_after AUC {aa:.2f}")
    print(f"mean AUC: one rule {sum(allr) / len(allr):.2f}; the_cut_after {sum(alla) / len(alla):.2f}")
    print("\nlocal: the share of the one rule's ends where entropy is above the mean of the two notes before and after it, against that share at other notes (controls for entropy falling as the song is learned)")
    tot = [0, 0, 0, 0]
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        nts = flat(sing(s, 0, 1)); sym = R.features(nts)[0]; H = entropies(sym); n = len(H); er = set(one_rule3(nts, 1, True)[0])
        def peak(i):
            nb = [H[j] for j in (i - 2, i - 1, i + 1, i + 2) if 0 <= j < n]; return H[i] > sum(nb) / len(nb)
        pe = [peak(i) for i in range(n) if i in er]; po = [peak(i) for i in range(n) if i not in er]
        tot[0] += sum(pe); tot[1] += len(pe); tot[2] += sum(po); tot[3] += len(po)
        print(f"song {name}: at ends {sum(pe)}/{len(pe)}; at other notes {sum(po)}/{len(po)}")
    print(f"all: at ends {tot[0]}/{tot[1]} = {tot[0] / tot[1]:.2f}; at other notes {tot[2]}/{tot[3]} = {tot[2] / tot[3]:.2f}")
