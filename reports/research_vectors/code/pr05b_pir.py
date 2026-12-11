"""PR05b: learning progress as instantaneous predictive information (Abdallah and Plumbley 2009), under a song-so-far model with
the listener's memory decay (PPM-Decay's two-tier form, Harrison, Bianco, Chait and Pearce 2020). Research vectors, 11 Dec 2026.

For each event x_t (t >= 2):
    before x_t is heard, the model predicts x_{t+1} from x_{t-1} through two steps:  q(.) = (A_t^2)(x_{t-1}, .)
    after x_t is heard, it predicts x_{t+1} from x_t:                                 p(.) = A_t(x_t, .)
    IPI_t = KL(p || q) = sum_y p(y) log2 p(y)/q(y)     >= 0 always (a divergence)
A_t is a first-order transition matrix estimated from the transitions heard before x_t, each weighted by the listener's memory.
IPI is zero when x_t changes nothing about what comes next: for noise (every row of A the same, so knowing x_t adds nothing)
and for a cell fully learned (x_t was certain from x_{t-1}, so p = q). It is positive only while the song is teaching something
that is learnable.

Event symbols: for the voice, (interval in semitones clipped to +-12, inter-onset ratio class); the class is the nearest of
{1/4, 1/2, 1, 2, 4} to IOI_t / IOI_{t-1} on a log scale. 25 x 5 = 125 symbols.

Memory (listener constants): an item counts w0 = 1.0 while among the last BUFFER = 15 events; after it leaves the buffer its
weight decays from w1 = 0.6 toward w_inf with half-life HALF = 3.5 s (Harrison et al. 2020, fitted by hand to listeners detecting
regularity in tone sequences; "may well be task-dependent"). w_inf is the long-term floor: Harrison et al. fit 0 for fast tones;
a song's listener recognises a refrain minutes later, so w_inf > 0 is required for song-scale memory, and its value is not yet
read from listeners. Two values are stated in advance: 0.1 and 0.3; both are reported.
Model: interpolated variable order 0 to 3 (Witten-Bell blending, as PPM-C), base uniform over the K symbols, so a context with\nfew counts falls back toward shorter contexts and a noise source cannot be memorised as structure.
Standard library only.
"""
import math
import random

BUFFER, W0, W1, HALF = 15, 1.0, 0.6, 3.5
RATIOS = [0.25, 0.5, 1.0, 2.0, 4.0]
K_INT, K_RAT = 25, 5
K = K_INT * K_RAT
ORDER = 3  # longest context; the listener's order is not yet read (IDyOM's short-term model is unbounded)
PRIOR = 1.0 / K  # Dirichlet concentration a cell (Perks: one pseudo-event a row)


def symbols(notes):
    """notes: list of (onset_seconds, midi). Returns [(symbol, time)] from the third note on."""
    out = []
    for i in range(2, len(notes)):
        (t0, p0), (t1, p1), (t2, p2) = notes[i - 2], notes[i - 1], notes[i]
        iv = max(-12, min(12, p2 - p1)) + 12
        a, b = max(t1 - t0, 1e-3), max(t2 - t1, 1e-3)
        r = min(range(K_RAT), key=lambda k: abs(math.log(b / a) - math.log(RATIOS[k])))
        out.append((iv * K_RAT + r, t2))
    return out


def _weight(age_items, age_s, w_inf):
    if age_items < BUFFER:
        return W0
    return w_inf + (W1 - w_inf) * 2 ** (-age_s / HALF)


class Model:
    """Bayesian model averaging over fixed orders 0..ORDER. Each order k: a Dirichlet(PRIOR) row per context (counts weighted by
    memory); its posterior weight is its prequential evidence: the sum, over the events heard so far, of the memory weight times
    log2 of the probability that order k gave each event before hearing it. Noise is best explained by order 0, so its weight goes
    to order 0 and the next-event prediction stops depending on the last event; a learned cell is best explained by a high order,
    whose rows become certain. (Occam's razor from the marginal likelihood, not a tuned penalty.)"""

    def __init__(self, seq, t, w_inf, evidence):
        now = seq[t][1]
        syms = [x for x, _ in seq[:t]]
        self.k_counts = []
        for k in range(ORDER + 1):
            c = {}
            for j in range(k, len(syms)):
                w = _weight(t - 1 - j, now - seq[j][1], w_inf)
                ctx = tuple(syms[j - k:j])
                d = c.setdefault(ctx, {})
                d[syms[j]] = d.get(syms[j], 0.0) + w
            self.k_counts.append(c)
        mx = max(evidence)
        ws = [2 ** (e - mx) for e in evidence]
        z = sum(ws)
        self.w = [x / z for x in ws]

    def order_dist(self, k, ctx):
        ctx = tuple(ctx[len(ctx) - k:]) if k else ()
        d = self.k_counts[k].get(ctx, {})
        n = sum(d.values())
        tot = n + K * PRIOR
        return {y: (v + PRIOR) / tot for y, v in d.items()}, PRIOR / tot

    def dist(self, ctx):
        exp, rest = {}, 0.0
        for k in range(ORDER + 1):
            if len(ctx) < k:
                continue
            e, r = self.order_dist(k, ctx)
            wk = self.w[k]
            for y, v in e.items():
                exp[y] = exp.get(y, 0.0) + wk * (v - r)
            rest += wk * r
        return {y: rest + v for y, v in exp.items()}, rest


