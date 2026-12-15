"""The made-up pairs that would show I4, I5, I6 and I7 false, with each law's reading of each side
(test songs, 14 Dec 2026, before P1 is read; ORDER_never_idle queue item 4). Made-up notes only.

Each pair is a kept-or-set-aside choice of the kind P1 records. For each, the law names the side it
calls better. If the writer's real choices of that kind go the other way in most pairs, the law is
false. Run: python3 falsifying_pairs.py
"""
import i4_lead as i4
import i5_share as i5
import i6_align as i6
import i7_clock as i7
import i8_rhyme as i8


def i4_pairs():
    t = ["hold", "on", "to", "me"]
    V1 = ([60, 62, 64, 65, 67, 65, 64, 62], [1, 1, 1, 1, 2, 1, 1, 2], None)
    V2 = ([60, 64, 67, 69, 67, 65, 64, 67], [1, 1, 2, 1, 1, 1, 1, 2], None)
    V2b = ([60, 59, 57, 55, 57, 59, 62, 64], [2, 1, 1, 1, 1, 1, 1, 2], None)
    O = ([64, 62, 60, 59, 60, 62, 60, 55], [1, 1, 1, 1, 1, 1, 2, 2], None)
    Hk = ([69, 71, 72, 71, 69, 67], [1, 1, 2, 1, 1, 2], ["la", "la", "hold", "on", "to", "me"])
    Vlong = ([60, 62, 64, 62, 60, 64, 67, 65, 64, 62, 60, 64, 67, 69], [1] * 14, None)
    lead = lambda lines: i4.song_lead(i4._song(lines, t), t)["per"][-1]["lead_beats"]
    return [
        ("I4-a", "the setup line before the title's return: the same as before its first arrival, or new",
         ("same", lead([V1, V2, Hk, V1, V2, Hk])), ("new", lead([V1, V2, Hk, V1, V2b, Hk]))),
        ("I4-b", "the setup line also used once before another line, or kept for the title alone",
         ("kept for the title", lead([V1, V2, Hk, V1, O, V1, V2, Hk])),
         ("also before another line", lead([V1, V2, Hk, V1, V2, O, V1, V2, Hk]))),
        ("I4-c", "a longer setup returned verbatim, or a shorter one",
         ("longer", lead([V1, Vlong, Hk, V1, Vlong, Hk])), ("shorter", lead([V1, V2, Hk, V1, V2, Hk]))),
    ]


def i5_pairs():
    w = "the reporter who the senator attacked admitted the error".split()
    st = [60, 64, 67, 60, 64, 67, 60, 64, 60]
    reg = [(0, 0, "major")]
    co = lambda p, words=w: round(sum(x["CO"] for x in i5.avoid(i5._line(words, p, 0), reg, [[0]])["per_line"]), 3)
    tsum = lambda p, words=w: round(sum(x["T_sum"] for x in i5.avoid(i5._line(words, p, 0), reg, [[0]])["per_line"]), 3)
    av = lambda p, words=w: i5.avoid(i5._line(words, p, 0), reg, [[0]])["AVOID"]
    w2 = "the reporter who attacked the senator admitted the error".split()
    return [
        ("I5-a", "same words, the same notes in the line: F# and C swapped between 'admitted' (cost 3) and the next 'the' (cost 0)",
         ("F# on 'the'", co(st[:6] + [60, 66] + st[8:])), ("F# on 'admitted'", co(st[:6] + [66, 60] + st[8:])),
         "CO, lower kept (tonal total held: %s and %s)" % (tsum(st[:6] + [60, 66] + st[8:]), tsum(st[:6] + [66, 60] + st[8:]))),
        ("I5-b (reported apart: colour added, the main effect)", "same words; the out-of-key note on 'admitted', or that note brought into the key",
         ("in key", co(st)), ("out of key", co(st[:6] + [66] + st[7:])), "not counted: the tonal total differs"),
        ("I5-c", "same notes (F# on the seventh word); the words an object-extracted or a subject-extracted clause",
         ("subject-extracted", round(av(st[:6] + [66] + st[7:], w2), 3)),
         ("object-extracted", round(av(st[:6] + [66] + st[7:], w), 3)), "AVOID, higher kept"),
    ]


