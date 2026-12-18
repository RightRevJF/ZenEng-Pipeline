"""Grok mathematics window — path measure P(song) for the revised variational set.

Implements the single quantity J of reports/grok/EQUATIONS.md (18 Dec revision):
- fading store of unresolved distance (grows only on departures),
- explicit positive cost on every rise,
- super-linear (p > 1) payment on discharged store,
- strictly increasing temporal weight (breaks time-reversal symmetry),
- short-horizon surprise against a simple prediction kernel.

Every constant is a concrete number with its source stated in the module-level comment.
No song data were used to choose the numbers.

Song form: the dict expected by studies/yardstick/path_test.py
  {"key": int, "beats": float, "sections": [{"kind": str, "lines": [[(dur, midi|None), ...], ...],
                                             "chords": [[(beats, root|None), ...], ...]}, ...]}
"""

import math
from typing import Any, Dict, List, Optional, Tuple

# ---------------------------------------------------------------------------
# Constants (all fixed; sources in comments)
# ---------------------------------------------------------------------------

# Consonance / distance weights (classical interval rankings, not song data)
PITCH_WEIGHT = 1.0          # scale-degree distance
HARM_WEIGHT  = 1.2          # chord-root distance in fifths (0..3)
RHYTHM_WEIGHT = 0.4         # phase / duration irregularity (kept small)
STRESS_WEIGHT = 0.3         # placeholder; stress stream not fully populated in yardstick songs

# Store dynamics
RHO = 0.85                  # fade per step (half-life ~4 steps; auditory short-term memory scale)
P_POWER = 1.4               # 1 < p < 2; lower bound defeats pure loops, upper keeps multiple returns alive

# Relative scales (dimensional consistency so terms are comparable; not fitted)
ALPHA = 1.0                 # coefficient on (discharged store)^p
BETA  = 0.6                 # coefficient on explicit departure cost
GAMMA = 0.35                # coefficient on surprise
ETA   = 0.15                # coefficient on local alignment reward
LAMBDA = 1.5                # terminal cost on final distance
MU     = 1.0                # terminal cost on leftover store
NU     = 0.8                # terminal reward on (total discharged)^p

# Temporal weight: strictly increasing (path yardstick requires broken time symmetry)
def w(tau: float) -> float:
    """tau = t / N in [0,1]; mild sigmoid, always increasing."""
    return 0.4 + 1.2 / (1.0 + math.exp(-6.0 * (tau - 0.5)))

# Prediction-kernel horizon (bars); short-term memory
KERNEL_BARS = 2.0

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _events(song: Dict[str, Any]) -> List[Tuple[float, float, Optional[int], Optional[int]]]:
    """(onset, dur, midi|None, chord_root|None) in time order."""
    out = []
    t = 0.0
    for sec in song["sections"]:
        lines = sec["lines"]
        chords = sec.get("chords", [[]] * len(lines))
        for ln, chs in zip(lines, chords):
            # chord coverage
            bounds = []
            a = 0.0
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

def _degree(midi: Optional[int], key: int) -> Optional[float]:
    if midi is None:
        return None
    return ((midi - 60 - key) % 12) / 12.0 * 7.0   # rough scale degree 0..7

def _delta(ev: Tuple, key: int, beats: float) -> float:
    """Scalar distance from home for one event."""
    onset, dur, midi, root = ev
    # pitch distance (nearest home in scale degrees)
    deg = _degree(midi, key)
    dp = 0.0 if deg is None else min(abs(deg % 7), 7 - abs(deg % 7))
    # harmonic distance (fifths from home root 0)
    dh = 0.0 if root is None else min(root % 7, 7 - (root % 7))
    # rhythm: prefer strong-beat onsets (phase 0)
    phase = (onset % beats) / beats
    dr = min(phase, 1.0 - phase) * 2.0   # 0 on beat, 1 at mid-bar
    # stress placeholder (yardstick songs carry no explicit stress stream)
    dw = 0.0
    return (PITCH_WEIGHT * dp + HARM_WEIGHT * dh + RHYTHM_WEIGHT * dr + STRESS_WEIGHT * dw)

def _surprise(history: List[float], current: float) -> float:
    """Simple short-horizon prediction: expect continuation of recent mean."""
    if not history:
        return 0.0
    pred = sum(history[-8:]) / len(history[-8:])   # last ~ kernel
    return abs(current - pred)

# ---------------------------------------------------------------------------
# The measure
# ---------------------------------------------------------------------------

def P(song: Dict[str, Any]) -> float:
    """Return the scalar J for the song. Higher is better."""
    key = song["key"]
    beats = float(song["beats"])
    evs = _events(song)
    if not evs:
        return 0.0

    N = len(evs)
    deltas = [_delta(e, key, beats) for e in evs]

    # Store evolution and accumulators
    S = 0.0
    total_discharged = 0.0
    J = 0.0
    history = []

    for t in range(N):
        tau = t / max(N - 1, 1)
        delta = deltas[t]
        prev_delta = deltas[t - 1] if t > 0 else delta

        # Store update: grow on rise, fade always
        rise = max(0.0, delta - prev_delta)
        fall = max(0.0, prev_delta - delta)
        S = RHO * S + rise

        # Discharge on fall (amount of store released proportional to fall relative to current height)
        discharged = 0.0
        if fall > 1e-9 and (S + fall) > 1e-9:
            frac = min(1.0, fall / (S + fall))
            discharged = frac * S
            S = (1.0 - frac) * S
            total_discharged += discharged

        # Surprise
        sur = _surprise(history, delta)
        history.append(delta)

        # Local alignment reward (simple: prefer low delta and on-beat)
        R = max(0.0, 1.0 - delta) * 0.5

        # Running term
        L = w(tau) * (
            ALPHA * (discharged ** P_POWER)
            - BETA * rise
            - GAMMA * sur
            + ETA * R
        )
        J += L

    # Terminal
    final_delta = deltas[-1]
    Phi = -LAMBDA * final_delta - MU * S + NU * (total_discharged ** P_POWER)
    J += Phi

    return float(J)


# Optional: give-back stand-in (default used by path_test if absent)
def G(song: Dict[str, Any]) -> bool:
    """Minimal floor: at least a few sounding notes and ends near home."""
    evs = [e for e in _events(song) if e[2] is not None]
    if len(evs) < 4:
        return False
    # last chord root near home
    last_root = None
    for sec in reversed(song["sections"]):
        for ch in reversed(sec.get("chords", [])):
            for d, r in reversed(ch):
                if r is not None:
                    last_root = r
                    break
            if last_root is not None:
                break
        if last_root is not None:
            break
    return last_root is None or last_root % 7 <= 1 or last_root % 7 >= 6
