"""
Speech-coupling aligner for Luthier's 3/4 and 6/8 questions (Q1, Q2).

A line of English syllables (stress pattern only) is placed on a metric grid
(eighth-note slots) by minimising, or sampling with maximum-entropy weights,
a cost with three terms:

  (i)   phase:    every syllable at slot s costs lam_O * (1 - M(s));
                  a stressed one adds lam_S * (1 - M(s)); an unstressed one
                  adds lam_U * Bar(s) (the bar oscillator's pulse only)
                  M(s) is the summed attentional pulse of a bank of coupled
                  oscillators (bar, beat, division, plus the speech-intrinsic
                  harmonic that the metre lacks), each a Gaussian pulse in
                  MILLISECONDS of width w around its phase zero, with
                  strength A_n = n**(-gamma)   (n = harmonic number in the bar).
  (ii)  duration: each non-final syllable's grid length d (slots) is compared
                  with c * natural duration (English: stressed 300 ms,
                  unstressed 140 ms, Fant, Kruckenberg & Nord 1991; short lax
                  stressed syllables 100 ms, assumption after Temperley &
                  Temperley 2011): lam_D * (ln d - ln(c*nat))**2.
                  c (the song-to-speech stretch) is a latent variable,
                  marginalised over a log grid.  The final syllable has a
                  final-lengthening factor F and half weight.
  (iii) clash:    two adjacent stressed syllables cost lam_C if the first is
                  shorter than one beat.

Everything is OUR INFERENCE (a model), built from published components.
Run:  python3 aligner.py            (writes results.json and prints tables)
"""
import numpy as np, json, math, sys, warnings
warnings.filterwarnings('ignore')

RNG = np.random.default_rng(20261128)

METRES = {
    # slots per bar (eighths), slots per beat, metric harmonics, speech-only harmonic
    '3/4': dict(S=6, beat=2, metric=[1, 3, 6], speech_extra=[2], beat_ms_per_bpm=60.0),
    '6/8': dict(S=6, beat=3, metric=[1, 2, 6], speech_extra=[3], beat_ms_per_bpm=60.0),
    '4/4': dict(S=8, beat=2, metric=[1, 2, 4, 8], speech_extra=[3], beat_ms_per_bpm=60.0),
}


def slot_ms(metre, bpm):
    """duration of one eighth slot in ms; bpm is of the felt beat
    (quarter in 3/4 and 4/4, dotted quarter in 6/8)."""
    m = METRES[metre]
    return 60000.0 / bpm / m['beat']


def strength(metre, bpm, gamma=1.0, w=60.0, alpha=0.0):
    """M(s) for s = 0..S-1.  Pulses: for harmonic n, phase zeros at k*S/n.
    alpha scales the speech-intrinsic harmonic (Cummins & Port 1/2 or 1/3
    attractor that the written metre does not contain)."""
    m = METRES[metre]; S = m['S']; dt = slot_ms(metre, bpm)
    bar_ms = S * dt
    M = np.zeros(S)
    harmonics = [(n, n ** (-gamma)) for n in m['metric']]
    harmonics += [(n, alpha * n ** (-gamma)) for n in m['speech_extra']]
    norm = sum(a for n, a in harmonics)
    for n, A in harmonics:
        if A == 0:
            continue
        zeros = np.arange(n) * bar_ms / n
        for s in range(S):
            t = s * dt
            d = np.abs(((t - zeros) + bar_ms / 2) % bar_ms - bar_ms / 2)
            M[s] += A * np.exp(-d.min() ** 2 / (2 * w ** 2))
    return M / norm


def bar_pulse(metre, bpm, w=60.0):
    m = METRES[metre]; S = m['S']; dt = slot_ms(metre, bpm); bar_ms = S * dt
    out = np.zeros(S)
    for s in range(S):
        d = min(s * dt, bar_ms - s * dt)
        out[s] = np.exp(-d ** 2 / (2 * w ** 2))
    return out


