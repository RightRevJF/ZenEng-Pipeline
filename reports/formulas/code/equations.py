"""EQUATIONS.md as code, second form: the one quantity Q, and the solver that writes by it (formulas window, 17 Dec 2026).
For the path yardstick: python3 path_test.py --measure <this file>   (it defines P = Q). Made-up songs only.
The first form is kept as equations_v1.py with its yardstick reading; what changed and why is in EQUATIONS.md part 2.

THE PATH.  X(t) = the song's distance from its own home at each sounding note, on four ladders, in whole steps:
  harmony, between, tune, bar (MOTION's four, motion_path.ladders).
  A FIFTH LADDER, "heard", WAS TRIED AND IS WITHDRAWN (17 Dec 18:55; HEARD = 0 switches it off; set 3.0 to read as before).
  It failed three of its own checks, each with its expectation written first: one section sung four times read highest
  of all orders of four (equations_form2); Q did not prefer a change made in every copy to the same change in one
  (equations_copies, 0.38); Q did not want the home line to be the heard one (equations_refrain). And under the clone
  test it held no copy (form 0.00). Its yardstick reading is kept as equations_heard_path_test_output.txt. What it was:
  heard ... how far memory has let go of the line the note stands in: HEARD x (1 - what is still held of it), not below 0;
            held = the sum, over the earlier sections, of (the best agreement with a line of that section) x k(g),
            g = how many sections back (0 = this section), k the same memory as everywhere, (g + 1)^(-1/2);
            agreement = the share of the line's time on which the earlier line, laid on it from its start, has the
            same scale degree (half) and the same chord (half).
            (First form, 17 Dec 18:30: one earlier hearing, however long ago, made a line wholly heard. With it the
            best order of sections was one long journey of new matter, and my expectation of refrains failed;
            equations_form_output.txt keeps that reading. Memory that holds for ever was the fault, not the reading.)
THE SCALES are the song's own parts: the note in its bar, the bar in its line, the line in its section, the section in
  the song. At each scale Z = (the unit's mean X) - (the mean of the unit that holds it), where that is above zero:
  HOME AT EACH SCALE IS WHERE THE LARGER JOURNEY STANDS.
THE ACCOUNT at each scale (one store, conserved): while Z is away the store takes it in; what it holds fades as memory
  fades, k(n) = (n + 1)^(-1/2), n counted in that scale's own units (a finished unit is held as one thing); a fall is
  one homecoming however many steps it takes, and pays out the share (1 - Z2/Z1) of the store.
  worth of a return = (what it paid)^p.
THE QUANTITY:   Q = (W / T) / (C / T)^(p/2),
  W = sum over scales of (the length of that scale's unit) x (the worth of its returns),
  C = sum over scales AND STREAMS of the integral of Z^2 over time,      T = the song's sounding length.
  One thing: the worth of the song's homecomings for the effort of its goings away, a beat.
THE STREAMS APART (17 Dec 19:10). Until then C was the square of the SUM of the ladders, and a one-note chant whose
  rhythm alone made the journeys read 0.875, above random songs with tunes and chords (equations_chant.py: my own
  counterexample). Now each ladder is a stream: Z is taken stream by stream, the store takes in their sum, and the
  effort adds their squares. For a given effort the store is then greatest when every stream stands equally far
  ((sum of Z)^2 <= L x sum of Z^2), so a song alive in one stream alone reads low. The readings of the sum form are
  kept as equations_sum_*.txt.
WHAT I EXPECT of the yardstick on the streams-apart form, written before its run: T1 to T6 read differently, T5
  (harmony all home) and T4 (harmony re-chosen) the most; T7, T8 exact; T9 met; T10 fails, but nearer 0.6 than a coin
  on "chord" (flattening or re-dealing a stream now costs); T11 three or four marks of five, form failing near 0.
  READ (19:17): T1 to T6 0.38, 0.37, 0.59, 1.07, 1.06, 0.48; T7, T8 exact; T9 met (R^2 0.107); T10 0.58 (chord 0.52:
  I was wrong about chord); T11 three marks of five (form 0.00; the ten best ends 0.254 apart where 0.267 is asked).
WHAT I EXPECT of the path yardstick on this form, written before its run (the first form read: T1 to T6 0.48, 0.48,
  0.62, 0.70, 0.59, 0.34 of the spread; T7, T8 exact; T9 met; T10 0.46, failed; T11 four marks of five, form 0.03):
  T1 to T6 read differently again; T2 (lines shuffled) larger than before, since a line's place now matters to what is heard.
  T7, T8 exact.   T9 met, but with more of P owed to returns than before (R^2 above 0.05), since heard matter now counts.
  T10 fails near a coin, as before and for the same reason (made-up songs stand at no top of anything).
  T11: four marks of five. Form still fails, but less badly than 0.03 (above 0.2): the heard ladder gives a climb a
  reason to keep some copies, not all of them.
WHAT I EXPECT of the path yardstick with the heard ladder withdrawn, written before its run:
  T1 to T6 read differently (near the first form's, 0.3 to 0.7 of the spread).   T7, T8 exact.
  T9 met, with R^2 on the count of returns back near 0.05.   T10 fails near a coin.
  T11 four marks of five; form fails near 0 (nothing in Q holds a copy; in this set repetition is a limit).
CONSTANTS: P_WORTH (1 < p < 2 is derived; the value is tied to the count of units to a journey, part 5; 1.3 here);
  the memory's exponent 0.5 and one-unit offset (borrowed).
"""
import math, random
import numpy as np
from motion_path import ladders, FIFTHS, SCALE, _degree

