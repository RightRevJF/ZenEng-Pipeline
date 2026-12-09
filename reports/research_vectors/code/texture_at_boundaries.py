"""Texture change placed at section boundaries (research vector 64, R1 item 1).

A recipe proposed for judging research to prove; nothing here is used by the engine.
Input format follows J3's measures_j3.py:
  voice: list of (onset_beats, duration_beats, midi_pitch)
  acc:   list of tracks, each a list of (onset_beats, duration_beats, midi_pitch); pitched, non-drum
  bpb:   beats per bar
Optional:
  drums:   list of (onset_beats, duration_beats, note) treated as ONE more track (declare which variant is run)
  markers: list of (time_beats, text) from MIDI marker or text events

Returns a dict of readings, or None when the song is too short or has too little to read.
"""
import math
import re

SECTION_WORDS = re.compile(r"verse|chorus|bridge|intro|outro|pre|refrain|solo|break|hook|middle|coda|interlude|tag|ending", re.I)

W = 2            # bars either side of a bar line compared for layer change
TOL = 1          # a change within this many bars of a boundary counts as at the boundary
MIN_BARS = 16    # bars in the readable domain
MIN_CHANGE = 0.5 # total layer change below this: placement undefined (nothing changes)
MIN_GAP = 4      # bars between two return starts
REG_STEP = 3     # semitones of register step that mark a section at a line start
HELD = 1.0       # a note sounding at least this many beats inside a bar makes its track active there


def _r12(x):
    return int(round(x * 12))


def _bars(span0, span1, bpb):
    b0 = math.floor(span0 / bpb) * bpb
    return b0, max(1, math.ceil((span1 - b0) / bpb))


