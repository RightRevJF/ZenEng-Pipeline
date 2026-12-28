"""Research vectors, 27 Dec: the fifth named object as formulas' PROPOSAL_doubt_bounded.md (12:48) words it, built on
the nest-joined instrument with the sequential price (nest_sequential.py) and the learned signs. BUILT ONLY: nothing
here is to be read on a forecast row until the maintainer admits the object and formulas settles the four choices
posted 13:0x ET; until then the four choices are switches with research vectors' defaults:
  QUEUE   "per reading"  (each reading its own queue of cut, not yet stored, notes)
  WEIGHT  "own"          (a queued note weighs the rise in its own reading's price at that note)
  DRAIN   "note"         (the pipe drains note by note, oldest first, a part of a note carried over)
  DRY     "queues"       (an end is heard after a note when no held reading has anything queued, having had some)
  SETTLE  "likeliest"    (the gap after note i is settled when note i+1 is wholly put away in the likeliest reading)
The tank: max over readings of (Open + queued bits) + log2 N <= C. Full: the least probable merged state is given up;
if one is left and still over, its open notes are cut off as a figure (forced, counted). The pipe as a switch
(PIPE False: no queue, no settling, no ends; the object is then 'log2 N alone', the control, and equals
doubt_bounded_listener exactly: checked in tank_check.py)."""
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    import one_listener_instrument_nest as N
    from doubt_bounded_listener import store_of, sign_counts, seq_cost
C, c_rate = 17.0, 10.0
def listen(notes, sec_per_beat=0.3, pipe=True, C=C, c=c_rate, lookback=False, max_stretch=8):
    sym, sg, ncl, nk = M.features_open(notes); cls = [cc for cc, k in sym]; K = max(2, ncl); n = len(cls)
    secs = [(d + r) * sec_per_beat for d, cents, r in notes]
    # a reading: (gaps, cost, queue [(note, bits left)], notebits [bits of each note under it], put-away-upto)
    held = [((), 0.0, (), ())]; most, forced, ends, settled = 1, 0, [], {}
    had_queue = False
    for t in range(1, n + 1):
        cand = []
        for g, b0, q, nb in held:
            for x in (0, 1, 2):
                g2 = g + (x,)
                if any(i in settled and g2[i] != settled[i] for i in range(len(g2))): continue
                b = seq_cost(cls[:t], sg[:t], g2, K); nb2 = nb + (b - b0,)
                q2 = q
                if pipe and x:   # the figure just closed is cut: its notes go to the queue, oldest first
                    a = max([i for i in range(t - 1) if g2[i]], default=-1) + 1
                    q2 = q + tuple((i, nb2[i]) for i in range(a, t))
                cand.append((g2, b, q2, nb2))
        states = {}
        for g, b, q, nb in cand:
            lines, line, u = N.split(cls[:t], g)
            key = (store_of(lines, K), sign_counts(sg[:t], g), tuple(line), u, tuple((i, round(r, 9)) for i, r in q))
            states.setdefault(key, []).append((g, b, q, nb))
        groups = sorted(((-math.log2(sum(2 ** -(w[1] - min(x[1] for x in v)) for w in v)) + min(x[1] for x in v), v) for v in states.values()), key=lambda z: z[0])
        _ld = {}
        def ld(w):   # cached per note: the same value, computed once per reading (speed only)
            k = (w[0], w[2])
            if k not in _ld: _ld[k] = N.open_bits(cls[:t], w[0], K) + (sum(r for i, r in w[2]) if pipe else 0.0)
            return _ld[k]
        # the ruled Open bound first (as in doubt_bounded_listener), then the tank
        g2 = [(cc, [w for w in v if N.open_bits(cls[:t], w[0], K) <= C]) for cc, v in groups]; g2 = [z for z in g2 if z[1]]
        if g2: groups = g2
        else:   # every reading's Open is over 17: one state is kept and its open notes are cut off as a figure (forced)
            forced += 1; v2 = []
            for g, b, q, nb in groups[0][1]:
                if g[-1] == 0:
                    g = g[:-1] + (1,); b = seq_cost(cls[:t], sg[:t], g, K)
                    if pipe:
                        a = max([i for i in range(t - 1) if g[i]], default=-1) + 1; q = q + tuple((i, nb[i]) for i in range(a, t))
                v2.append((g, b, q, nb))
            groups = [(groups[0][0], v2)]
        def load(gs): return max(ld(w) for cc, v in gs for w in v) + math.log2(len(gs))
        # least probable first: pop from the end until under; the max load of the first k groups is a running max (speed only)
        if len(groups) > 1 and load(groups) > C:
            pm, run = [], -1e300
            for cc, v in groups: run = max(run, max(ld(w) for w in v)); pm.append(run)
            k = len(groups)
            while k > 1 and pm[k - 1] + math.log2(k) > C: k -= 1
            groups = groups[:k]
        if len(groups) == 1 and pipe and load(groups) > C:
            forced += 1   # cut the open notes off as a figure, in every reading of the last state
            v2 = []
            for g, b, q, nb in groups[0][1]:
                if g[-1] == 0:
                    g = g[:-1] + (1,); a = max([i for i in range(t - 1) if g[i]], default=-1) + 1
                    q = q + tuple((i, nb[i]) for i in range(a, t)); b = seq_cost(cls[:t], sg[:t], g, K)
                v2.append((g, b, q, nb))
            groups = [(groups[0][0], v2)]
        most = max(most, len(groups)); held = [w for cc, v in groups for w in v]
        if pipe:   # the pipe drains for the seconds until the next note
            room = c * secs[t - 1]; h2 = []
            for g, b, q, nb in held:
                r, q2 = room, []
                for i, bits in q:
                    if r >= bits: r -= bits
                    else: q2.append((i, bits - r)); r = 0.0
                h2.append((g, b, tuple(q2), nb))
            held = h2
            if any(q for g, b, q, nb in held): had_queue = True
            elif had_queue:
                ends.append(t - 1); had_queue = False
                if lookback:   # LOOK BACK AT THE END (deep reading 15:46; IDEA_garden_paths_known.md): NOT in the admitted
                    # object; a named change for after the reading. The stretch just closed (from the last end heard to
                    # now) is re-decided whole: every labelling of its gaps, the rest of each reading kept, priced again.
                    a0 = (ends[-2] + 1) if len(ends) > 1 else 0; S = list(range(a0, t - 1))
                    if 0 < len(S) <= max_stretch:
                        import itertools
                        h2 = []
                        for g, b, q, nb in held:
                            bestb, bestg = b, g
                            for lab in itertools.product((0, 1, 2), repeat=len(S)):
                                gg = list(g)
                                for i, x in zip(S, lab): gg[i] = x
                                gg = tuple(gg); bb = seq_cost(cls[:t], sg[:t], gg, K)
                                if bb < bestb - 1e-12: bestb, bestg = bb, gg
                            h2.append((bestg, bestb, q, nb))
                        held = h2
                        for i in S: settled.pop(i, None)
                        for i in S: settled[i] = min(held, key=lambda w: w[1])[0][i]
                        held = [w for w in held if all(w[0][i] == settled[i] for i in S)] or held[:1]
            best = min(held, key=lambda w: w[1]); stored_upto = min([i for i, r in best[2]], default=None)
            # the last note wholly put away in the likeliest reading: before its first queued note, or (queue empty) its last
            # cut note; notes after its last cut are open, neither cut nor queued, so not put away (test songs 13:45)
            lastcut = max([i for i, x in enumerate(best[0]) if x], default=-1)
            done = (stored_upto - 1) if stored_upto is not None else lastcut
            # notes 0..done are wholly put away in the likeliest reading: the gaps before them are settled
            for i in range(0, done):
                if i not in settled:
                    mass = {}
                    for g, b, q, nb in held: mass[g[i]] = mass.get(g[i], 0) + 2 ** -(b - best[1])
                    settled[i] = max(mass, key=lambda x: mass[x]); held = [w for w in held if w[0][i] == settled[i]]
    fin = min((N.cost(cls, sg, g, K, final=True), g) for g, b, q, nb in held)
    b, g = fin
    return dict(lines=[i for i, x in enumerate(g[:-1]) if x == 2] + [n - 1], figs=[i for i, x in enumerate(g[:-1]) if x == 1],
                bits=b, most=most, forced=forced, ends=ends, settled=len(settled))