# ---------------------------------------------------------------- texts
def make_line(kind, rng):
    """returns list of (stress, short) ; stress 1/0.  Foot-size mixes for
    'mixed' are OUR ASSUMPTION (no measured foot-size distribution found)."""
    if kind == 'trochaic':
        k = rng.integers(3, 5); pat = [1, 0] * k
        if rng.random() < 0.5: pat = pat[:-1]          # catalectic
    elif kind == 'iambic':
        k = rng.integers(3, 5); pat = [0, 1] * k
    elif kind == 'dactylic':
        k = rng.integers(2, 4); pat = [1, 0, 0] * k + [1]
    elif kind == 'anapestic':
        k = rng.integers(2, 4); pat = [0, 0, 1] * k
    elif kind == 'mixed':
        ana = rng.choice([0, 1, 2], p=[0.35, 0.45, 0.20])
        pat = [0] * ana
        nfeet = rng.integers(3, 5)
        for f in range(nfeet):
            size = rng.choice([1, 2, 3], p=[0.20, 0.55, 0.25])
            pat += [1] + [0] * (size - 1)
        if pat[-1] == 0 and rng.random() < 0.5:
            pat = pat[:-1] if len(pat) > 3 else pat
    else:
        raise ValueError(kind)
    return pat


# ---------------------------------------------------------------- aligner
def align(pat, metre, bars, bpm, P=None, gamma=1.0, w=60.0, alpha=0.0,
          lam_S=1.0, lam_U=1.0, lam_O=0.5, lam_D=0.5, lam_C=1.0, F=2.0, T=None,
          f_short=0.0, rng=RNG, short_flags=None, nat_S=300.0, nat_U=140.0,
          nat_short=100.0, return_cost=False):
    """Return onset slots (relative to the line's first bar line; negative =
    pickup) by min-cost (T None) or maxent sampling at temperature T."""
    m = METRES[metre]; S = m['S']; beat = m['beat']
    if P is None:
        P = 2               # pickup room: an eighth or a quarter (834's two sizes)
    L = bars * S            # 'bars' = all bars of the line, the last one holding the final note
    pos = np.arange(-P, L)            # candidate onsets
    N = len(pos)
    M = strength(metre, bpm, gamma, w, alpha)
    Bar = bar_pulse(metre, bpm, w)
    Ms = M[pos % S]; Bs = Bar[pos % S]
    n = len(pat)
    if short_flags is None:
        short_flags = [(s == 1 and rng.random() < f_short) for s in pat]
    nat = np.array([(nat_short if sh else nat_S) if s else nat_U
                    for s, sh in zip(pat, short_flags)], float)
    nat_final = nat[-1] * F
    # node costs
    node = np.zeros((n, N))
    for i, s in enumerate(pat):
        # every syllable onset is drawn to the oscillator bank (syllable-rate
        # coupling); stresses get the extra pull; stressless syllables are
        # pushed off the bar's phase zero only (Hayes: no stressless in S)
        node[i] = lam_O * (1 - Ms) + (lam_S * (1 - Ms) if s else lam_U * Bs)
    # the line fills its bars: it starts in the first half bar (or the pickup)
    # and its last syllable starts in the second-last bar or on the last bar's
    # downbeat (where it is held)
    node[0] = np.where(pos < S // 2, node[0], np.inf)
    node[-1] = np.where((pos >= (bars - 2) * S) & (pos <= (bars - 1) * S), node[-1], np.inf)
    # c grid (slots per ms)
    c0 = (bars - 1) * S / (nat[:-1].sum() + 0.5 * nat_final)
    cgrid = c0 * np.exp(np.linspace(-0.8, 0.8, 17))
    D = pos[None, :] - pos[:, None]                     # d from a to b
    valid = D >= 1
    logD = np.log(np.where(valid, D, 1))
    end_d = (L - pos).astype(float)                     # final syllable length
    end_ok = end_d >= S     # last syllable starts no later than the last bar's downbeat
    results = []
    for c in cgrid:
        # transition cost matrices per syllable i -> i+1
        trans = []
        for i in range(n - 1):
            dc = lam_D * (logD - math.log(c * nat[i])) ** 2
            if pat[i] == 1 and pat[i + 1] == 1:
                dc = dc + lam_C * (D < beat)
            dc = np.where(valid, dc, np.inf)
            trans.append(dc)
        fin = np.where(end_ok,
                       0.5 * lam_D * (np.log(np.maximum(end_d, 1)) - math.log(c * nat_final)) ** 2,
                       np.inf)
        results.append((c, trans, fin))

    def lse(x, axis):
        mx = np.max(x, axis=axis, keepdims=True)
        mx = np.where(np.isfinite(mx), mx, 0)
        return np.squeeze(mx, axis) + np.log(np.sum(np.exp(x - mx), axis=axis))

    if T is None:   # min-sum
        best = (np.inf, None)
        for c, trans, fin in results:
            cost = node[0].copy(); back = []
            for i in range(n - 1):
                tot = cost[:, None] + trans[i]
                arg = np.argmin(tot, axis=0); back.append(arg)
                cost = tot[arg, np.arange(N)] + node[i + 1]
            cost = cost + fin
            j = int(np.argmin(cost))
            if cost[j] < best[0]:
                path = [j]
                for i in range(n - 2, -1, -1):
                    path.append(int(back[i][path[-1]]))
                best = (cost[j], path[::-1])
        if return_cost:
            return pos[best[1]], short_flags, float(best[0])
        return pos[best[1]], short_flags
    # sampling: forward filtering, backward sampling; c marginalised
    logZ = []; fwd_all = []
    for c, trans, fin in results:
        a = -node[0] / T; fwd = [a]
        for i in range(n - 1):
            a = lse(fwd[-1][:, None] - trans[i] / T, 0) - node[i + 1] / T
            fwd.append(a)
        a_end = fwd[-1] - fin / T
        logZ.append(lse(a_end, 0)); fwd_all.append((fwd, a_end, trans))
    logZ = np.array(logZ)
    pc = np.exp(logZ - logZ.max()); pc /= pc.sum()
    k = rng.choice(len(cgrid), p=pc)
    fwd, a_end, trans = fwd_all[k]
    pr = np.exp(a_end - a_end.max()); pr /= pr.sum()
    j = rng.choice(N, p=pr); path = [j]
    for i in range(n - 2, -1, -1):
        lp = fwd[i] - trans[i][:, path[-1]] / T
        pr = np.exp(lp - lp.max()); pr /= pr.sum()
        path.append(rng.choice(N, p=pr))
    return pos[path[::-1]], short_flags


# ---------------------------------------------------------------- stats
def tally(metre, pat, onsets, short_flags):
    m = METRES[metre]; S = m['S']; beat = m['beat']
    beats = set(range(0, S, beat))
    out = []
    for i, (s, p) in enumerate(zip(pat, onsets)):
        slot = p % S
        nxt = onsets[i + 1] if i + 1 < len(onsets) else None
        prv = onsets[i - 1] if i > 0 else None
        # early (anticipation): on the slot just before a beat, that beat empty
        ant = bool(((slot + 1) % S in beats) and (nxt is None or nxt > p + 1))
        # late (delay): on the slot just after a beat, that beat empty
        late = bool(((slot - 1) % S in beats) and slot not in beats and
                    (prv is not None and prv < p - 1))   # a line-initial syllable is never 'late'
        d = int((nxt - p) if nxt is not None else -1)
        dn = int(onsets[i + 2] - nxt) if (nxt is not None and i + 2 < len(onsets)) else -1
        # short-long ('snap' family): stressed on a beat, one slot long, next
        # syllable unstressed and at least two slots long
        snap = bool(s and slot in beats and d == 1 and i + 1 < len(pat) and pat[i + 1] == 0 and dn >= 2)
        out.append(dict(stress=s, slot=int(slot), pos=int(p), first=(i == 0), last=(i == len(pat) - 1),
                        ant=ant, late=late, snap=snap, short=bool(short_flags[i]), dur=d))
    return out


def run(metre, kind, rho, bpm, nlines=600, rng=RNG, fw=0.0, **kw):
    """fw: share of phonetically unstressed syllables that a dictionary would
    nevertheless COUNT as stressed (monosyllabic function words); placement is
    unchanged, only the tally."""
    S = METRES[metre]['S']; beat = METRES[metre]['beat']
    recs = []; nbars = 0
    for _ in range(nlines):
        pat = make_line(kind, rng)
        # bar count: the cheaper of floor and ceil of n/rho (rho = syllables per
        # bar, held last bar included), as a setter would choose
        x = len(pat) / rho
        cands = sorted({max(2, int(np.floor(x))), max(2, int(np.ceil(x)))})
        sh0 = [(s == 1 and rng.random() < kw.get('f_short', 0.0)) for s in pat]
        kw0 = {k: v for k, v in kw.items() if k not in ('T', 'f_short')}
        costs = [align(pat, metre, b, bpm, rng=rng, short_flags=sh0, return_cost=True, **kw0)[2] for b in cands]
        bars = cands[int(np.argmin(costs))]
        nbars += bars
        kw1 = {k: v for k, v in kw.items() if k != 'f_short'}
        on, sh = align(pat, metre, bars, bpm, rng=rng, short_flags=sh0, **kw1)
        t = tally(metre, pat, on, sh)
        for r in t:
            r['counted'] = bool(r['stress'] or rng.random() < fw)
        recs += t
    st = [r for r in recs if r['stress']]
    ct = [r for r in recs if r['counted']]
    by = np.zeros(S)
    for r in ct:
        by[r['slot']] += 1
    by /= max(1, len(ct))
    mid = [r for r in st if not r['first'] and not r['last']]
    mid_by = np.zeros(S)
    for r in mid:
        mid_by[r['slot']] += 1
    mid_by /= max(1, len(mid))
    firsts = [r for r in st if r['first']]
    early_first = np.mean([r['pos'] < 0 for r in firsts]) if firsts else float('nan')
    early_first_8 = np.mean([r['pos'] == -1 for r in firsts]) if firsts else float('nan')
    ant = np.mean([r['ant'] for r in st]); late = np.mean([r['late'] for r in st])
    snap = np.mean([r['snap'] for r in st])
    snap_short = np.mean([r['snap'] for r in st if r['short']]) if any(r['short'] for r in st) else None
    p_stress = len(st) / len(recs)
    spb = len(st) / nbars
    return dict(metre=metre, kind=kind, rho=rho, bpm=bpm, fw=fw,
                share_by_slot=by.round(3).tolist(), beat1=float(by[0].round(3)),
                midline_by_slot=mid_by.round(3).tolist(),
                p_stress=round(p_stress, 3), stresses_per_sung_bar=round(spb, 3),
                ceiling=round(min(1, 1 / spb), 3),
                early_entry_given_initial_stress=(None if not firsts else round(float(early_first), 3)),
                early_by_eighth_given_initial_stress=(None if not firsts else round(float(early_first_8), 3)),
                n_initial_stress=len(firsts),
                anticipation_share=round(float(ant), 3), delay_share=round(float(late), 3),
                early_over_early_plus_late=(None if ant + late == 0 else round(float(ant / (ant + late)), 3)),
                snap_share=round(float(snap), 3),
                snap_share_short_stressed=(None if snap_short is None else round(float(snap_short), 3)),
                **{k: v for k, v in kw.items() if k != 'rng'})


if __name__ == '__main__':
    out = []
    print('see run_all.py')
