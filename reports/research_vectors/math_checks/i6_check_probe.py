import sys, random
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else ".")
from i6_align import align, surprisals
reg = [(0, 0, "major")]
rng = random.Random(3)
# Lines of two kinds: a fixed 'word' line (certain inside), and a wandering line whose inside steps vary
fixed = [60, 64, 67, 72]
lines = []
for i in range(12):
    if i % 2 == 0:
        lines.append(fixed)
    else:
        lines.append([62] + [rng.choice([62, 65, 69, 71]) for _ in range(5)] + [62])
song = [{"midi": p, "line": li} for li, ps in enumerate(lines) for p in ps]
r = align(song, reg)
s = surprisals(song, reg)
starts = [j for j in range(1, len(song)) if song[j]["line"] != song[j - 1]["line"]]
local = sum(1 for j in starts if s[j] > s[j - 1] and (j + 1 >= len(s) or s[j] > s[j + 1]))
print(f"ALIGN (song-wide AUC) {r['ALIGN']:.3f}; line starts that are local surprisal peaks: {local} of {len(starts)}")