def _active(track, b0, nbars, bpb):
    act = [False] * nbars
    for on, dur, _ in track:
        k = int((on - b0) // bpb)
        if 0 <= k < nbars:
            act[k] = True
        end = on + dur
        j = max(0, k)
        while j < nbars and b0 + j * bpb < end:
            lo, hi = max(on, b0 + j * bpb), min(end, b0 + (j + 1) * bpb)
            if hi - lo >= HELD:
                act[j] = True
            j += 1
    return act


def _voice_bars(voice, b0, nbars, bpb):
    sig = [dict() for _ in range(nbars)]
    for on, _, p in voice:
        k = int((on - b0) // bpb)
        if 0 <= k < nbars:
            sig[k].setdefault(_r12(on - b0 - k * bpb), p)
    return sig


def _bar_match(a, b):
    if not a or not b:
        return False
    sa, sb = set(a), set(b)
    if len(sa & sb) / len(sa | sb) < 0.75:
        return False
    same = sum(a[t] == b[t] for t in sa & sb)
    return same / len(sa & sb) >= 0.75


def _four_match(sig, a, b):
    if a < 0 or b + 3 >= len(sig):
        return False
    return sum(_bar_match(sig[a + i], sig[b + i]) for i in range(4)) >= 3


def voice_boundaries(sig, voice=None, b0=0.0, bpb=4):
    """Bars that open a section, read from the voice alone. In order of priority:
    (a) the first sung bar; (b) an entry after two bars with no sung onset;
    (c) the start of a run that repeats an earlier stretch at the same pitches (4 bars, 3 of 4 matching, 8 bars back or more,
        the repeat beginning exactly there and not a repeat of the 4 bars just before it), and the start of that earlier stretch;
    (d) a register step: at a line start (the voice silent for a beat or more before the bar's first sung onset), the median
        sung pitch of the next 4 bars differs from the previous 4 bars' by REG_STEP semitones or more.
    Candidates closer than MIN_GAP bars to one already kept are dropped, so each group keeps its highest-priority bar."""
    n = len(sig)
    sung = [bool(x) for x in sig]
    cands = []
    if any(sung):
        cands.append(sung.index(True))
    cands += [k for k in range(2, n) if sung[k] and not sung[k - 1] and not sung[k - 2]]
    for k in range(8, n - 3):
        for a in range(0, k - 7):
            starts_here = a == 0 or not _bar_match(sig[a - 1], sig[k - 1])
            if _four_match(sig, a, k) and starts_here and not _four_match(sig, k - 4, k):
                cands += [k, a]
                break
    if voice:
        ends = sorted((on + d, on) for on, d, _ in voice)
        for k in range(4, n - 3):
            if not sig[k]:
                continue
            first = b0 + k * bpb + min(sig[k]) / 12.0
            prev = [e for e, on in ends if on < first]
            if prev and first - max(prev) < 1.0:
                continue
            here = [p for j in range(k, k + 4) for p in sig[j].values()]
            before = [p for j in range(k - 4, k) for p in sig[j].values()]
            if here and before and abs(_median(here) - _median(before)) >= REG_STEP:
                cands.append(k)
    out = []
    for k in cands:
        if all(abs(k - s) >= MIN_GAP for s in out):
            out.append(k)
    return set(out)


def _median(xs):
    xs = sorted(xs)
    m = len(xs) // 2
    return xs[m] if len(xs) % 2 else (xs[m - 1] + xs[m]) / 2


def marker_boundaries(markers, b0, nbars, bpb):
    return {int((t - b0) // bpb) for t, txt in markers if txt and SECTION_WORDS.search(txt) and 0 <= int((t - b0) // bpb) < nbars}


def _lift(J, dom, S):
    near = [k for k in dom if any(abs(k - s) <= TOL for s in S)]
    tot = sum(J[k] for k in dom)
    if not near or tot <= 0:
        return float("nan")
    return (sum(J[k] for k in near) / tot) / (len(near) / len(dom))


def texture_at_boundaries(voice, acc, bpb, drums=None, markers=None, boundaries="voice"):
    voice = sorted(n for n in voice if n[1] > 0)
    tracks = [sorted(n for n in t if n[1] > 0) for t in acc]
    if drums:
        tracks.append(sorted(n for n in drums if n[1] >= 0))
    tracks = [t for t in tracks if t]
    if len(voice) < 24 or not tracks:
        return None
    every = voice + [n for t in tracks for n in t]
    b0, nbars = _bars(min(n[0] for n in every), max(n[0] + n[1] for n in every), bpb)
    act = [_active(t, b0, nbars, bpb) for t in tracks]

    # Layer change at each bar line k (between bar k-1 and bar k), windows of W bars.
    J = [0.0] * nbars
    dom = list(range(W, nbars - W + 1))
    if len(dom) < MIN_BARS:
        return None
    for k in dom:
        before = {i for i, a in enumerate(act) if any(a[k - W:k])}
        after = {i for i, a in enumerate(act) if any(a[k:k + W])}
        union = before | after
        J[k] = 0.0 if not union else 1 - len(before & after) / len(union)

    sig = _voice_bars(voice, b0, nbars, bpb)
    if boundaries == "markers":
        S = marker_boundaries(markers or [], b0, nbars, bpb)
    else:
        S = voice_boundaries(sig, voice, b0, bpb)
    S = {s for s in S if s in dom}
    out = dict(n_bars=len(dom), n_boundaries=len(S), total_change=sum(J[k] for k in dom),
               boundary_source=boundaries, drums_included=bool(drums))
    if len(S) < 2 or out["total_change"] < MIN_CHANGE:
        out.update(BOUNDARY_LIFT=float("nan"), BOUNDARY_PCT=float("nan"), BOUNDARY_PCT_GRID=float("nan"),
                   AT_BOUNDARY_SHARE=float("nan"))
        return out

    A = _lift(J, dom, S)
    near = [k for k in dom if any(abs(k - s) <= TOL for s in S)]
    out["AT_BOUNDARY_SHARE"] = sum(J[k] for k in near) / out["total_change"]
    out["BOUNDARY_LIFT"] = A

    # Nulls: every boundary shifted by the same offset, wrapped inside the domain.
    def pct(offsets):
        if not offsets:
            return float("nan")
        lo, n = dom[0], len(dom)
        vals = []
        for o in offsets:
            Ss = {lo + ((s - lo + o) % n) for s in S}
            vals.append(_lift(J, dom, Ss))
        vals = [v for v in vals if v == v]
        if not vals:
            return float("nan")
        return (sum(v < A for v in vals) + 0.5 * sum(v == A for v in vals)) / len(vals)

    n = len(dom)
    all_off = [o for o in range(1, n) if min(o, n - o) > W]
    grid_off = [o for o in all_off if o % 4 == 0]
    out["BOUNDARY_PCT"] = pct(all_off)        # beats shifted boundaries of any offset
    out["BOUNDARY_PCT_GRID"] = pct(grid_off)  # beats boundaries shifted by whole 4-bar groups: the section, not the grid
    return out


if __name__ == "__main__":
    # A synthetic check: verse A (8 bars) and chorus B (8 bars), each bar its own rhythm and pitches, sung A B A B.
    import random
    random.seed(7)
    bpb = 4

    def section(base):
        notes = []
        for bar in range(8):
            slots = [0, 0.5, 1, 1.5, 2, 2.5] if bar % 2 == 1 else [0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5]
            pos = sorted(random.sample(slots, 5))
            notes += [(bar * 4 + x, 0.5, base + random.choice([0, 2, 4, 5, 7, 9])) for x in pos]
        return notes

    A, B = section(60), section(64)
    voice = A + [(o + 32, d, p) for o, d, p in B] + [(o + 64, d, p) for o, d, p in A] + [(o + 96, d, p) for o, d, p in B]
    sig = _voice_bars(sorted(voice), 0, 32, bpb)
    print("voice boundaries:", sorted(voice_boundaries(sig, sorted(voice), 0, bpb)), "(true: 0, 8, 16, 24)")
    piano = [(b * 4.0, 4.0, 48) for b in range(32)]
    on_b = list(range(8, 16)) + list(range(24, 32))
    strings = [(b * 4.0, 4.0, 72) for b in on_b]
    bass = [(b * 4.0 + x, 1.0, 36) for b in on_b for x in (0, 2)]
    print("changes at the sections:", texture_at_boundaries(voice, [piano, strings, bass], bpb))
    off_b = list(range(10, 18)) + list(range(26, 32))
    strings2 = [(b * 4.0, 4.0, 72) for b in off_b]
    bass2 = [(b * 4.0 + x, 1.0, 36) for b in off_b for x in (0, 2)]
    print("same changes two bars late:", texture_at_boundaries(voice, [piano, strings2, bass2], bpb))
