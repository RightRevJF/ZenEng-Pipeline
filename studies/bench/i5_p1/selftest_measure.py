"""Made-up records only: the adapter reproduces the page's falsifying pairs I5-a, I5-b, I5-c (FALSIFYING_PAIRS.md) through
oh_measures.Rec, and pair_filter classes them as the page does, in either order."""
import os
import sys

sys.dont_write_bytecode = True

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), "/home/claude/lv8/studies/framework/order_harmony"]
import oh_measures as O  # noqa: E402
import measure as M      # noqa: E402

W = "the reporter who the senator attacked admitted the error".split()
W2 = "the reporter who attacked the senator admitted the error".split()
ST = [60, 64, 67, 60, 64, 67, 60, 64, 60]
F = "selftest_x.song.json"


def rec(words, pitches, breaks=(len(W),)):
    notes, line = [], 0
    for k, (w, p) in enumerate(zip(words, pitches)):
        if k in breaks[:-1]:
            line += 1
        notes.append(dict(on=12 * k, dur=12, midi=p, sec="Verse 1", line=line, text=w, stress=False))
    return O.Rec(dict(key=dict(tonic_midi=60, mode="major"), form=[["Verse 1", "verse", 3]], chords={}, bar=48,
                      metre="4/4", melody=dict(notes=notes)), None, None)


B0 = {0, 1, 2}
info = lambda *a: M.side_info(rec(*a), B0, F)
cost = lambda *a: M.cost(rec(*a), B0, None, F)


def both(a, b):
    x, y = M.pair_filter(a, b), M.pair_filter(b, a)
    assert x == y, (x, y)
    return x[0]


fsharp_the, fsharp_verb = ST[:6] + [60, 66] + ST[8:], ST[:6] + [66, 60] + ST[8:]
# I5-a: a swap, the tonal total held: counted by CO; CO 1.169 (F# on 'the') against 2.978 (F# on the verb)
assert round(cost(W, fsharp_the)["CO"], 3) == 1.169 and round(cost(W, fsharp_verb)["CO"], 3) == 2.978
assert both(info(W, fsharp_the), info(W, fsharp_verb)) == "counted CO"
# I5-b: colour added on the verb: the tonal total differs, reported apart
assert both(info(W, ST), info(W, ST[:6] + [66] + ST[7:])) == "apart"
# I5-c: the same notes, different words: counted by AVOID (subject-extracted -0.559, object-extracted -0.568)
on7 = ST[:6] + [66] + ST[7:]
assert round(-cost(W2, on7)["NEG_AVOID"], 3) == -0.559 and round(-cost(W, on7)["NEG_AVOID"], 3) == -0.568
assert both(info(W2, on7), info(W, on7)) == "counted AVOID"
# the same words and notes drawn over two lines: line breaks differ, apart
assert both(info(W, fsharp_the), info(W, fsharp_the, (4, 9))) == "apart"
# both words and notes differ: left out; identical: left out
assert both(info(W2, ST), info(W, on7)) == "left out" and both(info(W, ST), info(W, ST)) == "left out"
print("i5 measure selftest: 6 of 6 (made-up records only)")
