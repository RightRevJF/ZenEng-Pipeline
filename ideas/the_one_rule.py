"""Research vectors, 26 Dec (ORDER_one_listener; my section of THE_ONE_STATE): the one rule for line ends, tried on
made-up songs 1, 2, 4, 5, 6 and 7. A cut of the song costs, in bits, the code length of its lines under a lexicon
prior (GGJ's Dirichlet process; MDL as MAP) less the learned log-odds of my signs at its cuts. The best cut of the
notes heard so far is found by a left-to-right search, each line priced given the lines before it on the same path:
- a line met before on the path costs log2((N + 1) / count), with N the lines so far;
- a new line costs log2((N + 1) / 1) plus its notes at log2(classes heard) + log2(length kinds) bits each.
A line is its notes as (class, kind). Signs are the_cut_after's two notes' signs (long against the found beat, silence
of a beat), each a log-odds learned with half counts from the cuts of the best path on the notes before (one-way; a
never-heard sign weighs 0), in bits. Two readings: the best cut of the whole song at the end (batch),
and one-way, where an end is kept from the first note at which it is on the best path. Compared with the_cut_after's ends. alpha = 1 is a reading, not sourced. Touches no gated file."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    from the_return_revised import classes_at, resnap
    from the_cut_after import cut_after, beat_of
    from one_page_check import kinds
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
def features(notes):
    P = beat_of(notes) or 1.0; kl = kinds([d for d, _, _ in notes]); q = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    cl = classes_at(notes); sn = resnap(notes, cl); cls = sorted(cl)
    idx = lambda c: min(range(len(cls)), key=lambda k: min(abs(c % 1200 - cls[k]), 1200 - abs(c % 1200 - cls[k])))
    sym = [(idx(c), q(d)) for d, c, r in sn]
    sg = [{"long": q(d) > P * 1.05, "silence": r >= P * 0.95} for d, c, r in notes]
    return sym, sg, len(cls), len(kl)
def weights(sg, cuts, n):
    """log-odds in bits for each sign, from the cuts given (half counts; never heard -> 0)"""
    ends = set(cuts); ne = len(ends); nn = n - ne; w = {}
    for k in ("long", "silence"):
        a = sum(1 for i in range(n) if sg[i][k] and i in ends); b = sum(1 for i in range(n) if sg[i][k] and i not in ends)
        w[k] = 0.0 if a + b == 0 else math.log2(((a + .5) / (ne + 1)) / ((b + .5) / (nn + 1)))
    return w
def best_cut(sym, sg, ncl, nk, w):
    n = len(sym); bpn = math.log2(max(ncl, 2)) + math.log2(max(nk, 2))
    best = [(0.0, [], {})] + [None] * n                        # (cost, ends, lexicon counts)
    for i in range(1, n + 1):
        for s in range(0, i):
            if best[s] is None: continue
            c0, e0, lex = best[s]; unit = tuple(sym[s:i]); N = sum(lex.values())
            cost = math.log2((N + 1) / lex[unit]) if unit in lex else math.log2(N + 1) + len(unit) * bpn
            ev = sum(w[k] for k, v in sg[i - 1].items() if v) if i < n else 0.0   # the song's end needs no sign
            tot = c0 + cost - ev
            if best[i] is None or tot < best[i][0] - 1e-12:
                l2 = dict(lex); l2[unit] = l2.get(unit, 0) + 1; best[i] = (tot, e0 + [i - 1], l2)
    return best[n]
def one_rule(notes):
    sym, sg, ncl, nk = features(notes); n = len(notes); w = {"long": 0.0, "silence": 0.0}; prev = None; first = {}
    for t in range(2, n + 1):
        s2, g2, c2, k2 = features(notes[:t]); cost, ends, lex = best_cut(s2, g2, c2, k2, w)
        for e in ends[:-1]: first.setdefault(e, t)
        w = weights(g2, ends[:-1], t)                          # learned from this prefix's cuts, used at the next note
        prev = ends
    cost, ends, lex = best_cut(sym, sg, ncl, nk, w)
    committed = sorted(e for e, t in first.items()) + [n - 1]     # one-way: an end is kept from the note it is first on the best path
    return ends, w, cost, len(lex), sorted(set(committed))
if __name__ == "__main__":
    print("ends (1-based) - the_cut_after / the one rule; the one rule's learned sign weights (bits) and lexicon size")
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        n = flat(sing(s, 0, 1)); ea, _, _ = cut_after(n); eo, w, cost, L, ec = one_rule(n)
        A, O = set(ea), set(eo); hit = len(A & O)
        print(f"song {name}: after {[x + 1 for x in ea]}\n        one rule {[x + 1 for x in eo]}  "
              f"(shared {hit} of {len(A)}; extra {len(O - A)}); weights {{{', '.join(f'{k}: {v:+.2f}' for k, v in w.items())}}}; "
              f"{cost:.1f} bits, {L} line types\n        one-way commits {[x + 1 for x in ec]} (shared {len(A & set(ec))} of {len(A)}; extra {len(set(ec) - A)})")
