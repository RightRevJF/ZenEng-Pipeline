"""one_state_room.py: a store with room for k units, and what it does to doubt (27 Dec).

THE_ONE_STATE's open problems say "the listener never loses a line it has kept" and "the listener never has to settle a
doubt".  Two readings can be merged, exactly, when they have the same store and the same open stretch
(one_listener_sum_search.py).  On the page the store keeps every unit ever cut, so two readings that differ in one cut
far back never merge, and the states held grow about 1.93 times a note.

Here the store has room for k different units and keeps the k heard last (deep reading's listener without foresight,
"what no listener can keep").  Everything else is the page at one level: bare prices (count over N + 1, N the units
now held; a new note log2 K and one bit), no signs, no changes, the bound on Open as ruled (C_hold 17 bits).

WRITTEN BEFORE THE COUNT.  A new unit is at most L = 4 notes under the bound (4 x 3.81 = 15.2 bits; five would be 19).
A state is the last k units as cut and the open stretch, so there are at most about L^(k+1) of them however long the
tune, and PENDING, the doubt held, is at most (k + 1) x log2 L = 2(k + 1) bits, with no rule for settling doubt at all.
What it costs: a unit that comes back after more than k others is a stranger.

THE COUNT (added after it; the forecast above is left as written).  The forecast FAILS as stated for k of 2 or more.
Room 1 holds: 18 states, 3.85 bits.  Room 2: 168 states and 6.42 bits by 120 notes.  Room 3: 3,762 states and 9.03 bits
by 120 notes, still rising slowly.  The cause: how many times each held unit has been met is part of the state, and I
left it out; and a unit met again stays, so the k units held can reach far back.  What stands: the doubt held rises by
about 2.3 to 2.6 bits for each unit of room and creeps with length, where with no limit the states grow 1.9 times a note.

Made-up records only.  No song is opened.  Not in any instrument.
"""
import math, random

K = 7
PER = math.log2(K) + 1


def step(states, note, room, CH):
    nxt = {}
    for (store, u), closed in states.items():
        key = (store, u + (note,))
        nxt[key] = nxt.get(key, 0.0) + closed
        if u:
            n = sum(c for _, c in store)
            d = dict(store)
            pu = d.get(u, 0) / (n + 1) + (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** len(u)
            new = tuple(x for x in store if x[0] != u) + ((u, d.get(u, 0) + 1),)
            if room is not None and len(new) > room:
                new = new[-room:]
            key = (new, (note,))
            nxt[key] = nxt.get(key, 0.0) + closed * pu
    mass, out = {}, {}
    for (store, u), closed in nxt.items():
        n = sum(c for _, c in store)
        explained = any(len(s) >= len(u) and s[:len(u)] == u for s, _ in store)
        p_open = sum(c for s, c in store if s[:len(u)] == u) / (n + 1) + (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** (len(u) - 1)
        if CH is not None and not explained and len(u) * PER > CH:
            continue
        mass[(store, u)] = closed * p_open
        out[(store, u)] = closed
    return out, mass


def run(tune, room, CH=17.0):
    states, most, worst_h, z = {((), ()): 1.0}, 1, 0.0, 1.0
    for note in tune:
        states, mass = step(states, note, room, CH)
        z = sum(mass.values())
        most = max(most, len(mass))
        worst_h = max(worst_h, -sum((w / z) * math.log2(w / z) for w in mass.values() if w > 0))
    return -math.log2(z), most, worst_h


def record(rng, plan, n=4):
    lines, out = {}, []
    for name in plan:
        if name not in lines:
            lines[name] = [rng.randrange(K) for _ in range(n)]
        out += lines[name]
    return out


if __name__ == "__main__":
    rng = random.Random(20261227)
    fresh = [rng.randrange(K) for _ in range(40)]
    rng2 = random.Random(7)
    fresh += [rng2.randrange(K) for _ in range(80)]
    print("States held after merging, and the most doubt held (PENDING, bits), on a made-up record in which nothing is planned to return:")
    print("   notes   " + "".join("%16s" % ("room %d" % k) for k in (1, 2, 3, 4)) + "%10s" % "no limit")
    for n in (8, 16, 24, 40, 80, 120):
        row = "   %5d   " % n
        for k in (1, 2, 3, 4):
            if k == 4 and n > 24:
                row += "%16s" % "-"
            else:
                r = run(fresh[:n], k)
                row += "%9d %6.2f" % (r[1], r[2])
        row += "%10s" % (run(fresh[:n], None)[1] if n <= 16 else "-")
        print(row)
    print("   forecast, written first: at most about 4^(k+1) states = 16, 64, 256, 1024; PENDING at most 2(k + 1) = 4, 6, 8, 10 bits")
    print("\nPaid in all (bits) on made-up records of four-note lines:")
    plans = ("XX", "XYX", "XYZX", "XYZWX", "XYXYXY", "XYZWXYZW")
    rng = random.Random(20261228)
    print("   %-10s" % "record" + "".join("%9s" % ("room %d" % k) for k in (1, 2, 3, 4, 6)) + "%10s" % "no limit")
    for plan in plans:
        tune = record(rng, plan)
        row = "   %-10s" % plan
        for k in (1, 2, 3, 4, 6):
            row += "%9.2f" % run(tune, k)[0]
        row += "%10s" % ("%.2f" % run(tune, None)[0] if len(tune) <= 16 else "-")
        print(row)
