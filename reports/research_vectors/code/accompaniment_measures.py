"""Accompaniment measures (research vector 65, R1 items 2 to 5). Proposals for judging research to prove; nothing here is used by the engine.
Input format follows J3's measures_j3.py:
  voice: list of (onset_beats, duration_beats, midi_pitch)
  acc:   list of pitched, non-drum tracks, each a list of (onset_beats, duration_beats, midi_pitch)
  bpb:   beats per bar
Every measure is read only over the span from the voice's first onset to the end of its last note.
Standard library only.
"""
import itertools
import math
import statistics

GRID = 12          # onsets compared on a twelfth-of-a-beat grid (covers sixteenths and triplets)
MIN_ONSETS = 8     # a track with fewer onsets in the span is left out of pairwise readings
BLOCK = 3          # notes struck together that count as a block attack
MASK_ST = 3        # semitones either side of the sung pitch that count as the voice's own room
MAX_VOICES = 6     # voicings larger than this are cut to their top notes for the voice-leading match


def _q(x):
    return int(round(x * GRID))


def _span(voice):
    return voice[0][0], max(o + d for o, d, _ in voice)


def _in_span(track, v0, v1):
    return [n for n in track if v0 <= n[0] < v1]


def sync(acc):
    """OI. Mean, over pairs of accompaniment tracks, of the share of their onset times they share (Jaccard on the grid).
    Mechanism: shared onsets fuse parts into one block; independent onsets let a few layers be heard as separate (Fischer et al. 2021: onset synchrony the strongest segregation cue, beta -.29 and -.22)."""
    ons = [set(_q(n[0]) for n in t) for t in acc]
    ons = [s for s in ons if len(s) >= MIN_ONSETS]
    if len(ons) < 2:
        return float("nan")
    vals = [len(a & b) / len(a | b) for a, b in itertools.combinations(ons, 2)]
    return statistics.mean(vals)


def inner_motion(acc):
    """OI-3. Over chordal tracks (those with at least 10 block attacks), the share of their onsets that are NOT part of a block attack of BLOCK or more notes.
    Low = a part that only strikes whole chords ('the strings sit on block triads'); high = lines moving inside the chord (Rabson, Berklee: each pad line able to stand as a melody)."""
    vals = []
    for t in acc:
        by_time = {}
        for o, d, p in t:
            by_time.setdefault(_q(o), []).append(p)
        blocks = [k for k, ps in by_time.items() if len(ps) >= BLOCK]
        if len(blocks) < 10:
            continue
        total = len(t)
        in_blocks = sum(len(by_time[k]) for k in blocks)
        vals.append(1 - in_blocks / total)
    return statistics.mean(vals) if vals else float("nan")