def band(notes, sec_per_beat=0.3, c=c_rate):
    """Maintainer 13:04, point 5: both sides of the band for a record, from its own notes: c x a short (plain) note's
    seconds, the median price of a new note (the rise in price at each note of the likeliest pipe-off reading where
    that note is unexplained by the store), and c x a long note's seconds."""
    sym, sg, ncl, nk = M.features_open(notes); cls = [cc for cc, k in sym]; K = max(2, ncl)
    durs = sorted(set((d + r) for d, cents, r in notes)); short, long_ = durs[0] * sec_per_beat, durs[-1] * sec_per_beat
    res = listen(notes, sec_per_beat, pipe=False); g = [0] * len(cls)
    for i in res["figs"]: g[i] = 1
    for i in res["lines"]: g[i] = 2
    g = tuple(g); incs = []
    for t in range(1, len(cls) + 1):
        if N.open_bits(cls[:t], g[:t - 1] + (0,), K) > 0:
            incs.append(seq_cost(cls[:t], sg[:t], g[:t], K) - seq_cost(cls[:t - 1], sg[:t - 1], g[:t - 1], K))
    incs.sort(); med = incs[len(incs) // 2] if incs else float("nan")
    return dict(low=c * short, new_note=med, high=c * long_, inside=(c * short < med < c * long_), x=c * short / med,
                short_beats=durs[0])
def second_tempo(notes, c=c_rate):
    """Maintainer 15:07, point 2 (deep reading's rule, 14:44): the seconds a beat at which x = c x a plain note's seconds /
    the record's own median price of a new note = 0.85. The median price does not depend on the tempo (pipe off)."""
    b = band(notes, 0.3, c); return 0.85 * b["new_note"] / c / b["short_beats"]
def read(notes, sec_per_beat=0.3):
    """The fifth object read both ways (formulas' section 4, maintainer 13:04 point 2), with the band and x
    (maintainer 15:07: every result prints x for its record beside it)."""
    return dict(pipe_on=listen(notes, sec_per_beat, pipe=True), pipe_off=listen(notes, sec_per_beat, pipe=False), band=band(notes, sec_per_beat), sec_per_beat=sec_per_beat)
def read_both_tempos(notes):
    """The first reading at 0.3 s a beat (reported whatever it shows), then the second tempo by deep reading's rule."""
    return dict(first=read(notes, 0.3), second=read(notes, second_tempo(notes)))
