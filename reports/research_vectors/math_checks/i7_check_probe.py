import sys
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else ".")
from i7_clock import song_ce, accents
def ce(ons): return song_ce([{"onset": o, "line": 0} for o in ons], 1)["CE"]
cases = {
 "even eighths (a run: ends accented)": [k * 0.5 for k in range(16)],
 "even sixteenths": [k * 0.25 for k in range(32)],
 "even triplet eighths": [k / 3 for k in range(24)],
 "sixteenths, every beat struck, off-beat sixteenths between": sorted({b + x for b in range(8) for x in (0, 0.75)}),
 "eighths, every beat struck, off-beat eighths between": sorted({b + x for b in range(8) for x in (0, 0.5)}),
}
for k, v in cases.items():
    a = accents(v)
    print(f"{k:60s} CE {ce(v):.3f}; accented {sum(a)} of {len(a)}")
