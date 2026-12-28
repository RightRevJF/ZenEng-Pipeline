"""one_state_gap.py: the gap between the listener with all the room it needs and a small one: are the three splits one?
(28 Dec; the maintainer's rulings of 02:08, point 3, and 03:09, point 3.)

For one tune and one set of prices, write m(r) for the chance of a reading r together with the notes, Z for their sum.
    V_full  = -log2 Z                                  what the full listener pays in all
    h(r)    = -log2 ( m(r) / Z )                       the surprise of a reading, the tune known (the page: the cost of a
                                                       reading is the cost of the tune and this)
    C(r)    = V_full + h(r)                            the price of one reading
A small listener gives readings up as it goes and predicts from what it holds.  K = the complete readings it never gave up.
    B = sum over its acts of giving up of  b_t = -log2 P(kept | held, the notes SO FAR)        test songs: banked
    S = -log2 P(K | the whole tune)      =  sum of  s_t = -log2 P(kept | held, the WHOLE tune)  test songs: charged back
    V_small - V_full = S - B                                                                    test songs' identity
    r_s = its best reading at the end, r* = the best reading of all.   h_K(r_s) = -log2 P(r_s | K, the whole tune)
    C(r_s) - C(r*)  =  ADD + UNDO  (deep reading, by its definitions; research vectors' gap of cheapest readings)
THE LINK:           C(r_s) - C(r*)  =  S + h_K(r_s) - h(r*)
so                  (ADD + UNDO) - (S - B)  =  B + h_K(r_s) - h(r*).

Counted here on made-up tunes: one level, bare prices, K = 7, no signs, the end told.  The small listener is a stand-in of
mine (the bound of 17 bits on a new open stretch, and at most `keep` merged states); it is not research vectors' build.
Checks that could fail: V_small from its own note-by-note predictions against V_full + S - B; S against the sum of s_t;
the link.  No song is opened.
"""
import math, random

K = 7
PER = math.log2(K) + 1


def p_unit(store, u, n):
    return store.get(u, 0) / (n + 1) + (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** len(u)


def p_open(store, u, n):
    return sum(c for s, c in store.items() if s[:len(u)] == u) / (n + 1) + (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** (len(u) - 1)


def extend(states, note):
    """states: {(store, open): (sum of closed chances, best closed chance)}.  Every continuation by one note."""
    nxt = {}
    def add(key, s, b):
        a = nxt.get(key)
        nxt[key] = (s, b) if a is None else (a[0] + s, max(a[1], b))
    for (store_f, u), (s, b) in states.items():
        add((store_f, u + (note,)), s, b)
        if u:
            store = dict(store_f); n = sum(store.values())
            pu = p_unit(store, u, n)
            store[u] = store.get(u, 0) + 1
            add((frozenset(store.items()), (note,)), s * pu, b * pu)
    return nxt


def mass(states, told_end=False):
    """The chance of each state with its open stretch: gone on (not told) or closed (the end told)."""
    out = {}
    for (store_f, u), (s, b) in states.items():
        store = dict(store_f); n = sum(store.values())
        f = p_unit(store, u, n) if told_end else p_open(store, u, n)
        out[(store_f, u)] = (s * f, b * f)
    return out


def finish(states, notes):
    for note in notes:
        states = extend(states, note)
    m = mass(states, told_end=True)
    return sum(s for s, _ in m.values()), max(b for _, b in m.values())


def prune(states, m, keep, CH):
    ok = []
    for key in states:
        store = dict(key[0]); u = key[1]
        explained = any(len(s) >= len(u) and s[:len(u)] == u for s in store)
        if CH is not None and not explained and len(u) * PER > CH:
            continue
        ok.append(key)
    ok.sort(key=lambda k: m[k][0], reverse=True)
    return {k: states[k] for k in ok[:keep]}


def gap(tune, keep=8, CH=17.0):
    n = len(tune)
    Z, best_all = finish({(frozenset(), ()): (1.0, 1.0)}, tune)
    V_full, h_star = -math.log2(Z), -math.log2(best_all / Z)
    held, V_small, B, S_steps, held_mass = {(frozenset(), ()): (1.0, 1.0)}, 0.0, 0.0, [], 1.0
    for t, note in enumerate(tune, 1):
        pre = extend(held, note)
        m_pre = mass(pre)
        tot_pre = sum(s for s, _ in m_pre.values())
        V_small += -math.log2(tot_pre / held_mass)                      # its own prediction of this note
        kept = prune(pre, m_pre, keep, CH)
        tot_kept = sum(m_pre[k][0] for k in kept)
        b_t = -math.log2(tot_kept / tot_pre)
        s_t = -math.log2(finish(kept, tune[t:])[0] / finish(pre, tune[t:])[0])
        B += b_t; S_steps.append((b_t, s_t))
        held, held_mass = kept, tot_kept
    M_K, best_K = finish(held, [])
    V_small += -math.log2(M_K / held_mass)                              # the end told
    S = -math.log2(M_K / Z)
    h_K = -math.log2(best_K / M_K)
    C_s, C_star = -math.log2(best_K), -math.log2(best_all)
    assert abs((V_small - V_full) - (S - B)) < 1e-8, "S - B"
    assert abs(S - sum(s for _, s in S_steps)) < 1e-8, "the sum of s_t"
    assert abs((C_s - C_star) - (S + h_K - h_star)) < 1e-8, "the link"
    return dict(V_full=V_full, V_small=V_small, B=B, S=S, h_star=h_star, h_K=h_K, G_paid=V_small - V_full, G_best=C_s - C_star, steps=S_steps)


def tune_of(rng, plan):
    lines, out = {}, []
    for c in plan:
        if c not in lines:
            lines[c] = [rng.randrange(K) for _ in range(4)]
        out += lines[c]
    return out


if __name__ == "__main__":
    rng = random.Random(20261228)
    print("Made-up tunes, lines of four notes, seven pitch classes, unmarked.  Ten of each plan; the middle one of each figure, bits.")
    print("The small listener: the bound of 17 bits and at most 8 states (a stand-in of mine).\n")
    print("   %-9s %7s %7s %9s %9s %7s %7s" % ("plan", "B", "S", "S - B", "best gap", "h(r*)", "h_K"))
    mid = lambda v: sorted(v)[len(v) // 2]
    for plan in ("AAAA", "ABCA", "ABCB", "ABCC", "ABCD"):
        R = [gap(tune_of(rng, plan)) for _ in range(10)]
        print("   %-9s %7.2f %7.2f %9.2f %9.2f %7.2f %7.2f      S - B below nothing on %d of 10"
              % (" ".join(plan), mid([r["B"] for r in R]), mid([r["S"] for r in R]), mid([r["G_paid"] for r in R]),
                 mid([r["G_best"] for r in R]), mid([r["h_star"] for r in R]), mid([r["h_K"] for r in R]), sum(r["G_paid"] < 0 for r in R)))
    print("\n   all three identities held on all 50 tunes to 1e-8 bits (asserted)")
    r = gap(tune_of(random.Random(5), "ABCA"))
    print("\nOne A B C A, note by note: what each act of giving up cost at the time (b) and with the whole tune known (s):")
    print("   b  " + " ".join("%5.2f" % b for b, _ in r["steps"]))
    print("   s  " + " ".join("%5.2f" % s for _, s in r["steps"]))
    print("   B %.2f, S %.2f, S - B %.2f; the gap of best readings %.2f = S %.2f + h_K %.2f - h(r*) %.2f"
          % (r["B"], r["S"], r["G_paid"], r["G_best"], r["S"], r["h_K"], r["h_star"]))
