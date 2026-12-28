"""one_state_fact_or_fault.py: is the garden path a fault or a fact about listening?  (ledger F3; 28 Dec)

THE STATEMENT (standard arithmetic of chances; the use is ours).  Let tunes come from a source P.  A listener keeps a
state M (whatever it retains), and foretells each note from M alone, with chances q.  The listener with all the room it
needs foretells with P itself.  Then, on average over the source, what the small listener pays beyond the full one is

    E[ V_small - V_full ]   =   FACT  +  FAULT                                both at or above nothing

    FACT   = sum over notes of  I( the next note ; the past | M )             what the past held about the next note
                                                                               that is no longer in M.  No listener that
                                                                               retains only M can do better, however clever.
    FAULT  = sum over notes of  E[ KL( P(next | M)  ||  q(next | M) ) ]       what is still in M and the listener does
                                                                               not use.  A better use of the same M
                                                                               removes it, with no more room.

Every mend that adds no room can win back FAULT at most.  FACT is the part that is "a fact about listening" for that M.

THE COUNT.  The source is the shared listener's own chance at one level with bare prices (a unit is new, or met again by
its count), three pitch classes, tunes of eight notes: all 6,561 tunes, each at its exact chance.  Small listeners:
  one reading   holds the single likeliest reading and every unit it ever cut       (the page's store: nothing is lost)
  two readings  the same, two readings
  room 2, room 1   one reading, and a store with room for only the 2 or 1 units heard last
Checks that could fail: the source's chances sum to one; FACT + FAULT equals the whole, for each listener.

WRITTEN BEFORE THE COUNT.  For the listeners that lose no unit, FAULT is over four fifths of the whole: they still hold
nearly all the notes, cut one way, and what they lack is other ways of cutting them.  With the store given less room,
FACT is larger than with the full store.  No song is opened.
"""
import math, itertools

K = 3
PER = math.log2(K) + 1
N_NOTES = 8
CH = 17.0


def p_unit(store, u):
    n = sum(c for _, c in store)
    return dict(store).get(u, 0) / (n + 1) + (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** len(u)


def p_open(store, u):
    n = sum(c for _, c in store)
    return sum(c for s, c in store if s[:len(u)] == u) / (n + 1) + (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** (len(u) - 1)


def extend(states, note, room):
    nxt = {}
    for (store, u), w in states.items():
        key = (store, u + (note,))
        nxt[key] = nxt.get(key, 0.0) + w
        if u:
            pu = p_unit(store, u)
            c = dict(store).get(u, 0)
            new = tuple(x for x in store if x[0] != u) + ((u, c + 1),)
            if room is not None and len(new) > room:
                new = new[-room:]
            key = (new, (note,))
            nxt[key] = nxt.get(key, 0.0) + w * pu
    return nxt


def masses(states):
    return {k: w * p_open(k[0], k[1]) for k, w in states.items()}


def prune(states, m, keep):
    ok = []
    for (store, u) in states:
        explained = any(len(s) >= len(u) and s[:len(u)] == u for s, _ in store)
        if not explained and len(u) * PER > CH:
            continue
        ok.append((store, u))
    ok.sort(key=lambda k: m[k], reverse=True)
    return {k: states[k] for k in ok[:keep]}


def sig(states, m):
    z = sum(m[k] for k in states)
    return tuple(sorted((k, round(m[k] / z, 9)) for k in states))


def kl(p, q):
    return sum(a * math.log2(a / b) for a, b in zip(p, q) if a > 0)


def run(keep, room):
    """Walk every prefix.  Returns (whole, fact, fault, how many different states the listener was ever in, sum of chances)."""
    start = {((), ()): 1.0}
    level = [((), start, start, 1.0, 1.0)]          # prefix, full states, small states, P(prefix), small held mass
    whole = fact = fault = 0.0
    seen, total = set(), 0.0
    for t in range(N_NOTES):
        by_sig, nxt_level = {}, []
        for prefix, full, small, P, held in level:
            s = sig(small, masses(small)) if prefix else ()
            seen.add(s)
            kids, p_next, q_next = [], [], []
            for a in range(K):
                f2 = extend(full, a, None)
                P2 = sum(masses(f2).values())
                pre = extend(small, a, room)
                m_pre = masses(pre)
                tot = sum(m_pre.values())
                kept = prune(pre, m_pre, keep)
                kids.append((prefix + (a,), f2, kept, P2, sum(m_pre[k] for k in kept)))
                p_next.append(P2 / P); q_next.append(tot / held)
            assert abs(sum(p_next) - 1) < 1e-9 and abs(sum(q_next) - 1) < 1e-9
            whole += P * kl(p_next, q_next)
            e = by_sig.setdefault(s, [0.0, [0.0] * K, q_next])
            e[0] += P
            for a in range(K):
                e[1][a] += P * p_next[a]
            by_sig[s] = e
            nxt_level.append((kids, s, p_next, P))
        for kids, s, p_next, P in nxt_level:
            tot_s, joint, q = by_sig[s]
            cond = [x / tot_s for x in joint]
            fact += P * kl(p_next, cond)
        for s, (tot_s, joint, q) in by_sig.items():
            fault += tot_s * kl([x / tot_s for x in joint], q)
        level = [kid for kids, _, _, _ in nxt_level for kid in kids]
    total = sum(P for _, _, _, P, _ in level)
    return whole, fact, fault, len(seen), total


if __name__ == "__main__":
    print("Every tune of %d notes on %d pitch classes, each at the source's exact chance.  Bits a tune, on average.\n" % (N_NOTES, K))
    print("   %-28s %8s %8s %8s %12s %10s" % ("the small listener", "whole", "FACT", "FAULT", "FAULT share", "its states"))
    for name, keep, room in (("one reading", 1, None), ("two readings", 2, None), ("eight readings", 8, None),
                             ("one reading, room 2", 1, 2), ("one reading, room 1", 1, 1)):
        whole, fact, fault, n_states, total = run(keep, room)
        assert abs(total - 1) < 1e-9, total
        assert abs(whole - (fact + fault)) < 1e-9, (whole, fact, fault)
        print("   %-28s %8.4f %8.4f %8.4f %11.0f%% %10d" % (name, whole, fact, fault, 100 * fault / whole if whole else 0, n_states))
    print("\n   the source's chances sum to one and FACT + FAULT is the whole, for every listener (asserted)")
