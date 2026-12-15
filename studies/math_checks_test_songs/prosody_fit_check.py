"""Test songs' check of PROSODY_FIT (PR03 as studies/bench/pr03.py codes it on luthier-v8-stage1), 15 Dec 2026.
Made-up lines only; no song read. Uses pr03.py's own assign_s and read_line (copied from the branch to /tmp by the
command in the check page), on syllables built by hand: on and dur in ticks (12 a quarter), 4/4, bar 48 ticks."""
import sys
sys.path.insert(0, "/tmp")
import pr03 as P


def line(sylls):
    """sylls: [(text, word index, stress, content, on, dur, midi)]"""
    out = []
    for t, w, st, c, on, d, m in sylls:
        out.append(dict(text=t, word=w, stress=st, content=c, on=on, dur=d, midi=m, bar=on // 48, w=P.weight(on % 48, 48, False)))
    return out


def read(sylls):
    L = line(sylls); P.assign_s(L); r = P.read_line(L)
    return {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k != "bars"}


# "I walked along the river home": stresses on WALKED, -LONG, RI-, HOME; nucleus HOME (last content word)
WORDS = [("I", 0, False, False), ("walked", 1, True, True), ("a", 2, False, False), ("long", 2, True, True), ("the", 3, False, False),
         ("ri", 4, True, True), ("ver", 4, False, True), ("home", 5, True, True)]
ON = [42, 48, 60, 72, 84, 96, 108, 120]; DUR = [6, 12, 12, 12, 12, 12, 12, 12]   # stresses on downbeats and mid-bar beats


def with_pitches(ps, durs=DUR, ons=ON, words=WORDS):
    return [(t, w, st, c, on, d, m) for (t, w, st, c), on, d, m in zip(words, ons, durs, ps)]


if __name__ == "__main__":
    # A. the same rhythm; the stressed syllables' pitches fall across the line (speech's declination, PR03's forbid 4
    #    asks for it) or climb to the end (forbid 4 marks it)
    fall = [62, 69, 64, 67, 62, 65, 62, 62]
    climb = [62, 62, 60, 64, 60, 67, 62, 69]
    print("A. declining:", read(with_pitches(fall)))
    print("   climbing: ", read(with_pitches(climb)))
    # B. a feminine ending: "...the river" (last content word RI-ver, nucleus RI-), the line's last syllable -ver
    #    held long as speech lengthens a phrase's last syllable, or the stressed RI- held long instead
    W2 = WORDS[:7]; on2 = ON[:7]
    fem_end_long = read(with_pitches([62, 67, 64, 66, 62, 64, 62], [6, 12, 12, 12, 12, 12, 36], on2, W2))
    fem_ri_long = read(with_pitches([62, 67, 64, 66, 62, 64, 62], [6, 12, 12, 12, 12, 36, 12], on2, W2))
    print("B. last syllable held (speech's final lengthening):", fem_end_long)
    print("   stressed RI- held instead:                     ", fem_ri_long)
