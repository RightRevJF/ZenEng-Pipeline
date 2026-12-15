"""I7, the tune carries its own clock: the quantity, coded exactly (test songs, 14 Dec 2026).

The derivation is I7_the_tune_carries_its_own_clock.md beside this file (I1's time frame, left open
there as I1b). No song is read here: `selftest` runs on made-up lines only.

A song is a list of sung notes, each a dict: onset (in beats from the first downbeat; any beat unit),
line (index). The declared clock: period (in beats: 1 for a quarter-note beat in 4/4, 1.5 for a
dotted-quarter beat in 6/8) and phase 0 at the downbeats.

Per line, on its own onsets (a line sung alone, I1's axiom 7):
  IOI      onset to next onset inside the line; the line's last tone is followed by silence
  u        the line's smallest IOI
  cluster  a maximal run of tones whose successive IOIs all equal u
  accent   (Povel and Essens 1985) an isolated tone (a run of one), the second tone of a run of two,
           the first and last tones of a run of three or more
  ticks    the clock's ticks from the first onset (rounded up to a tick) to the last onset
  C        sum over ticks: W = 4 if no tone begins there, 1 if an unaccented tone does, 0 if an
           accented tone does
  CE       C / (W * ticks): the line's counter-evidence against the declared clock, 0 to 1
Per song: CE at a level = sum C / (W * sum ticks). CE = the least over the declared metre's beat and
half-bar levels (mended 14 Dec, self-check: 4/4 [1, 2]; 3/4 [1]; 6/8 [1.5]; one level for the whole
song), since a line of half notes reads as silence on every other quarter-note tick. The bar is NOT a
level: with one tick a bar, any line with its onsets on downbeats would read 0. RANK (a print):
the declared phase's place among four phases, at the beat level.
"""
import math

W = 4          # Povel and Essens 1985: a tick on silence counts four times a tick on an unaccented tone
EPS = 1e-6


UNIT = 0.5     # mended 15 Dec (judging research's I7_CHECK, B and H): the run unit is fixed at the
               # metre's subdivision, the eighth (0.5 of a quarter), in 4/4, 3/4 and 6/8 alike


def accents(onsets, unit=None):
    n = len(onsets)
    ioi = [onsets[i + 1] - onsets[i] for i in range(n - 1)] + [math.inf]
    u = UNIT if unit is None else unit
    if unit == "line":                      # the 14 Dec reading, kept as a print
        u = min(ioi[:-1]) if n > 1 else math.inf
    acc = [False] * n
    i = 0
    while i < n:
        j = i
        while j < n - 1 and abs(ioi[j] - u) < EPS:
            j += 1
        size = j - i + 1                     # tones i..j form one cluster
        if size == 1:
            acc[i] = True
        elif size == 2:
            acc[j] = True
        else:
            acc[i] = acc[j] = True
        i = j + 1
    return acc


def line_counter(onsets, period, phase=0.0, unit=None):
    acc = accents(onsets, unit)
    at = {round(o, 6): a for o, a in zip(onsets, acc)}
    first = phase + math.ceil((onsets[0] - phase) / period - EPS) * period
    C = T = 0
    t = first
    while t <= onsets[-1] + EPS:
        key = round(t, 6)
        C += W if key not in at else (0 if at[key] else 1)
        T += 1
        t += period
    return C, T


def song_ce_levels(notes, levels):
    """CE = the least over the declared metre's levels (periods in beats, each phased at the downbeat)."""
    reads = {lv: song_ce(notes, lv) for lv in levels}
    best = min(levels, key=lambda lv: reads[lv]["CE"] if reads[lv]["CE"] is not None else 2)
    out = dict(reads[best])
    out["level"] = best
    out["RANK"] = reads[levels[0]]["RANK"]
    return out


def song_ce(notes, period, unit=None):
    lines = {}
    for n in notes:
        lines.setdefault(n["line"], []).append(n["onset"])
    C = T = 0
    per = []
    for li in sorted(lines):
        on = sorted(lines[li])
        c, t = line_counter(on, period, unit=unit)
        per.append({"line": li, "C": c, "ticks": t})
        C += c
        T += t
    ce = C / (W * T) if T else None
    phases = [k * period / 4 for k in range(4)]
    tot = []
    for ph in phases:
        cc = tt = 0
        for li in sorted(lines):
            c, t = line_counter(sorted(lines[li]), period, ph)
            cc += c
            tt += t
        tot.append(cc / (W * tt) if tt else 1.0)
    rank = 1 + sum(x < tot[0] - EPS for x in tot[1:])
    return {"CE": ce, "RANK": rank, "per": per}