P_WORTH = 1.3
SEEN = 2.0           # s: how much a return seen coming adds, at most (version 2; 1 to 3 give the same shapes)
SPAN_SEC = 4.0       # H: how far ahead a return can be enjoyed, in seconds (borrowed: the felt present, 2 to 8 s)
TEMPO = 120.0        # beats a minute, where a song does not say
CLOCK = 0            # 1: one clock and one span (version 4, on trial; equations_clock.py switches it on): memory fades
                     #    in real time, k(t) = (t/H + 1)^(-1/2), at every scale, and a return's worth is not multiplied
                     #    by its unit's length. 0: versions 1 to 3 (memory counted in each scale's own units).
PAIRS = 0            # 1 (a candidate change to the OBJECT, 18 Dec 23:45): rungs in twos between the line and the section.
                     #    Inside each section the lines are taken in pairs, the pairs in pairs, and so on up to the section;
                     #    each is a scale like any other. 0: note, bar, line, section, as frozen.
TREND = 0            # 1 (a candidate, 18 Dec 21:50): a fall goes on through a step back up. It ends only when a step back
                     #    reaches the height of the one before it, or the next low fails to go under the last low
                     #    (lower highs and lower lows are one coming-down). The whole fall is ONE return, paid at its
                     #    lowest point. 0: a fall is Z only coming down, as frozen.
LEVELS_BUG = 0       # 1: the solver's section levels as they were wrongly sized from version 4 until 18 Dec 16:20.
READ_MODE = 0        # 3 (a candidate, 18 Dec 16:20): Q is read under both modes and the LOWER reading counts; any label is
                     #    ignored. 1 and 2 (dropped): the mode read from the notes by a rule (the third; the whole scale).
                     #    Rule 1 follows: A song is
                     #    minor if it dwells longer on the minor third above home than on the major third; any label
                     #    the song carries is ignored. 0: the mode is as the song says (none: major).
NO_BAR = 0           # 1 (a candidate change to the OBJECT, 18 Dec): the bar stream is left out of the path. A note's
                     #    place in the bar is not a place the song dwells in; the bar stays as a UNIT (the bar scale).
BAR_EVENTS = 0       # 1 (a candidate change to the OBJECT, 18 Dec): in the bar stream a note's place in the bar is an
                     #    event at its onset. It stands away for one pulse of the grid it began on (a beat, or the
                     #    fraction of a beat it began on), not for its whole length; then it rests at 0. 0: as frozen.
HOME = 0             # 1 (a candidate, 18 Dec): home is known only as far as it has been heard. A return's store is
                     #    scaled by c = the share of the remembered past spent at home at that scale, weighted by the same
                     #    memory as the store. 0: the joined module as frozen at 7c6fc5e2.
PULL = None          # a hook for a candidate of research vectors' (18 Dec, their engine_shapes/PULL.md): a function
                     #    (song, ladders) -> one value in 0..1 for each sounding note: how strongly that note was pulled
                     #    toward by what came just before it. A landing is then also seen coming by its pull; the greater of
                     #    the cues counts, and there is no new weight. None: the joined module as frozen at 7c6fc5e2.
COLLECT = 0          # 1 (a candidate, 18 Dec): a return is collected on the one clock. What a fall pays is scaled by
                     #    1 - exp(-(the time the landing is held before the path next rises)/H). 0: as frozen at 7c6fc5e2.
EITHER = 0           # 1 (a candidate, research vectors' derivation of 18 Dec 04:42): the two cues by which a return is seen
                     #    coming, its pace and its being known, join as "one or the other": A = 1 - (1 - pace)(1 - known),
                     #    in place of the greater of the two. 0: the joined module as frozen at 7c6fc5e2.
LISTENER = None      # the join: a function (song, ladders) -> how well each sounding note's unit is held, 0 to 1,
                     #    read by research vectors' listener (equations_join.py sets it). None: my own reading (lines).
KNOWN = 0            # 1: a return is also seen coming when the stretch has been heard before (version 3, on trial;
                     #    equations_known.py switches it on). 0: version 2 exactly.
HEARD = 0.0          # the heard ladder is WITHDRAWN (it was 3.0); see the note at the top
RHO = 4


def away_for(p):
    """the best number of units away before a return (Derivation 3): x / ((1 + x) ln(1 + x)) = (2 - p) / p"""
    lo, hi = 1e-6, 1e9
    f = lambda x: x / ((1 + x) * math.log(1 + x)) - (2 - p) / p
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo


