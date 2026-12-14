"""Judging research, 14 Dec 2026: checking I3's steps (I3 and i3_vowel.py on main at 4389c039).

Usage: python3 -I i3_check.py <path to i3_vowel.py as committed on main>
Made-up lines only; no song is read.
 A. Step 3's chance level pools every sung vowel, stressed or not, and maps unstressed AH (schwa)
    to Hillenbrand's /uh/ (F1 621 Hz, men). Exposed notes carry stressed syllables (prosody), so
    EXPECT mixes "which vowel" with "stressed or not". Two settings of the same stressed words on the
    same notes, differing only in how many unstressed schwas the lines carry, are compared.
 B. Falsifier 1 counts pairs that differ at the place "in an exposed syllable's pitch or vowel".
    Where only the pitch differs, the side with the lower note has the greater H whatever the vowel:
    the reading is then "lower is kept", not vowel fit.
"""
import importlib.util
import sys

spec = importlib.util.spec_from_file_location("i3", sys.argv[1])
i3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(i3)

# A. a tenor; each line ends on its high, long, stressed syllable with /i/ (the rhyme "free / me / see")
peak = [(67, 2, "IY1"), (68, 2, "IY1"), (67, 2, "IY1")]
lean = [[(60, 1, "EH1"), (62, 1, "AE1"), peak[i]] for i in range(3)]
padded = [[(60, 1, "EH1"), (58, 0.5, "AH0"), (59, 0.5, "AH0"), (62, 1, "AE1"), (60, 0.5, "AH0"), peak[i]] for i in range(3)]
for name, song in (("lean (no unstressed syllables)", lean), ("padded (three schwas a line)", padded)):
    r = i3.song_reading(song, "tenor")
    print(f"A. {name}: VIOL {r['VIOL']:.3f}, EXPECT {r['EXPECT']:.3f}, AVOID {r['AVOID']:+.3f}")
stressed_only = [[n for n in ln if not n[2].endswith("0")] for ln in padded]
r = i3.song_reading(stressed_only, "tenor")
print(f"A. padded, chance taken over stressed syllables only: EXPECT {r['EXPECT']:.3f}, AVOID {r['AVOID']:+.3f}")
print(f"A. F1 used for AH0 (schwa), men: {i3.F1['men'][i3.ARPA['AH']]} Hz (Hillenbrand /uh/, the stressed vowel of 'cup')")

# B. one place, the same word ("free", /i/), the kept side a tone lower
for side, midi in (("set aside, G4", 67), ("kept, F4", 65)):
    print(f"B. {side}: H = {i3.headroom(midi, 'IY1', 'tenor'):+.2f} semitones")
print("B. any pair whose only difference is the pitch moves H by exactly the interval, so it reads 'lower is kept'")
