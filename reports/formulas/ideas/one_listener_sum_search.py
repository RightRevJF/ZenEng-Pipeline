"""one_listener_sum_search.py: a search whose error is added up as it goes (the maintainer's ruling 3 of 27 Dec 10:06).

The page's readings are mostly SUMS over the readings held (Paid, the cut chances, Pending, the load), not the one
cheapest reading.  Branch and bound finds the cheapest reading exactly; it does not give a sum.  For a sum:

  * Two readings with the same store and the same open stretch have the same future, so they are MERGED.  This is exact.
  * When more states are held than the search keeps, the least probable are DROPPED and their chances added to D.
    Everything that could have grown from a dropped state has, at any later note, a summed chance of at most the
    chance it had when dropped (chances of continuations sum to at most one).  So at every later note
            Z_kept  <=  Z_true  <=  Z_kept + D
    and Paid in all, -log2 Z, is known to within log2(1 + D / Z_kept) bits.  The gap is CERTIFIED, not hoped.
  * The search's dropping is ours.  The listener's own giving up under C_hold is separate and is not counted in D.

Here: the page's listener at one level, bare prices (count over N + 1; a new note log2 K and one bit), no signs,
no changes, the bound as ruled (a state whose open unit's new notes cost over C_hold is given up).
Made-up records only.  No song is opened.  This shows the method; it is not the instrument.
"""
import math, random

K = 7
PER = math.log2(K) + 1


def step(states, note, keep, CH):
    """states: {(store as a frozenset of (unit, count), open stretch): chance of the closed part}.  Returns new states,
    their prefix chances, the mass dropped by the search, and the mass given up under the bound."""
    nxt = {}
    for (store_f, u), closed in states.items():
        store = dict(store_f); n = sum(store.values())
        # the open stretch goes on
        key = (store_f, u + (note,))
        nxt[key] = nxt.get(key, 0.0) + closed
        # or it ended before this note (if there is one): it is closed as a unit, and the note opens a new one
        if u:
            pu = store.get(u, 0) / (n + 1) + (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** len(u)
            store[u] = store.get(u, 0) + 1
            key = (frozenset(store.items()), (note,))
            nxt[key] = nxt.get(key, 0.0) + closed * pu
    mass, gone = {}, 0.0
    for (store_f, u), closed in nxt.items():
        store = dict(store_f); n = sum(store.values())
        explained = any(len(s) >= len(u) and s[:len(u)] == u for s in store)
        p_open = sum(c for s, c in store.items() if s[:len(u)] == u) / (n + 1) + (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** (len(u) - 1)
        w = closed * p_open
        if CH is not None and not explained and len(u) * PER > CH:
            gone += w                         # the listener gives this up under the bound
        else:
            mass[(store_f, u)] = w
    dropped = 0.0
    if keep is not None and len(mass) > keep:
        order = sorted(mass, key=mass.get, reverse=True)
        for k in order[keep:]:
            dropped += mass.pop(k)
    return {k: nxt[k] for k in mass}, mass, dropped, gone


def run(tune, keep, CH=17.0):
    states, D, z_prev, paid_lo, most = {(frozenset(), ()): 1.0}, 0.0, 1.0, 0.0, 1
    for note in tune:
        states, mass, dropped, gone = step(states, note, keep, CH)
        D += dropped
        z = sum(mass.values()); most = max(most, len(mass))
    return -math.log2(z), math.log2(1 + D / z), most


def record(rng, plan):
    lines = {}
    out = []
    for name in plan:
        if name not in lines:
            lines[name] = [rng.randrange(K) for _ in range(7)]
        out += lines[name]
    return out


if __name__ == "__main__":
    rng = random.Random(20261227)
    for plan in ("XY", "XX", "XYXY", "ABCDEFGH", "XYXYABXY", "ABACADAE"):
        tune = record(rng, plan)
        print("\nmade-up record %s: %d notes (lines of seven, seven pitch classes), C_hold 17 bits" % (" ".join(plan), len(tune)))
        if len(tune) <= 14:
            exact, gap, most = run(tune, None)
            print("   every state held (%d at most, after merging): Paid in all %.6f bits" % (most, exact))
        for keep in (64, 256, 1024):
            val, gap, most = run(tune, keep)
            print("   keeping %4d states: Paid in all between %.6f and %.6f bits (a certified gap of %.2e)" % (keep, val - gap, val, gap))
