"""Made-up records only: the adapter reproduces i6_align's own made-up songs (ALIGN 1.0 at the seams, 0.255 across them,
FALSIFYING_PAIRS.md I6-a) through oh_measures.Rec, and pair_filter applies the seam filter in either order."""
import os
import random
import sys

sys.dont_write_bytecode = True
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), "/home/claude/lv8/studies/framework/order_harmony"]
import oh_measures as O  # noqa: E402
import measure as M      # noqa: E402

TW = {"a": [60, 62, 64], "b": [65, 67, 69], "c": [71, 61, 66]}
rng = random.Random(1)
ORDER = [rng.choice("abc") for _ in range(24)]
F = "selftest_x.song.json"


def rec(lines, durs=None):
    notes, t = [], 0
    for li, ps in enumerate(lines):
        for j, p in enumerate(ps):
            d = durs[li][j] if durs else 12
            notes.append(dict(on=t, dur=d, midi=p, sec="Verse 1", line=li, text=f"la{li}_{j}", stress=False)); t += d
    nb = (t + 47) // 48
    return O.Rec(dict(key=dict(tonic_midi=60, mode="major"), form=[["Verse 1", "verse", nb]], chords={}, bar=48, metre="4/4",
                      melody=dict(notes=notes)), None, None), set(range(nb))


def info(lines, durs=None):
    R, b = rec(lines, durs)
    return M.side_info(R, b, F)


def align(lines):
    R, b = rec(lines)
    return -M.cost(R, b, None, F)["NEG_ALIGN"]


def both(a, b):
    x, y = M.pair_filter(a, b), M.pair_filter(b, a)
    assert x == y, (x, y)
    return x[0]


song = [list(TW[w]) for w in ORDER]
flat = [p for l in song for p in l]
shifted = [flat[:2]] + [flat[k:k + 3] for k in range(2, len(flat), 3)]
assert align(song) == 1.0 and round(align(shifted), 3) == 0.255                     # 1, 2: the page's numbers
assert both(info(song), info(shifted)) == "apart"                                   # 3: lines drawn elsewhere: apart
seam = [list(l) for l in song]; seam[5][-1] = 72
inside = [list(l) for l in song]; inside[5][1] = 72
extra = [list(l) for l in song]; extra[5] = extra[5][:2] + [extra[5][1]] + extra[5][2:]
assert both(info(song), info(seam)) == "counted"                                    # 4: a line's last note changed
assert both(info(song), info(inside)) == "apart"                                    # 5: inside only
assert both(info(song), info(extra)) == "apart"                                     # 6: an extra syllable on a repeated pitch
durs = [[12, 12, 24 if li == 5 else 12] for li in range(24)]
assert both(info(song), info(song, durs)) == "left out"                             # 7: a held last note only
print("i6 measure selftest: 7 of 7 (made-up records only)")
