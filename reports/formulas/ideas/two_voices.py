"""Two voices in the ledger (BUILD_6_two_voices.md). Formulas window, by the writer's word of 25 Dec: harmony.

MADE-UP two-voice tunes only; it opens no song. No table of chords, from any song or from anywhere.

Each voice is heard as the plain listener hears one voice (plain_listener_check.py): held units of its own stream
vote for its next bar. Two more kinds of held thing vote, and all votes go into the one count, c / (n + 1):
  TOGETHER   pairs (tune bar, under bar) that sounded at once: when the tune's bar now is a change of a held pair's
             tune bar, the pair votes the same change of its under bar for the under-voice now.
  ANSWERING  pairs (one voice's bar, the other voice's NEXT bar): one leads, one answers. Both ways are kept.
Order within a bar: the tune is heard first, then the under-voice (told: which voice is the tune).
Figures are one memory for both voices: a figure met in either voice is known in both.
Run: python3 two_voices.py
"""
from math import log2
import plain_listener_check as P

def votes_pairs(pairs, given, CH):
    v = {}; seen = set()
    for k, (x, y) in enumerate(pairs):
        for _, r in CH:
            if r(x) == given:
                t = r(y)
                if (k, t) not in seen: seen.add((k, t)); v[t] = v.get(t, 0) + 1
    return v

def pool(*vs):
    out = {}
    for v in vs:
        for y, c in v.items(): out[y] = out.get(y, 0) + c
    return out

def price(x, v, known, ready=None):
    """ready = [bars altered so far, bars heard so far] turns on likeness in part (BUILD_5) for this voice: a bar may be
    said as a voted bar with k notes changed (more notes the same than changed), each changed note costing which note
    (log2 of the bar's length) and which other pitch (log2 3); readiness for an altered bar is charged at every bar,
    (altered + 1) / (heard + 2), as in BUILD_5."""
    n = sum(v.values()); N = len(known)
    p = v[x] / (n + 1) if x in v else (1 / (n + 1)) / (N - len(v) + 1)
    raw = -log2(p) + (0.0 if x in known else P.FRESH)
    if ready is None: return raw
    alt, heard = ready; plain = raw - log2((heard - alt + 1) / (heard + 2)); best = plain; changed = False
    for y, c in v.items():
        k = sum(1 for a, b in zip(x, y) if a != b)
        if 0 < k and 2 * k < len(x):
            cost = -log2(c / (n + 1)) + k * (log2(len(x)) + log2(3)) - log2((alt + 1) / (heard + 2))
            if cost < best: best = cost; changed = True
    ready[0] += changed; ready[1] += 1
    return best

def horizontal(L, bars, i):
    v = {}
    for _, vv in L.predict(bars, i):
        for y, c in vv.items(): v[y] = v.get(y, 0) + c
    return v

def kinds(pairs, CH): return len({min((r(x), r(y)) for _, r in CH) for x, y in pairs})

def together(A, B, use=("together", "a_leads", "b_leads"), detail=False, part=False):
    """returns the bits paid for each voice, bar by bar, heard together; and what is held at the end"""
    CH = P.CH; LA, LB = P.L(), P.L(); V = []; DAB = []; DBA = []; known = set(); pa = []; pb = []; rows = []; ready = [0, 0] if part else None
    for i in range(len(A)):
        a, b = A[i], B[i]
        va_h = horizontal(LA, A, i)
        va_d = votes_pairs(DBA, B[i - 1], CH) if i and "b_leads" in use else {}
        ca = price(a, pool(va_h, va_d), known); known |= {r(a) for _, r in CH}
        vb_h = horizontal(LB, B, i)
        vb_v = votes_pairs(V, a, CH) if "together" in use else {}
        vb_d = votes_pairs(DAB, A[i - 1], CH) if i and "a_leads" in use else {}
        cb = price(b, pool(vb_h, vb_v, vb_d), known, ready); known |= {r(b) for _, r in CH}
        pa.append(ca); pb.append(cb); rows.append((va_h, va_d, vb_h, vb_v, vb_d))
        LA.hear(A, i); LB.hear(B, i); V.append((a, b))
        if i: DAB.append((A[i - 1], b)); DBA.append((B[i - 1], a))
    figs = len({LA.key((x,)) for x in A + B})
    ptr = 2 * log2(max(4 * figs, 1))
    units = lambda L: L.held()[0] - sum(P.price_new(f) for f in L.figs)
    held = P.FRESH * figs + units(LA) + units(LB) + ptr * (kinds(V, CH) * ("together" in use) + kinds(DAB, CH) * ("a_leads" in use) + kinds(DBA, CH) * ("b_leads" in use))
    return (pa, pb, held, rows) if detail else (pa, pb, held)

def alone(A):
    L1, r1 = P.run(A); return sum(a[0] for a in r1), L1.held()[0]

