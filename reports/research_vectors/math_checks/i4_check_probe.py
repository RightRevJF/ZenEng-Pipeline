import sys; sys.path.insert(0, ".")
from i4_lead import _song, song_lead
title = ["hold", "on", "to", "me"]
V1 = ([60, 62, 64, 65, 67, 65, 64, 62], [1, 1, 1, 1, 2, 1, 1, 2], None)
HW = ["la", "la", "hold", "on", "to", "me"]
Hk = ([69, 71, 72, 71, 69, 67], [1, 1, 2, 1, 1, 2], HW)
# X: an 8-note setup, returned verbatim
SX = ([60, 64, 67, 69, 67, 65, 64, 67], [1, 1, 2, 1, 1, 1, 1, 2], None)
# Y: a 12-note setup, returned with its first 4 notes changed (a varied setup)
SY1 = ([60, 62, 60, 59] + SX[0], [1, 1, 1, 1] + SX[1], None)
SY2 = ([57, 55, 57, 59] + SX[0], [2, 1, 1, 2] + SX[1], None)
# Z: X's setup with every value doubled in length (same notes, same knowledge)
SZ = (SX[0], [d * 2 for d in SX[1]], None)
for name, a, b in (("X verbatim, 8 notes", SX, SX), ("Y varied start, 12 notes", SY1, SY2), ("Z = X written in doubled values", SZ, SZ)):
    r = song_lead(_song([V1, a, Hk, V1, b, Hk], title), title)["per"][0]
    print(f"{name:34s} lead {r['lead']:2d} notes, {r['lead_beats']:5.1f} beats; approach {r['approach']:2d} notes, {r['approach_beats']:5.1f} beats; LEAD share {r['LEAD']:.2f}")