# ---------------------------------------------------------------------------------------------
def _line(ons, li):
    return [{"onset": o, "line": li} for o in ons]


def selftest():
    # 1. accents by Povel and Essens' rules: a run of three, then an isolated tone, then a pair
    assert accents([0, 0.5, 1, 2, 3, 3.5]) == [True, False, True, True, False, True], accents([0, 0.5, 1, 2, 3, 3.5])
    #    and with the fixed eighth unit, even quarters are each isolated, so each is accented
    assert all(accents([0, 1, 2, 3]))
    # 2. a line whose accented tones (each run of three's first and last) fall on every beat: CE 0.
    #    An even run of quarters accents only its ends, so it reads CE > 0 (Povel and Essens' rule)
    strong = [0, 0.5, 1, 2, 2.5, 3, 4, 4.5, 5, 6, 6.5, 7]
    on_beat = _line(strong, 0)
    assert song_ce(on_beat, 1.0)["CE"] == 0.0, song_ce(on_beat, 1.0)
    assert song_ce(_line([0, 1, 2, 3, 4, 5, 6, 7], 0), 1.0)["CE"] == 0.0     # straight quarters (mended)
    # 3. the same rhythm pushed an eighth late against the declared clock: counter-evidence rises
    late = _line([o + 0.5 for o in strong], 0)
    assert song_ce(late, 1.0)["CE"] > song_ce(on_beat, 1.0)["CE"]
    #    and the declared phase is no longer the best: RANK > 1
    assert song_ce(late, 1.0)["RANK"] > 1
    # 4. tempo: every onset scaled with the clock's period leaves CE unchanged
    syn = _line([0, 1, 1.5, 2.5, 3, 4, 5.5, 6], 0)
    a = song_ce(syn, 1.0)["CE"]
    b = song_ce([dict(n, onset=n["onset"] * 1.5) for n in syn], 1.5, unit=UNIT * 1.5)["CE"]   # values rewritten x1.5
    assert abs(a - b) < 1e-12, (a, b)
    # 5. a long held note over beats reads as silence at those ticks (an onset model)
    held = _line([0, 1, 2, 6, 7], 0)
    assert song_ce(held, 1.0)["CE"] > 0
    # 6. mended 15 Dec: read at the declared beat only. Judging research's off-grid line (onsets on
    #    beats 1 and 3 and between them) no longer escapes through the half-bar level
    off = _line([0, 0.75, 1.25, 2, 2.75, 3.25, 4, 4.75, 5.25, 6, 6.75, 7.25], 0)
    assert song_ce(off, 1.0)["CE"] > song_ce(_line(list(range(8)), 0), 1.0)["CE"]
    # 7. CE now rises with syncopation: straight, one, two anticipations, tresillo
    seq = [song_ce(_line(o, 0), 1.0)["CE"] for o in ([0, 1, 2, 3, 4, 5, 6, 7], [0, 1, 1.5, 3, 4, 5, 6, 7],
                                                    [0, 1, 1.5, 3, 4, 5, 5.5, 7], [0, 1.5, 3, 4, 5.5, 7])]
    assert seq == sorted(seq) and seq[0] < seq[-1], seq
    print("selftest: 7 of 7 passed (made-up lines only)")


if __name__ == "__main__":
    selftest()
    st = [0, 0.5, 1, 2, 2.5, 3, 4, 4.5, 5, 6, 6.5, 7]
    for name, s in (("tresillo", [0, 1.5, 3, 4, 5.5, 7]),) +  (("strong", st), ("strong, an eighth late", [0.5 + o for o in st]), ("even quarters", list(range(8))),
                    ("anticipations", [0, 1, 1.5, 2.5, 3, 4, 5.5, 6]), ("held", [0, 1, 2, 6, 7])):
        print(name, song_ce(_line(s, 0), 1.0))