def room(A):
    L1, _ = P.run(A); return {z: len({L1.key(U) for U in L1.tab[z]}) for z in P.SIZES}

def foretells(A, B):
    """in bits: what each voice tells of the other. NOW: the other voice's bar sounding at the same time (the voice told
    of is heard second). AHEAD: the other voice's bar one bar earlier. LEAD = ahead(tune of under) - ahead(under of tune):
    above zero, the tune leads; below, the under-voice leads; it is the turning (IDEA_the_turning), read in bits."""
    apart_a, apart_b, _ = together(A, B, use=())
    now_ab = sum(apart_b) - sum(together(A, B, use=("together",))[1])
    now_ba = sum(together(B, A, use=())[1]) - sum(together(B, A, use=("together",))[1])
    ahead_ab = sum(apart_b) - sum(together(A, B, use=("a_leads",))[1])
    ahead_ba = sum(apart_a) - sum(together(A, B, use=("b_leads",))[0])
    # the one rule: a tie that costs more than it saves is not listened for, so no voice tells less than nothing
    now_ab, now_ba, ahead_ab, ahead_ba = (max(0.0, x) for x in (now_ab, now_ba, ahead_ab, ahead_ba))
    return dict(now_tune_of_under=now_ab, now_under_of_tune=now_ba, ahead_tune_of_under=ahead_ab, ahead_under_of_tune=ahead_ba, lead=ahead_ab - ahead_ba)

WAYS = [(), ("together",), ("a_leads",), ("b_leads",), ("together", "a_leads"), ("together", "b_leads"), ("a_leads", "b_leads"),
        ("together", "a_leads", "b_leads")]
NAMES = {(): "apart", ("together",): "together", ("a_leads",): "the tune leads", ("b_leads",): "the under-voice leads",
         ("together", "a_leads"): "together, and the tune leads", ("together", "b_leads"): "together, and the under-voice leads",
         ("a_leads", "b_leads"): "each leads the other", ("together", "a_leads", "b_leads"): "together, and each leads the other"}

def read(A, B, show=True, name=""):
    """The least-cost rule again (BUILD_3): the listener hears the two voices in whichever of eight ways costs least.
    Not being told which costs at most log2(8) = 3 bits."""
    pa_alone, ha = alone(A); pb_alone, hb = alone(B)
    res = {w: together(A, B, use=w) for w in WAYS}
    paid = {w: sum(r[0]) + sum(r[1]) for w, r in res.items()}
    best = min(WAYS, key=lambda w: (paid[w], len(w))); order = sorted(WAYS, key=lambda w: paid[w])
    told = -log2(sum(2.0 ** (-paid[w]) for w in WAYS) / len(WAYS)) - paid[best]
    # what is held: each voice whole (figures once), or the tune whole and the under-voice only as its tie to the tune
    CH = P.CH; figs = len({P.L().key((x,)) for x in A + B}); ptr = 2 * log2(max(4 * figs, 1)); n = len(A)
    ties = {"sounding together": [(A[i], B[i]) for i in range(n)], "answering the tune": [(A[i - 1], B[i]) for i in range(1, n)]}
    tied = {nm: ha + ptr * kinds(pp, CH) + n * log2(kinds(pp, CH)) for nm, pp in ties.items()}
    tie = min(tied, key=tied.get); held_apart = res[()][2]
    out = dict(tune_alone=pa_alone, under_alone=pb_alone, paid=paid, best=best, bound=pa_alone + pb_alone - paid[best],
               under_adds=paid[best] - pa_alone, held=min(held_apart, tied[tie]), held_apart=held_apart, held_tune=ha, tie=tie if tied[tie] < held_apart else None,
               tie_kinds=kinds(ties[tie], CH), told=told, tune=sum(res[best][0]), under=sum(res[best][1]))
    if show:
        print("== %s" % name)
        print("   alone: tune %.2f, under-voice %.2f, in all %.2f" % (pa_alone, pb_alone, pa_alone + pb_alone))
        print("   cheapest hearing: %s: tune %.2f, under-voice %.2f, in all %.2f (next: %s, +%.2f); not being told costs %.2f" % (
              NAMES[best], out['tune'], out['under'], paid[best], NAMES[order[1]], paid[order[1]] - paid[best], told))
        print("   BOUND %.2f bits; the under-voice adds %.2f to the tune's %.2f" % (out['bound'], out['under_adds'], pa_alone))
        print("   HELD at the end: the tune alone %.1f; both voices %.1f (%s); each kept whole would be %.1f" % (
              ha, out['held'], "the under-voice kept only as %d kind%s of tie, %s" % (out['tie_kinds'], "" if out['tie_kinds'] == 1 else "s", out['tie']) if out['tie'] else "each kept whole", held_apart))
        f = foretells(A, B); out['foretells'] = f
        print("   FORETELLS, sounding at once: the tune of the under-voice %.2f, the under-voice of the tune %.2f; a bar ahead: the tune of the under-voice %.2f, the under-voice of the tune %.2f; LEAD %+.2f (%s)" % (
              f['now_tune_of_under'], f['now_under_of_tune'], f['ahead_tune_of_under'], f['ahead_under_of_tune'], f['lead'],
              "the tune leads" if f['lead'] > 1 else "the under-voice leads" if f['lead'] < -1 else "neither leads"))
        ra, rb = room(A), room(B)
        print("   the room, kinds at each size (16, 8, 4, 2 bars): tune %s; under-voice alone %s; kept as a tie: %s" % (
              "/".join(str(ra[z]) for z in P.SIZES), "/".join(str(rb[z]) for z in P.SIZES), ("%d place%s" % (out['tie_kinds'], "" if out['tie_kinds'] == 1 else "s")) if out['tie'] else "no"))
        print("   every way: " + "; ".join("%s %.1f" % (NAMES[w], paid[w]) for w in WAYS))
    return out