def repeat_run(acc, v0, v1, bpb):
    """FG-2. The longest run of consecutive bars whose combined accompaniment onset pattern (positions in the bar, all pitched tracks) equals the previous bar's, as a share of the span's bars.
    Mechanism: a repeating part loses prominence over time (Taher, Rusch and McAdams 2016, N 40, for 2-bar repeats); repetition is normal in accompaniment (Duane 2016), so the reading is the run that never yields."""
    b0 = math.floor(v0 / bpb) * bpb
    nb = max(1, math.ceil((v1 - b0) / bpb))
    pats = [set() for _ in range(nb)]
    for t in acc:
        for o, _, _ in t:
            k = int((o - b0) // bpb)
            if 0 <= k < nb:
                pats[k].add(_q(o - b0 - k * bpb))
    best = run = 0
    for k in range(1, nb):
        if pats[k] and pats[k] == pats[k - 1]:
            run += 1
            best = max(best, run)
        else:
            run = 0
    return (best + 1) / nb if nb >= 8 else float("nan")


def _sounding(voice):
    iv = sorted((o, o + d) for o, d, _ in voice)
    merged = []
    for a, b in iv:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    return merged


def answer(voice, acc, v0, v1):
    """OI-4 / FG answer index. Accompaniment onsets per beat while the voice is silent, divided by onsets per beat while it sounds.
    Mechanism: the voice is followed most easily when the band moves in its gaps (teaching: spare under a busy voice, fill the rests and held notes)."""
    sung = _sounding(voice)
    sung_len = sum(b - a for a, b in sung)
    rest_len = (v1 - v0) - sung_len
    if rest_len < 4 or sung_len < 4:
        return float("nan")
    ons = sorted(set(_q(n[0]) for t in acc for n in t))
    inside = 0
    j = 0
    for q in ons:
        x = q / GRID
        while j < len(sung) and sung[j][1] <= x:
            j += 1
        if j < len(sung) and sung[j][0] <= x < sung[j][1]:
            inside += 1
    outside = len(ons) - inside
    rin, rout = inside / sung_len, outside / rest_len
    return rout / rin if rin > 0 else float("nan")


def mask(voice, acc):
    """RS-1. The share of accompaniment note-time (above MIDI 48, so the bass is left out) sounding within MASK_ST semitones of the pitch the voice sings at that moment. Also returns ABOVE, the share sounding above the voice.
    Mechanism: melodies in overlapping ranges are hard to tell apart (Dowling 1973: .59 at 0 semitones apart against .69 at 6 or 12)."""
    vs = sorted(voice)
    tot = near = above = 0.0
    for t in acc:
        for o, d, p in t:
            if p < 48:
                continue
            a, b = o, o + d
            for vo, vd, vp in vs:
                if vo >= b:
                    break
                lo, hi = max(a, vo), min(b, vo + vd)
                if hi > lo:
                    tot += hi - lo
                    if abs(p - vp) <= MASK_ST:
                        near += hi - lo
                    if p > vp:
                        above += hi - lo
    if tot < 4:
        return float("nan"), float("nan")
    return near / tot, above / tot


def _vl_cost(a, b):
    a, b = sorted(a)[-MAX_VOICES:], sorted(b)[-MAX_VOICES:]
    if len(a) < len(b):
        a, b = b, a
    best = None
    for combo in itertools.permutations(a, len(b)):
        c = sum(abs(x - y) for x, y in zip(combo, b))
        best = c if best is None or c < best else best
    return best / len(b)


def vl_size(acc):
    """VL-1. For chordal tracks, at each change of the set of pitches struck together (BLOCK or more on both sides), the smallest total semitone motion pairing the voices, per voice; mean over changes.
    Mechanism: smooth inner motion keeps the texture's lines heard as lines (Poulin-Charronnat 2005: parallel motion lowered non-musicians' accuracy 90.1% to 79.2%); pop follows it least at the chord-name level (Harrison and Pearce 2018), so this reads the voicing the arranger chose."""
    costs = []
    for t in acc:
        by_time = {}
        for o, d, p in t:
            by_time.setdefault(_q(o), set()).add(p)
        chords = [by_time[k] for k in sorted(by_time) if len(by_time[k]) >= BLOCK]
        for x, y in zip(chords, chords[1:]):
            if x != y:
                costs.append(_vl_cost(x, y))
    return statistics.mean(costs) if len(costs) >= 8 else float("nan")


def accompaniment_measures(voice, acc, bpb):
    voice = sorted(n for n in voice if n[1] > 0)
    if len(voice) < 24:
        return None
    v0, v1 = _span(voice)
    acc = [_in_span(sorted(n for n in t if n[1] > 0), v0, v1) for t in acc]
    acc = [t for t in acc if t]
    if not acc:
        return None
    m, ab = mask(voice, acc)
    return dict(SYNC=sync(acc), INNER_MOTION=inner_motion(acc), REPEAT_RUN=repeat_run(acc, v0, v1, bpb),
                ANSWER=answer(voice, acc, v0, v1), MASK=m, ABOVE=ab, VL_SIZE=vl_size(acc),
                n_acc_tracks=len(acc))


if __name__ == "__main__":
    bpb = 4
    # Voice: two-bar lines, each ending with a bar and a half of rest.
    voice = []
    for line in range(8):
        base = line * 8
        voice += [(base + i, 1.0, 64 + (i % 3)) for i in range(5)] + [(base + 5, 1.5, 62)]
    # Generic: piano strikes the same block triad on every beat, strings hold block triads, both over the voice's range.
    piano = [(b + 0.0, 1.0, p) for b in range(64) for p in (60, 64, 67)]
    strings = [(b * 4.0, 4.0, p) for b in range(16) for p in (64, 67, 72)]
    print("generic:", accompaniment_measures(voice, [piano, strings], bpb))
    # Alive: piano answers in the voice's gaps and stays below it; strings move one line inside held chords; figure changes every 8 bars.
    piano2 = []
    for line in range(8):
        base = line * 8
        piano2 += [(base + x, 0.5, p) for x in (0, 2) for p in (48, 52, 55)]
        piano2 += [(base + 5.5 + x, 0.5, 55 + x * 2) for x in range(4)] if line % 2 else [(base + 6 + x, 1.0, 52 + x) for x in range(2)]
    strings2 = []
    for b in range(16):
        strings2 += [(b * 4.0, 4.0, 52), (b * 4.0, 4.0, 59)]
        strings2 += [(b * 4.0 + x, 1.0, 55 + (x + b) % 3) for x in range(4)]
    print("alive:  ", accompaniment_measures(voice, [piano2, strings2], bpb))