# ------------------------------------------------------------------ the account
def account(Z, dur=None, p=None, real=None, H=None, s=None, phi=None, pull=None, home=None):
    """-> (worth, cost): worth = sum over falls of (store paid)^p x (1 + s A); cost = sum of Z^2 x length. Z >= 0.
    dur: each unit's length in the scale's own count (memory counts in these). real: its length in beats (real time).
    A (version 2): for how long the return was seen coming. At each unit of the fall before the landing the listener
    carries the last step forward (at this pace home is t_go off) and enjoys the return ahead by exp(-t_go/H) for as
    long as the unit lasts; A is never more than 1 - exp(-(the fall's length)/H). A drop at once has A = 0.
    With s = 0 or H not given this is version 1's account exactly."""
    p = P_WORTH if p is None else p
    s = SEEN if s is None else s
    Z = np.asarray(Z, dtype=float)
    n = len(Z)
    dur = np.ones(n) if dur is None else np.asarray(dur, dtype=float)
    real = dur if real is None else np.asarray(real, dtype=float)
    cost = float((Z * Z * dur).sum())
    if n < 2 or cost <= 0:
        return 0.0, cost
    on = np.concatenate([[0.0], np.cumsum(dur)[:-1]])
    end = on + dur
    ron = np.concatenate([[0.0], np.cumsum(real)[:-1]])
    rend = ron + real
    kept = np.zeros(n); kept[0] = 1.0
    worth, j = 0.0, 1
    while j < n:
        if Z[j] < Z[j - 1] - 1e-12:
            top, e = j - 1, j
            while e + 1 < n and Z[e + 1] < Z[e] - 1e-12:
                e += 1
            if TREND:
                hi_prev = Z[top]
                while True:
                    h = e
                    while h + 1 < n and Z[h + 1] > Z[h] + 1e-12:          # the step back up
                        h += 1
                    if h == e or Z[h] >= hi_prev - 1e-12:                 # none, or as high as the last high: the fall has ended
                        break
                    lo = h
                    while lo + 1 < n and Z[lo + 1] < Z[lo] - 1e-12:       # and down again
                        lo += 1
                    if lo == h or Z[lo] >= Z[e] - 1e-12:                  # it does not go under the last low: ended
                        break
                    hi_prev, e = Z[h], lo
            kept[j:e] = 1.0
            r = on[e]
            if CLOCK and H:
                wk = 2.0 * H * (np.sqrt((ron[e] - ron[:e]) / H + 1.0) - np.sqrt((ron[e] - rend[:e]) / H + 1.0))
            else:
                wk = 2.0 * (np.sqrt(r - on[:e] + 1.0) - np.sqrt(r - end[:e] + 1.0))
            held = float((Z[:e] * wk * kept[:e]).sum())
            share = 1.0 - Z[e] / Z[top]
            seen = 0.0
            if s and H and e - top > 1:
                for i in range(top + 1, e):
                    if Z[i - 1] - Z[i] > 1e-12:
                        togo = real[i] * (Z[i] - Z[e]) / (Z[i - 1] - Z[i])
                    else:                                             # (TREND) after a step back: the pace of the fall so far
                        gone = Z[top] - Z[i]
                        if gone <= 1e-12:
                            continue
                        togo = float(rend[i] - ron[top + 1]) * (Z[i] - Z[e]) / gone
                    seen += math.exp(-max(togo - real[i], 0.0) / H) * (1.0 - math.exp(-real[i] / H))
                seen = min(seen, 1.0 - math.exp(-float(real[top + 1:e].sum()) / H))
            if s and H and phi is not None:
                # version 3: the stretch from the top to the landing is matter the listener holds (phi, 0 to 1): he
                # knows from the top's first moment when home comes, however sudden the drop
                known = float(np.mean(phi[top:e + 1])) * (1.0 - math.exp(-float(real[top:e].sum()) / H))
                seen = 1.0 - (1.0 - seen) * (1.0 - known) if EITHER else max(seen, known)
            if s and pull is not None:
                seen = max(seen, float(pull[e]))                  # the landing unit's first note, as it was approached
            got = 1.0
            if HOME and home is not None:
                got = float((home[:e] * wk).sum() / wk.sum()) if wk.sum() > 0 else 0.0
            if COLLECT and H:
                m = e + 1
                while m < n and Z[m] <= Z[m - 1] + 1e-12:
                    m += 1
                got = 1.0 - math.exp(-float((ron[m] if m < n else rend[n - 1]) - ron[e]) / H)
            worth += (held * share * got) ** p * (1.0 + s * seen)
            kept[:e] *= (1.0 - share)
            kept[e] = 1.0
            j = e + 1
        else:
            kept[j] = 1.0
            j += 1
    return worth, cost


def _unit_means(on, dur, X, bounds):
    """mean of the step function X over each [bounds[i], bounds[i+1])"""
    nb = len(bounds) - 1
    acc = np.zeros(nb)
    i = 0
    for a, d, x in zip(on, dur, X):
        e = a + d
        while i < nb - 1 and bounds[i + 1] <= a + 1e-12:
            i += 1
        k = i
        while a < e - 1e-12 and k < nb:
            step = min(e, bounds[k + 1]) - a
            if step > 0:
                acc[k] += x * step
            a += max(step, 0.0)
            k += 1
    width = np.diff(bounds)
    return acc / np.where(width > 0, width, 1.0)


def _parent(mid, bounds):
    return np.clip(np.searchsorted(bounds, mid, side="right") - 1, 0, len(bounds) - 2)