def i6_pairs():
    import random
    reg = [(0, 0, "major")]
    W = {"a": [60, 62, 64], "b": [65, 67, 69], "c": [71, 61, 66]}
    rng = random.Random(1)
    order = [rng.choice("abc") for _ in range(24)]
    song = i6._song([W[x] for x in order])
    flat = [n["midi"] for n in song]
    shifted = [{"midi": p, "line": (k + 1) // 3} for k, p in enumerate(flat)]
    # every line made to end on the degree that begins the next: the boundary becomes predictable
    glued = [W[x] + [W[y][0]] for x, y in zip(order, order[1:] + order[:1])]
    g = i6._song(glued)
    return [
        ("I6-a", "the same notes, lines drawn at the tune's seams or one note across them",
         ("at the seams", round(i6.align(song, reg)["ALIGN"], 3)), ("across", round(i6.align(shifted, reg)["ALIGN"], 3))),
        ("I6-b", "each line ends on its own last note, or reaches for the next line's first note before the break",
         ("own end", round(i6.align(song, reg)["ALIGN"], 3)), ("reaching", round(i6.align(g, reg)["ALIGN"], 3))),
    ]


def i7_pairs():
    L = lambda o: [{"onset": x, "line": 0} for x in o]
    lv = [1.0]                     # the declared beat only (mended 15 Dec)
    ce = lambda o: round(i7.song_ce_levels(L(o), lv)["CE"], 3)
    strong = [0, 0.5, 1, 2, 2.5, 3, 4, 4.5, 5, 6, 6.5, 7]
    return [
        ("I7-a", "the same rhythm on the beat or pushed an eighth early throughout",
         ("on the beat", ce(strong)), ("pushed early", ce([o - 0.5 for o in strong[1:]] + [7.0]))),
        ("I7-b", "a straight line, or the same line with two anticipations",
         ("straight", ce([0, 1, 2, 3, 4, 5, 6, 7])), ("two anticipations", ce([0, 1, 1.5, 3, 4, 5, 5.5, 7]))),
        ("I7-c (the decisive pair against Witek)", "a straight line, or the tresillo (3+3+2) each bar",
         ("straight", ce([0, 1, 2, 3, 4, 5, 6, 7])), ("tresillo", ce([0, 1.5, 3, 4, 5.5, 7]))),
    ]


def i8_pairs():
    reg = [(0, 0, "major")]
    A, B = [60, 62, 64, 62], [64, 65, 67, 60]
    CL = ([60, 62, 60], "home")    # the section's closing line, left out of every pair (mended 15 Dec)
    def fit(lines):
        v = i8.rhyme_fit(i8._song(lines + [CL]), reg)["RHYME_FIT"]
        return "no reading" if v is None else round(v, 3)
    w = ["night", "door", "light", "more"]
    return [
        ("I8-a", "ABAB rhymes: the third line's cadence like the first line's, or like the second's",
         ("like the first", fit([(A, w[0]), (B, w[1]), (A, w[2]), (B, w[3])])),
         ("like the second", fit([(A, w[0]), (B, w[1]), (B, w[2]), (B, w[3])]))),
        ("I8-b", "the same four cadences (A B A B); the third line's last word rhymes with the first, or does not",
         ("rhymes", fit([(A, w[0]), (B, w[1]), (A, w[2]), (B, w[3])])),
         ("does not", fit([(A, w[0]), (B, w[1]), (A, "rain"), (B, w[3])]))),
    ]


if __name__ == "__main__":
    for name, what, a, b, *rule in i4_pairs() + i5_pairs() + i6_pairs() + i7_pairs() + i8_pairs():
        print(f"{name}: {what}\n   {a[0]} {a[1]}   |   {b[0]} {b[1]}   {rule[0] if rule else ''}")
