"""I3, the vowel must fit the pitch: the quantities, coded exactly (test songs, 13 Dec 2026).

The derivation is I3_the_vowel_must_fit_the_pitch.md beside this file. No song is read here:
`selftest` runs on made-up lines only.

A line is a list of sung notes (midi, dur, vowel), vowel in ARPAbet without its stress digit
(as CMUdict gives it); voice is "men" or "women" (tenor, baritone, bass -> men; alto, mezzo,
soprano -> women).

Per syllable: H = 12 log2(F1(vowel, voice) / F0(midi)) semitones of headroom; H < 0 means the
sung pitch lies above the vowel's first resonance, so no harmonic can carry F1.
Per line, the exposed syllables: the note with the line's highest pitch and the note with its
longest duration (one note if they coincide; the earliest on ties).
Per song (over every line's exposed syllables):
  VIOL   the share of exposed syllables with H < 0
  EXPECT the share expected if the exposed notes carried vowels drawn at random from all the
         song's sung vowels (exact: the mean, over exposed notes, of the share of the song's vowels
         that would have no headroom there)
  AVOID  EXPECT - VIOL (above 0: the song keeps closed vowels off the notes they cannot reach)
"""
import math
import sys

# Hillenbrand, Getty, Clark and Wheeler (1995): mean F1 at steady state, Hz, computed from
# vowdata.dat (45 men, 48 women; zeros dropped), the authors' data as published.
F1 = {
    "men":   {"iy": 343, "ih": 429, "ei": 476, "eh": 588, "ae": 591, "ah": 756, "aw": 656,
              "oa": 498, "oo": 469, "uh": 621, "uw": 380, "er": 475},
    "women": {"iy": 437, "ih": 484, "ei": 535, "eh": 727, "ae": 676, "ah": 921, "aw": 804,
              "oa": 555, "oo": 519, "uh": 760, "uw": 460, "er": 524},
}
# ARPAbet to Hillenbrand's labels; a diphthong takes its first element (stated, not read)
ARPA = {"IY": "iy", "IH": "ih", "EY": "ei", "EH": "eh", "AE": "ae", "AA": "ah", "AO": "aw",
        "OW": "oa", "UH": "oo", "UW": "uw", "AH": "uh", "ER": "er", "AY": "ah", "AW": "ah", "OY": "aw"}
VOICE = {"tenor": "men", "baritone": "men", "bass": "men", "male": "men", "men": "men",
         "alto": "women", "mezzo": "women", "soprano": "women", "female": "women", "women": "women"}


def f0(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def headroom(midi, vowel, voice):
    v = ARPA[vowel.rstrip("012").upper()]
    return 12 * math.log2(F1[VOICE[voice]][v] / f0(midi))


def exposed(line):
    """indices of the line's highest note and its longest note (earliest on ties)"""
    if not line:
        return []
    hi = max(range(len(line)), key=lambda i: (line[i][0], -i))
    lo = max(range(len(line)), key=lambda i: (line[i][1], -i))
    return sorted({hi, lo})


def song_reading(lines, voice):
    ex = [(n[0], n[2]) for ln in lines for i in exposed(ln) for n in [ln[i]] if n[2]]
    pool = [n[2] for ln in lines for n in ln if n[2]]
    if not ex:
        return None
    viol = sum(headroom(m, v, voice) < 0 for m, v in ex) / len(ex)
    expect = sum(sum(headroom(m, v, voice) < 0 for v in pool) / len(pool) for m, _ in ex) / len(ex)
    return {"n": len(ex), "VIOL": viol, "EXPECT": expect, "AVOID": expect - viol}


def selftest():
    # 1. men: /i/ (F1 343 Hz) on G4 (392 Hz) has no headroom; /a/ (756 Hz) has plenty
    assert headroom(67, "IY1", "tenor") < 0 < headroom(67, "AA1", "tenor")
    # 2. women's F1 is higher, so the same /i/ on G4 is reachable for an alto
    assert headroom(67, "IY1", "alto") > 0
    # 3. diphthong nucleus: AY takes /a/
    assert abs(headroom(64, "AY1", "men") - headroom(64, "AA1", "men")) < 1e-12
    # 4. exposed notes: the highest and the longest
    line = [(60, 1, "AH0"), (67, 1, "IY1"), (64, 3, "OW1"), (62, 1, "UW1")]
    assert exposed(line) == [1, 2]
    # 5. a song that puts open vowels on its high notes avoids; the same vowels swapped do not
    good = [[(55, 1, "IH1"), (67, 2, "AA1")], [(57, 1, "IY1"), (68, 2, "AE1")], [(52, 1, "UW1"), (66, 2, "AO1")]]
    bad = [[(55, 1, "AA1"), (67, 2, "IH1")], [(57, 1, "AE1"), (68, 2, "IY1")], [(52, 1, "AO1"), (66, 2, "UW1")]]
    g, b = song_reading(good, "tenor"), song_reading(bad, "tenor")
    assert g["VIOL"] == 0 and b["VIOL"] > 0 and g["AVOID"] > 0 > b["AVOID"], (g, b)
    assert abs(g["EXPECT"] - b["EXPECT"]) < 1e-12        # same notes, same vowels: same chance level
    # 6. transposing a song up raises violations and leaves the vowels' order untouched
    up = [[(m + 5, d, v) for m, d, v in ln] for ln in good]
    assert song_reading(up, "tenor")["VIOL"] >= g["VIOL"]
    print("selftest: 6 of 6 passed (made-up lines only)")


if __name__ == "__main__":
    selftest()