def core(on, dur, X, scales, p=None, detail=False, H=None, phi=None, pull=None):
    """on, dur: the path's steps. X: one column for each STREAM (or a plain vector: one stream).
    scales: [(name, bounds), ...] from the smallest unit above the note upward.
    At each scale and in each stream, Z = (the unit's mean) - (the mean of the unit that holds it), where above zero.
    THE STORE takes in the SUM of the streams' Z (the listener holds one sense of how far from home the song stands).
    THE EFFORT is counted stream by stream: the squares add over the streams (each stream is its own load)."""
    p = P_WORTH if p is None else p
    on, dur, X = np.asarray(on, float), np.asarray(dur, float), np.asarray(X, float)
    if X.ndim == 1:
        X = X[:, None]
    T = float(dur.sum())
    if T <= 0 or len(X) < 3:
        return (0.0, {}) if detail else 0.0
    L = X.shape[1]
    song_mean = (X * dur[:, None]).sum(0) / T
    means = [np.stack([_unit_means(on, dur, X[:, l], b) for l in range(L)], 1) for _, b in scales]
    W = C = 0.0
    parts = {}
    par = means[0][_parent(on + dur / 2, scales[0][1])] if scales else np.tile(song_mean, (len(X), 1))
    Z = np.clip(X - par, 0, None)                                 # the notes, in the smallest unit
    w, _ = account(Z.sum(1), dur, p, real=dur, H=H, phi=phi, pull=pull, home=(Z <= 1e-12).mean(1))
    c = float(((Z * Z).sum(1) * dur).sum())
    W += w; C += c; parts["note"] = (w, c, 1.0)
    for i, (name, b) in enumerate(scales):
        mid = (b[:-1] + b[1:]) / 2
        par = means[i + 1][_parent(mid, scales[i + 1][1])] if i + 1 < len(scales) else np.tile(song_mean, (len(mid), 1))
        Z = np.clip(means[i] - par, 0, None)
        width = np.diff(b)
        u = float(width.mean())
        w, _ = account(Z.sum(1), None, p, real=width, H=H, home=(Z <= 1e-12).mean(1), phi=None if phi is None else _unit_means(on, dur, phi, b),
                       pull=None if pull is None else np.asarray(pull, float)[np.clip(np.searchsorted(on, b[:-1] - 1e-9), 0, len(on) - 1)])
        c = float(((Z * Z).sum(1) * width).sum())
        uw = w if CLOCK else u * w
        W += uw; C += c; parts[name] = (uw, c, u)
    q = (W / T) / (C / T) ** (p / 2) if C > 0 else 0.0
    return (q, parts) if detail else q


# ------------------------------------------------------------------ the song's path and parts
def _agree(a, b):
    """the share of line a's time on which line b, laid on it from the start, has the same degree (half) and chord (half)"""
    tot = sum(d for _, d, _, _ in a)
    if tot <= 0:
        return 0.0
    got = 0.0
    for o, d, deg, root in a:
        for o2, d2, deg2, root2 in b:
            if o2 - 1e-9 <= o < o2 + d2 - 1e-9:
                got += d * (0.5 * (deg == deg2 and abs(o - o2) < 1e-9) + 0.5 * (root == root2))
                break
    return got / tot


def _bar_events(pos, dur, rung):
    """the pieces (length, bar level) of one note under BAR_EVENTS"""
    if rung <= 0:
        return [(dur, 0)]
    if rung == 1:
        pulse = 1.0
    else:
        frac = pos - math.floor(pos + 1e-9)
        den = next((d for d in (2, 3, 4, 6, 8, 12, 16, 24) if abs(frac * d - round(frac * d)) < 1e-6), 24)
        pulse = 1.0 / den
    if dur <= pulse + 1e-9:
        return [(dur, rung)]
    return [(pulse, rung), (dur - pulse, 0)]


def _one_key(song):
    """A section may carry its own key (18 Dec: the engine's songs lift by a step). Its notes are then read above ITS
    home: here they are moved back to the song's key before anything else reads them, so the ladder and the listener
    both see the same degrees as before the lift. The lift itself is not read: it earns nothing and costs nothing."""
    if not any("key" in sec for sec in song["sections"]):
        return song
    out = dict(song)
    out["sections"] = []
    for sec in song["sections"]:
        sh = sec.get("key", song["key"]) - song["key"]
        s2 = {k: v for k, v in sec.items() if k != "key"}
        if sh:
            s2["lines"] = [[(d, None if m is None else m - sh) for d, m in ln] for ln in sec["lines"]]
        out["sections"].append(s2)
    return out


def read_mode(song):
    """the mode from the notes alone: which third above home does the song dwell on?"""
    dwell = {3: 0.0, 4: 0.0}
    for sec in song["sections"]:
        for ln in sec["lines"]:
            for d, m in ln:
                if m is not None and (m - 60 - song["key"]) % 12 in dwell:
                    dwell[(m - 60 - song["key"]) % 12] += d
    if READ_MODE == 2:                 # the whole scale: the minor third, sixth and seventh against the major ones
        dw = {k: 0.0 for k in (3, 4, 8, 9, 10, 11)}
        for sec in song["sections"]:
            for ln in sec["lines"]:
                for d, m in ln:
                    if m is not None and (m - 60 - song["key"]) % 12 in dw:
                        dw[(m - 60 - song["key"]) % 12] += d
        return "minor" if dw[3] + dw[8] + dw[10] > dw[4] + dw[9] + dw[11] else None
    return "minor" if dwell[3] > dwell[4] else None


