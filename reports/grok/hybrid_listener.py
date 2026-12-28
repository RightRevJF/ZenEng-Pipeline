"""
hybrid_listener.py — reproducible implementation of ONE_SYSTEM / HYBRID_V3
Branch: grok-math. 28 Dec 2026.

Exact parameters for published tables:
  Long examples: M=4, alpha=0.5, C=10.0, c_rate=3.0, alphabet size 8
  W_min search:  M=3, alpha=0.5, C=8.0, alphabet ABCD, eps=0.55, min_resolved=0.1

STRUCTURAL CHOICES (named, not derived from predictive information):
  - oldest-pending discharge rule
  - discharge floor = 0.5 * Held when relief > 0 on oldest return
  - non-oldest discharge fraction = 0.25
  - accumulation threshold = 0.08 excess surprisal
  - clock drain only when duration d > 1

Run: python reports/grok/hybrid_listener.py
"""

from collections import defaultdict, Counter, deque
from itertools import product
import math

def log2(x):
    return math.log2(x) if x > 0 else -1e9

def entropy(probs):
    return -sum(p * log2(p) for p in probs if p > 0)

def dirichlet_pred(counts, alpha, alphabet):
    total = sum(counts.get(a, 0) for a in alphabet) + alpha * len(alphabet)
    return {a: (counts.get(a, 0) + alpha) / total for a in alphabet}


class HybridListener:
    def __init__(self, alphabet, M=4, alpha=0.5, C=10.0, c_rate=3.0):
        self.alphabet = list(alphabet)
        self.M = M
        self.alpha = alpha
        self.C = C
        self.c_rate = c_rate
        self.reset()

    def reset(self):
        self.history = []
        self.ctx_counts = defaultdict(Counter)
        self.global_counts = Counter()
        self.pending = deque()
        self.held = 0.0
        self.resolved = 0.0
        self.traj = []

    def _pred(self, ctx):
        if sum(self.ctx_counts[ctx].values()) > 0:
            return dirichlet_pred(self.ctx_counts[ctx], self.alpha, self.alphabet)
        return dirichlet_pred(self.global_counts, self.alpha, self.alphabet)

    def step(self, sym, dt=1.0):
        t = len(self.history)
        held_before = self.held
        discharge = 0.0
        clock = 0.0
        surprisal = 0.0
        relief = 0.0
        info_gain = 0.0
        added = 0.0

        if t == 0:
            self.history.append(sym)
            self.global_counts[sym] += 1
            self.pending.append((sym, 0.0))
            self.traj.append(dict(t=t, sym=sym, held_in=0.0, disch=0.0, clock=0.0,
                                  held_out=0.0, surprisal=0.0, relief=0.0,
                                  info_gain=0.0, added=0.0))
            return

        extra = max(0.0, dt - 1.0)
        if extra > 0 and self.held > 0:
            clock = min(self.held, self.c_rate * extra)
            self.held -= clock
            if self.held <= 1e-12:
                self.pending.clear()
                self.held = 0.0
            else:
                scale = self.held / (self.held + clock)
                self.pending = deque((s, max(0.0, h * scale)) for s, h in self.pending)

        ctx = tuple(self.history[max(0, t - self.M):])
        pred = self._pred(ctx)
        h_pred = entropy(pred.values())
        p_sym = max(pred.get(sym, 0.0), 1e-15)
        surprisal = -log2(p_sym)
        relief = max(0.0, h_pred - surprisal)

        new_counts = Counter(self.ctx_counts[ctx])
        new_counts[sym] += 1
        pred_after = dirichlet_pred(new_counts, self.alpha, self.alphabet)
        info_gain = max(0.0, h_pred - entropy(pred_after.values()))

        if self.pending and sym == self.pending[0][0]:
            debt = self.pending[0][1]
            discharge = min(self.held, debt + relief + info_gain)
            if discharge < 0.5 * self.held and relief > 0:
                discharge = min(self.held, max(discharge, 0.5 * self.held))
            self.held = max(0.0, self.held - discharge)
            self.pending.popleft()
        elif any(s == sym for s, _ in self.pending):
            discharge = min(self.held, 0.25 * (relief + info_gain + 0.1))
            self.held = max(0.0, self.held - discharge)
            for i, (s, h) in enumerate(self.pending):
                if s == sym:
                    del self.pending[i]
                    break

        self.resolved += discharge + clock

        excess = surprisal - h_pred
        if excess > 0.08:
            added = min(excess, self.C - self.held)
            if added > 0:
                self.held += added
                self.pending.append((sym, added))

        while self.held > self.C + 1e-12 and self.pending:
            s, h = self.pending.popleft()
            self.held = max(0.0, self.held - h)

        self.traj.append(dict(t=t, sym=sym, held_in=held_before, disch=discharge,
                              clock=clock, held_out=self.held, surprisal=surprisal,
                              relief=relief, info_gain=info_gain, added=added))
        self.ctx_counts[ctx][sym] += 1
        self.global_counts[sym] += 1
        self.history.append(sym)

    def run(self, seq, dts=None):
        self.reset()
        if dts is None:
            dts = [1.0] * len(seq)
        for sym, dt in zip(seq, dts):
            self.step(sym, dt)
        return self.traj

    def summary(self):
        return dict(
            resolved=self.resolved,
            disch=sum(r['disch'] for r in self.traj),
            clock=sum(r['clock'] for r in self.traj),
            final=self.held,
            integral=sum(r['held_in'] for r in self.traj),
        )


if __name__ == "__main__":
    alph8 = list("ABCDEFGH")
    alph4 = list("ABCD")

    print("REPRODUCE HYBRID_V3 TABLES")
    tests = [
        ("ABCA", list("ABCA"), None, alph8),
        ("ABCB", list("ABCB"), None, alph8),
        ("ABCX", list("ABCX"), None, alph8),
        ("G equal duration", list("ABCDEFGA"), None, alph8),
        ("G held final x3", list("ABCDEFGA"), [1,1,1,1,1,1,1,3.0], alph8),
        ("Vamp", list("ABABABAB"), None, alph8),
        ("Scramble", list("ABCDEFGH"), None, alph8),
        ("ABA", list("ABACA"), None, alph8),
    ]
    for name, seq, dts, alph in tests:
        L = HybridListener(alph, M=4, alpha=0.5, C=10.0, c_rate=3.0)
        L.run(seq, dts)
        s = L.summary()
        print(f"{name}: resolved={s['resolved']:.3f}  final={s['final']:.3f}")

    print("\nW_MIN SEARCH (strong filter)")
    for length in [5, 6, 7]:
        well = []
        for seq in product(alph4, repeat=length):
            if seq[0] != 'A' or seq[-1] != 'A':
                continue
            if len(set(seq)) < 2:
                continue
            L = HybridListener(alph4, M=3, alpha=0.5, C=8.0, c_rate=3.0)
            L.run(seq)
            s = L.summary()
            if s['final'] <= 0.55 and s['resolved'] >= 0.1:
                well.append((''.join(seq), s['resolved'], s['final']))
        well.sort(key=lambda x: x[1])
        print(f"L={length}: n={len(well)}  W_min={well[0][1]:.3f} ({well[0][0]})  "
              f"W_max={well[-1][1]:.3f} ({well[-1][0]})  Gamma_max={well[-1][1]-well[0][1]:.3f}")