if __name__ == "__main__":
    import random
    G = (1, 2, 4, 3); T, B_, R = P.T(G), P.Bk(G), P.TB(G); F = {"G": G, "T": T, "B": B_, "R": R}
    bars = lambda s: [F[c] for c in s]
    tune = bars("GTGTBRGTBRGRGTBT")                      # the third song of BUILD_4
    rng = random.Random(4)
    unders = [("doubled: the same bar in both voices", list(tune)),
              ("mirror: the tune turned over", [P.T(x) for x in tune]),
              ("answer: the tune one bar late", [G] + tune[:-1]),
              ("answer, turned over: the tune one bar late and turned over", [T] + [P.T(x) for x in tune[:-1]]),
              ("ground: one bar repeated under the tune", [G] * 16),
              ("a tune of its own (perfectly nested)", bars("GGGGTTTTBBBBRRRR")),
              ("noise: the four forms in random order", [F[rng.choice("GTBR")] for _ in range(16)])]
    print("the tune: third song, alone %.2f bits" % alone(tune)[0])
    for name, under in unders: read(tune, under, name=name)
    for nm, under, way in (("mirror, heard together", [P.T(x) for x in tune], ("together",)), ("answer, heard with the tune leading", [G] + tune[:-1], ("a_leads",))):
        pa, pb, held, rows = together(tune, under, use=way, detail=True)
        print("%s, bar by bar:" % nm); print("   tune  " + " ".join("%.2f" % x for x in pa)); print("   under " + " ".join("%.2f" % x for x in pb))
        nmf = {G: "G", T: "T", B_: "B", R: "R"}
        for i in range(6):
            va_h, va_d, vb_h, vb_v, vb_d = rows[i]
            f = lambda v: " ".join("%s×%d" % (nmf[y], c) for y, c in v.items()) or "-"
            print("     bar %d: tune %s, own votes [%s]; under %s, own votes [%s], together [%s], answering [%s]" % (
                  i + 1, nmf[tune[i]], f(va_h), nmf[under[i]], f(vb_h), f(vb_v), f(vb_d)))

    print("\n-- played backwards (both voices): who leads changes")
    for nm, under in (("answer: the tune one bar late", [G] + tune[:-1]), ("mirror", [P.T(x) for x in tune])):
        f1 = foretells(tune, under); f2 = foretells([P.Bk(x) for x in reversed(tune)], [P.Bk(x) for x in reversed(under)])
        print("   %s: LEAD forwards %+.2f, backwards %+.2f" % (nm, f1['lead'], f2['lead']))
    print("\n-- a note that breaks the tie (mirror; the under-voice's bar 6 is 3 4 2 1; its last note changed to 2)")
    under = [P.T(x) for x in tune]; broke = list(under); broke[5] = (3, 4, 2, 2)
    for nm, u in (("kept", under), ("broken", broke)):
        pa, pb, _ = together(tune, u, use=("together",), part=True)
        print("   %s: under-voice bar by bar %s | in all %.2f" % (nm, " ".join("%.2f" % x for x in pb), sum(pb)))
    print("\n-- the other two made-up songs, each with three under-voices")
    for nm, song in (("first song", bars("GTGTBRGTBRBRGTGG")), ("second song", bars("GTGTBRGTGTTTBRGT"))):
        for un, under in (("mirror", [P.T(x) for x in song]), ("answer", [G] + song[:-1]), ("ground", [G] * 16)):
            o = read(song, under, show=False); f = foretells(song, under)
            print("   %s, %s: tune alone %.2f; cheapest hearing: %s, %.2f in all; the under-voice adds %.2f; BOUND %.2f; LEAD %+.2f; held %.1f (tune alone %.1f)" % (
                  nm, un, o['tune_alone'], NAMES[o['best']], o['paid'][o['best']], o['under_adds'], o['bound'], f['lead'], o['held'], o['held_tune']))