def path(song):
    """-> on, dur, X (sounding time; one column for each stream: harmony, between, tune, bar) and the bounds of the
    song's own bars, lines and sections"""
    song = _one_key(song)
    if READ_MODE in (1, 2):
        song = dict(song)
        song["mode"] = read_mode(song)
    ev = ladders(song)
    b = float(song["beats"])
    sigs, line_of, sec_of, lb, sb = [], [], [], [0.0], [0.0]
    sound = 0.0
    clock, posl = 0.0, []
    for si, sec in enumerate(song["sections"]):
        chords = sec.get("chords") or [[] for _ in sec["lines"]]
        any_note = False
        for ln, chs in zip(sec["lines"], chords):
            bounds, a = [], 0.0
            for d, r in chs:
                bounds.append((a, a + d, r)); a += d
            sig, u, s0 = [], 0.0, sound
            for d, m in ln:
                if m is not None:
                    r = next((rr for (a0, a1, rr) in bounds if a0 - 1e-9 <= u < a1 - 1e-9), None)
                    sig.append((sound - s0, d, _degree(m, song["key"], song.get("mode")), r))
                    line_of.append(len(sigs))
                    posl.append((clock + u) % b)
                    sound += d
                u += d
            clock += u
            if sig:
                sigs.append(sig); sec_of.append(si); lb.append(sound); any_note = True
        if any_note:
            sb.append(sound)
    nov = []
    for i, s in enumerate(sigs if HEARD else []):                                  # what memory still holds of this line's matter
        held = {}
        for j in range(i):
            g = sec_of[i] - sec_of[j]
            held[g] = max(held.get(g, 0.0), _agree(s, sigs[j]))
        nov.append(max(0.0, 1.0 - sum(v * (g + 1.0) ** -0.5 for g, v in held.items())))
    path.phi = None
    path.pull = None
    if PULL is not None:
        pl = np.asarray(PULL(song, ladders), dtype=float)
        if len(pl) != len(ev):
            raise ValueError(f"the pull gave {len(pl)} values for {len(ev)} sounding notes")
        path.pull = np.clip(pl, 0.0, 1.0)
    if KNOWN and LISTENER is not None:
        ph = np.asarray(LISTENER(song, ladders), dtype=float)
        if len(ph) != len(ev):                                    # never let the join switch itself off in silence
            raise ValueError(f"the listener gave {len(ph)} values for {len(ev)} sounding notes")
        path.phi = ph
    elif KNOWN and len(line_of) == len(ev):                         # how well each line is held: the same memory as everywhere
        held = []
        for i, s in enumerate(sigs):
            got = {}
            for j in range(i):
                g = sec_of[i] - sec_of[j]
                got[g] = max(got.get(g, 0.0), _agree(s, sigs[j]))
            held.append(min(1.0, sum(v * (g + 1.0) ** -0.5 for g, v in got.items())))
        path.phi = np.array([held[k] for k in line_of])
    if BAR_EVENTS and len(posl) == len(ev):                         # a note's place in the bar as an event at its onset
        ev2, rowof = [], []
        for i, r in enumerate(ev):
            t = r[0]
            for d_, rung in _bar_events(posl[i], r[1], r[5]):
                ev2.append((t, d_, r[2], r[3], r[4], rung)); rowof.append(i); t += d_
        ev = ev2
        if path.phi is not None:
            path.phi = np.asarray(path.phi)[rowof]
        if path.pull is not None:
            path.pull = np.asarray(path.pull)[rowof]
    on = np.array([r[0] for r in ev]); dur = np.array([r[1] for r in ev])
    X = np.array([r[2:] for r in ev], dtype=float).reshape(len(ev), 4)      # the four streams, a column each
    if NO_BAR:
        X = X[:, :3]
    if HEARD and len(line_of) == len(X):
        X = np.column_stack([X, HEARD * np.array([nov[k] for k in line_of])])
    T = float(dur.sum()) if len(dur) else 0.0
    nbar = int(math.ceil(T / b - 1e-9)) if T > 0 else 0
    bars = np.minimum(np.arange(nbar + 1) * b, T) if nbar else np.array([0.0, 0.0])
    scales = [("bar", bars), ("line", np.array(lb))]
    if PAIRS:                                                       # the rungs between line and section, in twos
        lba, sba = np.array(lb), np.array(sb)
        most = max((int(((lba >= sba[i] - 1e-9) & (lba < sba[i + 1] - 1e-9)).sum()) for i in range(len(sba) - 1)), default=0)
        r = 2
        while r < most:
            bd = []
            for i in range(len(sba) - 1):
                inside = lba[(lba >= sba[i] - 1e-9) & (lba < sba[i + 1] - 1e-9)]
                bd.extend(inside[::r])
            bd.append(sba[-1])
            scales.append((f"lines by {r}", np.array(sorted(set(np.round(bd, 9))))))
            r *= 2
    return on, dur, X, scales + [("section", np.array(sb))]


def span(song=None):
    """H in beats: SPAN_SEC seconds at the song's tempo"""
    return SPAN_SEC * float((song or {}).get("bpm", TEMPO)) / 60.0


def Q(song, detail=False):
    if READ_MODE == 3:                 # the mode that cannot be gamed: a song is credited with the lower of its two readings
        outs = [_Q(dict(song, mode=mode), detail) for mode in (None, "minor")]
        return min(outs, key=lambda o: o[0]) if detail else min(outs)
    return _Q(song, detail)


def _Q(song, detail=False):
    on, dur, X, scales = path(song)
    if len(X) < 3:
        return (0.0, {}) if detail else 0.0
    scales = [(n, b) for n, b in scales if len(b) >= 3]            # a scale needs two units at least
    out = core(on, dur, X, scales, detail=detail, H=span(song), phi=path.phi, pull=path.pull)
    if CLOCK:                                                     # read in seconds, so that tempos can be set side by side
        f = (60.0 / float(song.get("bpm", TEMPO))) ** (P_WORTH - 1.0)
        out = (out[0] * f, out[1]) if detail else out * f
    return out


