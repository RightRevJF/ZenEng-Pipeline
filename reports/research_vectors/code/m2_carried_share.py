"""M2 (mathematics window): the share of a song a listener can carry away after one hearing.
Model only; no song read. Research vectors, 14 Dec 2026.

A song of length D seconds is cut into slots of one unit length L. Each slot holds one unit type.
CARRY = (1/number of slots) * sum over slots of p(type of that slot), where p(type) is the recall
probability R days later of that type, from M1's model (Pavlik and Anderson 2005) on the type's own onsets.
A type that is recalled can be sung at every one of its returns, so each return counts.
"""
import importlib.util, os, itertools, math
import numpy as np

_here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("m1", os.path.join(_here, "m1_spacing_optimum.py"))
m1 = importlib.util.module_from_spec(_s); _s.loader.exec_module(m1)


def carry(slot_types, L, R_days, P):
    """slot_types: list of type labels, one per slot of length L, in order. Returns CARRY."""
    D = len(slot_types) * L
    on = {}
    for i, t in enumerate(slot_types):
        on.setdefault(t, []).append(i * L)
    p = {t: m1.recall(m1.activation_after(times, D, R_days, P), P) for t, times in on.items()}
    return sum(p[t] for t in slot_types) / len(slot_types), p


def round_robin(S, k):
    """k types interleaved through S slots: A B C A B C ..."""
    return [i % k for i in range(S)]


def blocks(S, k):
    """k types, each in one contiguous block (through-composed sections, each repeating its own unit)."""
    size = [S // k + (1 if j < S % k else 0) for j in range(k)]
    return [j for j in range(k) for _ in range(size[j])]


if __name__ == "__main__":
    L, R = 8.0, 7
    for S in (18, 22, 26):
        for name, P in m1.SETS.items():
            rr = [(k, carry(round_robin(S, k), L, R, P)[0]) for k in range(1, S + 1)]
            bl = [(k, carry(blocks(S, k), L, R, P)[0]) for k in range(1, S + 1)]
            kb = max(rr, key=lambda r: r[1])
            print(f"S {S} slots ({S*L:.0f} s), {name:8s}: interleaved k* {kb[0]:2d} (returns each {S/kb[0]:.1f}) CARRY {kb[1]:.3f}; "
                  f"k=1 {rr[0][1]:.3f}; k=S (nothing returns) {rr[-1][1]:.3f}; blocks best {max(b[1] for b in bl):.3f}")
            if S == 22:
                print("   interleaved, by k:", " ".join(f"{k}:{c:.3f}" for k, c in rr[:12]))
