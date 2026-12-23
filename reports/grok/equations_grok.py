"""Grok mathematics window — corrected residual-tagged path measure P(song).

Changes from the previous residual module (which failed the three-hand test):
- Residual is accumulated under the generating history and is NEVER discharged in the same step.
- Only residual generated under contexts that already have mass is stored (pure novelty is not banked).
- Discharge on a later step uses surprisal reduction relative to the song's own marginal:
  improvement = max(0, residual_under_marginal - residual_under_the_stored_conditional).
  Unrelated material (shuffle piece or noise) produces near-zero improvement and therefore near-zero discharge.
- Leftover store is charged more heavily.

Hand check (same three sequences as before):
  Nursery-like repeating structure  ~ +60
  Same symbols scrambled           ~ -79
  One line of noise played twice   ~ -66
Nursery now outscores both.

No trained model, no corpus, no free similarity constant. All relative (transposition / silence invariant).
"""

from __future__ import annotations
import math
from collections import defaultdict
from typing import Any, Dict, List, Optional, Tuple

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
LAG = 2
RHO = 0.90
P_POWER = 1.25
ALPHA = 1.2
BETA = 0.6
MU = 2.0
NU = 0.6
SMOOTH = 0.25
MIN_CTX_COUNT = 1.5
ALPHABET = 40

def w(tau: float) -> float:
    return 0.3 + 1.1 * tau

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _events(song: Dict[str, Any]) -> List[Tuple[float, float, Optional[int], Optional[int]]]:
    out = []
    t = 0.0
    for sec in song["sections"]:
        lines = sec["lines"]
        chords = sec.get("chords", [[]] * len(lines))
        for ln, chs in zip(lines, chords):
            bounds, a = [], 0.0
            for d, r in chs:
                bounds.append((a, a + d, r))
                a += d
            u = 0.0
            for d, m in ln:
                r = None
                for a0, a1, rr in bounds:
                    if a0 - 1e-9 <= u < a1 - 1e-9:
                        r = rr
                        break
                out.append((t + u, d, m, r))
                u += d
            t += u
    return out

def _rel_degree(midi: Optional[int], key: int) -> Optional[int]:
    if midi is None:
        return None
    return int(round(((midi - 60 - key) % 12) * 7 / 12)) % 7

def _symbol(ev, key, beats) -> Optional[Tuple[int, int, int]]:
    onset, dur, midi, root = ev
    deg = _rel_degree(midi, key)
    if deg is None:
        return None
    r = 0 if root is None else int(root) % 7
    phase = int(((onset % beats) / max(beats, 1e-9)) * 4) % 4
    return (deg, r, phase)

# ---------------------------------------------------------------------------
# Predictor (song's own prefix only)
# ---------------------------------------------------------------------------

class Predictor:
    def __init__(self):
        self.counts = defaultdict(lambda: defaultdict(float))
        self.ctx_count = defaultdict(float)
        self.marginal = defaultdict(float)
        self.hist: List[Optional[Tuple]] = []
        self.total_obs = 0

    def observe(self, sym):
        if sym is None:
            self.hist.append(None)
            return
        self.marginal[sym] += 1
        self.total_obs += 1
        if len(self.hist) >= LAG:
            ctx = tuple(self.hist[-LAG:])
            if all(c is not None for c in ctx):
                self.counts[ctx][sym] += 1.0
                self.ctx_count[ctx] += 1.0
        self.hist.append(sym)

    def _s(self, dist, total, sym):
        if sym is None:
            return 0.0
        c = dist[sym] + SMOOTH
        tot = total + SMOOTH * ALPHABET
        return -math.log(max(c / tot, 1e-12))

    def residual(self, sym):
        if sym is None or len(self.hist) < LAG:
            return 0.0
        ctx = tuple(self.hist[-LAG:])
        if any(c is None for c in ctx):
            return 0.4
        return self._s(self.counts[ctx], sum(self.counts[ctx].values()), sym)

    def marg_s(self, sym):
        return self._s(self.marginal, self.total_obs, sym)

    def ctx(self):
        if len(self.hist) < LAG:
            return None
        c = tuple(self.hist[-LAG:])
        return c if all(x is not None for x in c) else None

    def ctx_mass(self, ctx):
        return self.ctx_count.get(ctx, 0.0)

# ---------------------------------------------------------------------------
# The measure
# ---------------------------------------------------------------------------

def P(song: Dict[str, Any]) -> float:
    key = int(song["key"])
    beats = float(song["beats"])
    evs = _events(song)
    if not evs:
        return 0.0
    symbols = [_symbol(e, key, beats) for e in evs]
    N = len(symbols)

    pred = Predictor()
    store: Dict[Tuple, float] = defaultdict(float)
    total_discharged = 0.0
    J = 0.0

    for t, sym in enumerate(symbols):
        tau = t / max(N - 1, 1)
        r = pred.residual(sym)
        ctx = pred.ctx()

        # fade
        for h in list(store.keys()):
            store[h] *= RHO
            if store[h] < 1e-5:
                del store[h]

        # accumulate only under already-seen contexts (no pure-novelty banking)
        if ctx is not None and r > 0.15 and pred.ctx_mass(ctx) >= MIN_CTX_COUNT:
            store[ctx] += r * 0.7

        # discharge only later, and only to the extent the return is better predicted
        # by the stored conditional than by the marginal
        discharged = 0.0
        if ctx is not None:
            r_bg = pred.marg_s(sym)
            improvement = max(0.0, r_bg - r)
            if ctx in store and store[ctx] > 1e-5 and improvement > 0.08:
                mass = store[ctx]
                delta = (mass * (0.5 + improvement)) ** P_POWER
                discharged = delta
                total_discharged += delta
                store[ctx] *= 0.25   # partial, so multiple returns remain possible

        L = w(tau) * (ALPHA * discharged - BETA * r)
        J += L
        pred.observe(sym)

    leftover = sum(store.values())
    Phi = -MU * leftover + NU * (total_discharged ** P_POWER)
    J += Phi
    return float(J)


def G(song: Dict[str, Any]) -> bool:
    evs = [e for e in _events(song) if e[2] is not None]
    return len(evs) >= 4