P = Q


# ------------------------------------------------------------------ the solver (EQUATIONS.md part 4)
_SHAPE = {}


def best_shape(n, unit=1.0, H=None, p=None, s=None):
    """the best journey of n units, the last at home, for units of real length `unit` (beats): its n values, top = 1.
    Version 1's answer (s = 0) is the mirror of memory, in closed form. With the return foreseen there is no closed
    form that I have, so it is solved by number: a climb of the account's own reading from the mirror, from a quick
    rise and long fall, from an arch, from a level stay and from random starts; the best end is kept.
    (equations_foreseen.py is the same solution on its own, with its record of two withdrawn forms.)"""
    p = P_WORTH if p is None else p
    s = SEEN if s is None else s
    H = span() if H is None else H
    key = (n, round(unit / H, 4), p, s, CLOCK)
    if key in _SHAPE:
        return _SHAPE[key]
    if n < 3 or not s:
        z = np.concatenate([(n - 1 - np.arange(n - 1)) ** -0.5, [0.0]]) if n >= 2 else np.zeros(n)
        _SHAPE[key] = z
        return z
    rng = random.Random(1000 * n + int(1000 * unit / H))
    t = np.arange(n - 1)
    tiles = max(3, 48 // n)

    def read(z):
        Z = np.tile(z, tiles)
        w, c = account(Z, None, p, real=np.full(len(Z), unit), H=H, s=s)
        return (w / len(Z)) / (c / len(Z)) ** (p / 2) if c > 0 else 0.0
    starts = [(n - 1 - t) ** -0.5, (n - 1.0 - t) / (n - 1), np.sin(np.pi * (t + 0.5) / (n - 1)), np.ones(n - 1),
              np.concatenate([[0.5], (n - 2.0 - t[:-1]) / max(n - 2, 1)])] + [np.array([rng.random() for _ in t]) for _ in range(3)]
    best = (-1.0, None)
    for z0 in starts:
        z = np.concatenate([np.clip(np.asarray(z0, float), 0, 1), [0.0]])
        q = read(z)
        for _ in range(1500):
            y = z.copy(); k = rng.randrange(n - 1)
            y[k] = min(1.0, max(0.0, y[k] + rng.gauss(0, 0.12)))
            q2 = read(y)
            if q2 >= q:
                z, q = y, q2
        if q > best[0]:
            best = (q, z / max(z.max(), 1e-9))
    _SHAPE[key] = best[1]
    return best[1]


_RATE = {}


def rate(n, p=None, unit=1.0, H=None, s=None):
    """what a long path of best journeys of n units returns for its effort: (worth a unit) / (effort a unit)^(p/2)"""
    p = P_WORTH if p is None else p
    s = SEEN if s is None else s
    H = span() if H is None else H
    key = (n, p, round(unit / H, 4), s, CLOCK, round(unit, 4))
    if key not in _RATE:
        Z = np.tile(best_shape(n, unit, H, p, s), max(2, 480 // n))
        w, c = account(Z, None, p, real=np.full(len(Z), unit), H=H, s=s)
        _RATE[key] = (w / len(Z)) / (c / len(Z)) ** (p / 2) / (unit if CLOCK else 1.0)
    return _RATE[key]


def journey(n, home_last=True, p=None, unit=1.0, H=None, s=None):
    """one journey of n units, written about its own mean (home at each scale is the mean of the unit that holds the
    journey): what stands above the mean is the best shape, and the home unit lies as far below as the others
    together lie above. Its size: effort is shared among the scales so that the last step of effort is worth the same
    everywhere, which gives each scale the share  a^(2/(2-p)),  a = rate()."""
    p = P_WORTH if p is None else p
    if n < 2:
        return np.zeros(n)
    z = best_shape(n, unit, H, p, s)[:-1]
    r = np.concatenate([z, [-z.sum()]]) if home_last else np.concatenate([[-z.sum()], z])
    return r / math.sqrt((z * z).sum() / n) * rate(n, p, unit, H, s) ** (1.0 / (2.0 - p))


def field_grid(beats, bars, lines, secs, top=None, bpm=None):
    """the best journey at every scale, each riding on the next. Each scale's journey is solved for its own unit's
    real length. In the bar the first beat is home (the bar's ladder says so) and the journey runs from the second
    beat to the next bar's first; above the bar the last unit is home."""
    H = SPAN_SEC * (bpm or TEMPO) / 60.0
    N = beats * bars * lines * secs
    T = np.tile(journey(beats, home_last=False, unit=1.0, H=H), N // beats)
    T = T + np.repeat(np.tile(journey(bars, unit=beats, H=H), lines * secs), beats)
    T = T + np.repeat(np.tile(journey(lines, unit=beats * bars, H=H), secs), beats * bars)
    T = T + np.repeat(journey(secs, unit=beats * bars * lines, H=H) if top is None else np.asarray(top, float), beats * bars * lines)
    T = T - T.min()
    return T / T.max()


BY_FIFTHS = {}
for _deg, _k in FIFTHS.items():
    BY_FIFTHS.setdefault(_k, []).append(_deg)


def section_field(beats=4, bars=4, lines=4, step=1.0, bpm=None):
    """the field of one section, in ladder steps above its own lowest point: the three lower journeys, one on another"""
    H = SPAN_SEC * (bpm or TEMPO) / 60.0
    N = beats * bars * lines
    T = np.tile(journey(beats, home_last=False, unit=1.0, H=H), N // beats)
    T = T + np.repeat(np.tile(journey(bars, unit=beats, H=H), lines), beats)
    T = T + np.repeat(journey(lines, unit=beats * bars, H=H), beats * bars)
    return step * (T - T.min())


def best_levels(order, choices=(0, 1, 2), unit=64.0, H=None):
    """the level each kind of section stands at (how far its chords and tune sit from home), solved at the scale of
    sections: the choice that reads highest there, sized by the law of shares. A kind is the same notes each time
    (limit H1), so it has one level. Ties go to the choice whose last section stands lowest, then to the smallest."""
    import itertools
    kinds = sorted(set(order), key=order.index)
    best = None
    for lv in itertools.product(choices, repeat=len(kinds)):
        X = np.array([lv[kinds.index(k)] for k in order], float)
        Z = np.clip(X - X.mean(), 0, None)
        w, c = account(Z, None, None, real=np.full(len(Z), unit), H=span() if H is None else H)
        r = (w / len(Z)) / (c / len(Z)) ** (P_WORTH / 2) if c > 0 else 0.0
        key = (round(r, 9), -lv[kinds.index(order[-1])], -sum(lv))
        if best is None or key > best[0]:
            best = (key, lv, r, float((Z * Z).mean()))
    _, lv, r, z2 = best
    # MENDED 18 Dec 16:20: on the one clock (CLOCK) r is read in real lengths and must be taken per unit, as rate() does,
    # before it sizes the journey. Until now it was not, and since version 4 the kinds of section stood some hundreds of
    # steps apart where the field inside a section spans 24: every song the solver wrote on the one clock was a square
    # wave of sections, flat at the top of its rungs or flat at home. LEVELS_BUG = 1 gives the old sizes back, for the record.
    if CLOCK and not LEVELS_BUG:
        r = r / unit
    size = math.sqrt(r ** (2.0 / (2.0 - P_WORTH)) / z2) if z2 > 0 else 0.0
    return {k: size * v for k, v in zip(kinds, lv)}


CAPS = (4.0, 1.0, 3.0, 2.0)       # how far each stream can stand: harmony (fifths), between, tune, bar


def _caps():
    """the streams in the object: without the bar stream (NO_BAR) three remain"""
    return CAPS[:3] if NO_BAR else CAPS


def share_out(total):
    """the breadth law, as far as unlike streams allow: every stream moves with the field, each in proportion to its
    room (its cap), so that all of them leave and return together."""
    return [total * c / sum(_caps()) for c in _caps()]


JITTER = 0.3      # the free draw wherever a share falls between two rungs
GROUND = 0.5      # where the ground lies in the field, as a quantile of the field of a section at the lowest level


def grounded(F, base, top, reach=0.75):
    """LIMIT H0, home is known: what lies below the middle of the field is home (so the song stands at home more
    than anywhere else, and the home chord is its commonest chord); what lies above is spread over the streams' room.
    base = the field of a section at the lowest level (it fixes the ground, the same for every kind of section);
    top = the highest value any section reaches; reach = the share of the streams' room that the top is given.
    Q does not ask for a ground: the limit does. Without it written songs sound the home chord in 2 bars of 100.
    On these coarse rungs the ground did not cost Q (1.45 without, 1.67 with; A B A B, 30 songs each)."""
    g = float(np.quantile(base, GROUND))
    return np.clip(F - g, 0, None) * (reach * sum(_caps()) / max(top - g, 1e-9))


def write(order, seed, levels=None, key=0, beats=4, bars=4, lines=4, step=1.0, reach=0.75):
    """order: the kinds of the sections in order, e.g. "ABABCB". A kind is written once and sung again as written
    (limit H1). levels: steps each kind stands above the lowest; if not given, solved by best_levels().
    The field is set on its ground (grounded: limit H0), then at every beat shared out among the four streams
    (share_out), and each stream is set as near its share as its rungs allow:
      harmony ... one chord a bar, at the bar's mean share in fifths;
      bar ....... the rhythm: where the share is high the notes begin between beats and are held over the beat;
                  where it is low they begin on the beat and are held;
      tune, between ... the scale note, by step from the last, whose distance from home and whose fit to the chord
                  are nearest their shares.
    What is free, and drawn by seed: which chord at a given distance, which note at a given distance (above home or
    below), and the rounding wherever a share falls between two rungs."""
    rng = random.Random(seed)
    levels = best_levels(order) if levels is None else levels
    F = section_field(beats, bars, lines, step)
    top = max(levels.values()) if levels else 0.0
    made, sections = {}, []
    for kind in order:
        if kind in made:
            sections.append(made[kind]); continue
        tgt = np.minimum(grounded(F + levels.get(kind, 0.0), F, float(F.max()) + top, reach), sum(_caps()))
        sh = np.array([share_out(float(t)) for t in tgt])          # beat x stream
        lns, chs = [], []
        pitch = rng.choice((0, 2, 4))
        for l in range(lines):
            ln, ch = [], []
            for b in range(bars):
                o = (l * bars + b) * beats
                hk = int(min(4, max(0, round(float(sh[o:o + beats, 0].mean()) + rng.uniform(-JITTER, JITTER)))))
                root = rng.choice(BY_FIFTHS.get(hk, [0]))
                ch.append((beats, root))
                # the rhythm, on a grid of half beats: where does a note begin?
                want_bar = [(0.75 if NO_BAR else float(sh[o + k, 3]) + rng.uniform(-JITTER, JITTER)) for k in range(beats)]
                # NO_BAR: Q says nothing of where in the bar a note begins. A note begins on every beat (0.75 falls in
                # none of the cases below), and a note that would repeat the last one is held instead (below). Both FREE.
                begins = [False] * (2 * beats)
                begins[0] = True
                for k in range(beats):
                    if k > 0:
                        begins[2 * k] = True
                    if want_bar[k] >= 1.25:
                        begins[2 * k + 1] = True                  # a note begins between the beats
                for k in range(1, beats):
                    if want_bar[k] >= 1.75 and begins[2 * k - 1]:
                        begins[2 * k] = False                     # ... and is held over the next beat
                    elif want_bar[k] < 0.5 and not begins[2 * k - 1] and k == 1:
                        begins[2 * k] = False                     # the first beat's note is held
                slots = [i for i, x in enumerate(begins) if x] + [2 * beats]
                for i0, i1 in zip(slots, slots[1:]):
                    u, d = i0 / 2.0, (i1 - i0) / 2.0
                    k = min(beats - 1, int(u))
                    want_t, want_b = float(sh[o + k, 2]), float(sh[o + k, 1])
                    cands = []
                    for st in (-2, -1, 0, 1, 2):                  # the voice moves by steps, within its range (limits)
                        dg = pitch + st
                        if abs(dg) > 7:                          # an octave either side of home
                            continue
                        d7 = dg % 7
                        cands.append((abs(min(d7, 7 - d7) - want_t) + abs((0 if (d7 - root) % 7 in (0, 2, 4) else 1) - want_b)
                                      + 0.15 * abs(st) + 0.5 * rng.random(), dg))
                    pitch = min(cands)[1]
                    mm = 60 + key + 12 * (pitch // 7) + SCALE[pitch % 7]
                    if NO_BAR and ln and ln[-1][1] == mm and i0 > 0:   # within the bar only
                        ln[-1] = (ln[-1][0] + d, mm)                  # held, not struck again (free: Q does not say)
                    else:
                        ln.append((d, mm))
            lns.append(ln); chs.append(ch)
        made[kind] = {"kind": kind, "lines": lns, "chords": chs}
        sections.append(made[kind])
    out = [{"kind": s["kind"], "lines": [list(l) for l in s["lines"]], "chords": [list(c) for c in s["chords"]]} for s in sections]
    d, m = out[-1]["lines"][-1][-1]                                # the song ends at home: last note and last chord
    out[-1]["lines"][-1][-1] = (d, 60 + key + 12 * int(round((m - 60 - key) / 12.0)))
    out[-1]["chords"][-1][-1] = (out[-1]["chords"][-1][-1][0], 0)
    return {"key": key, "beats": beats, "sections": out}


if __name__ == "__main__":
    import sys
    sys.path.append("/tmp/yard")
    import path_test as PT
    gen = [PT.GEN_H(70_000_000 + i) for i in range(60)]
    gq = np.array([Q(s) for s in gen]); gb = np.array([Q(PT.backwards(s)) for s in gen])
    print(f"Q on 60 songs of the yardstick's generator: mean {gq.mean():.3f}, sd {gq.std():.3f};  the same songs backwards {gb.mean():.3f}")
    for order in ("ABABCB", "AABA", "ABCA", "ABAB", "AAAA"):
        songs = [write(order, 1000 + i, key=i % 5) for i in range(40)]
        v = np.array([Q(s) for s in songs]); bk = np.array([Q(PT.backwards(s)) for s in songs])
        d = [PT.DIST_H(PT.SHAPE_H(songs[i]), PT.SHAPE_H(songs[i + 1]))[0] for i in range(0, 40, 2)]
        hc = np.mean([np.mean([r == 0 for sec in s["sections"] for c in sec["chords"] for _, r in c]) for s in songs])
        print(f"  written by the equations, {' '.join(order):12s}: Q mean {v.mean():.3f} sd {v.std():.3f} ({(v.mean() - gq.mean()) / gq.std():+.1f} generator sds);  above the generator's mean on {np.mean(v > gq.mean()):.2f};"
              f"  lower when walked backwards on {np.mean(bk < v):.2f} (mean {bk.mean():.3f});  two songs of one order stand {np.mean(d):.3f} apart;  the home chord sounds in {hc:.2f} of the bars")
    print(f"  (two generator songs stand {np.mean([PT.DIST_H(PT.SHAPE_H(gen[i]), PT.SHAPE_H(gen[i + 1]))[0] for i in range(0, 40, 2)]):.3f} apart)")
    q, parts = Q(write("ABABCB", 1003), detail=True)
    tw, tc = sum(v[0] for v in parts.values()), sum(v[1] for v in parts.values())
    print("\nOne written song (A B A B C B), scale by scale: share of the worth " + ", ".join(f"{k} {v[0] / tw:.2f}" for k, v in parts.items())
          + ";  share of the effort " + ", ".join(f"{v[1] / tc:.2f}" for v in parts.values()))
    q, parts = Q(gen[3], detail=True)
    tw, tc = sum(v[0] for v in parts.values()), sum(v[1] for v in parts.values())
    print("One generator song, scale by scale:            share of the worth " + ", ".join(f"{k} {v[0] / tw:.2f}" for k, v in parts.items())
          + ";  share of the effort " + ", ".join(f"{v[1] / tc:.2f}" for v in parts.values()))