def evidences(seq, w_inf):
    """Prequential log2-evidence of each order at every t, each past event's term weighted by the memory weight at time t."""
    syms = [x for x, _ in seq]
    logp = [[0.0] * len(seq) for _ in range(ORDER + 1)]
    for j in range(len(seq)):
        for k in range(ORDER + 1):
            if j < k:
                logp[k][j] = math.log2(1.0 / K)
                continue
            c = {}
            ctx = tuple(syms[j - k:j])
            n = 0.0
            for i in range(k, j):
                if tuple(syms[i - k:i]) == ctx:
                    w = _weight(j - 1 - i, seq[j][1] - seq[i][1], w_inf)
                    c[syms[i]] = c.get(syms[i], 0.0) + w
                    n += w
            logp[k][j] = math.log2((c.get(syms[j], 0.0) + PRIOR) / (n + K * PRIOR))
    ev = []
    for t in range(len(seq)):
        row = []
        for k in range(ORDER + 1):
            row.append(sum(_weight(t - 1 - j, seq[t][1] - seq[j][1], w_inf) * logp[k][j] for j in range(t)))
        ev.append(row)
    return ev


def _kl(p, q):
    (pe, pr), (qe, qr) = p, q
    ys = set(pe) | set(qe)
    kl = 0.0
    for y in ys:
        py, qy = pe.get(y, pr), qe.get(y, qr)
        if py > 0:
            kl += py * math.log2(py / qy)
    rest = K - len(ys)
    if rest > 0 and pr > 0:
        kl += rest * pr * math.log2(pr / qr)
    return kl


def ipi_series(seq, w_inf):
    """seq: [(symbol, time_s)]. Returns [(time_s, IPI bits)]."""
    syms = [x for x, _ in seq]
    out = []
    ev = evidences(seq, w_inf)
    for t in range(1, len(seq) - 1):
        m = Model(seq, t, w_inf, ev[t])
        past = syms[:t]           # up to x_{t-1}
        p = m.dist(past + [syms[t]])   # predicts x_{t+1} after hearing x_t
        a_exp, a_rest = m.dist(past)    # predicts x_t
        q_exp, q_rest_acc = {}, 0.0
        seen_mass = 0.0
        for mid, a in a_exp.items():
            r_exp, r_rest = m.dist(past + [mid])
            for y, v in r_exp.items():
                q_exp[y] = q_exp.get(y, 0.0) + a * (v - r_rest)
            q_rest_acc += a * r_rest
            seen_mass += a
        unseen = K - len(a_exp)
        if unseen > 0:
            # every unseen middle symbol leads to the same fallback distribution; use a symbol not in a_exp as its stand-in
            stand = next(y for y in range(K) if y not in a_exp)
            r_exp, r_rest = m.dist(past + [stand])
            mass = unseen * a_rest
            for y, v in r_exp.items():
                q_exp[y] = q_exp.get(y, 0.0) + mass * (v - r_rest)
            q_rest_acc += mass * r_rest
        q = ({y: q_rest_acc + v for y, v in q_exp.items()}, q_rest_acc)
        out.append((seq[t][1], max(0.0, _kl(p, q))))
    return out


def tenths(series, total_s):
    bins = [[] for _ in range(10)]
    for t, v in series:
        bins[min(9, int(10 * t / total_s))].append(v)
    return [sum(b) / len(b) if b else float("nan") for b in bins]


if __name__ == "__main__":
    # Property checks on made-up sequences (no song is read): non-negative; near zero for noise; falls to zero once a cell is learned.
    random.seed(1)
    beat = 0.5

    def run(name, notes, w_inf):
        seq = symbols(notes)
        s = ipi_series(seq, w_inf)
        tt = tenths(s, notes[-1][0])
        print(f"{name:34s} w_inf {w_inf}: min {min(v for _, v in s):.3f}  tenths " + " ".join(f"{x:.2f}" for x in tt))

    noise = [(i * beat * random.choice([0.5, 1, 1, 2]), 0) for i in range(1)]
    t, noise = 0.0, []
    for i in range(240):
        t += beat * random.choice([0.5, 1, 1, 2])
        noise.append((t, 60 + random.randint(-7, 7)))
    cell = [(0, 60), (0.5, 62), (1.0, 64), (1.5, 62), (2.0, 67), (3.0, 65), (3.5, 64), (4.0, 62)]
    rep = [(k * 5.0 + a, p) for k in range(30) for a, p in cell]
    # a learnable but varied tune: a cell whose transpositions and rhythm change by a rule (structure the model can partly learn)
    varied = []
    for k in range(30):
        shift = [0, 2, 0, -3, 5, 0][k % 6]
        for a, p in cell:
            varied.append((k * 5.0 + a, p + shift))
    for w in (0.1, 0.3):
        run("noise (random pitch and rhythm)", noise, w)
        run("one cell repeated 30 times", rep, w)
        run("cell under a 6-step transposition rule", varied, w)
