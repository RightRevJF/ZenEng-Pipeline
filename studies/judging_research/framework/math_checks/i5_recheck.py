"""Judging research, 15 Dec 2026 02:17 pass: second reading of I5 as mended (18:44) and re-based on CO_C (22:31).
Made-up lines only. Imports test songs' i5_share.py read-only from a worktree of origin/main."""
import random, sys
sys.path.insert(0, "/home/claude/mainro/studies/invariance")
import i5_share as I
I.selftest()
words = "the reporter who the senator attacked admitted the error".split()
S = I.syntactic_costs(words)
reg = [(0, 0, "major")]
stable = [60, 64, 67, 60, 64, 67, 60, 64, 60]
def rd(p): return I.avoid(I._line(words, p, 0), reg, [[0]])
print("S per word:", list(zip(words, S)), " mean S", round(sum(S)/len(S), 3))

b = rd(stable)["per_line"][0]
print("1. identity CO_C = CO - E:", round(b["CO_C"], 6), round(b["CO"] - b["E"], 6))
for name, k in [("the (2nd)", 3), ("the (3rd)", 7), ("who", 2)]:
    p = stable[:k] + [66] + stable[k+1:]
    r = rd(p)["per_line"][0]
    print(f"2. F# added on '{name}' (S={S[k]}): CO {b['CO']:.3f} -> {r['CO']:.3f};  CO_C {b['CO_C']:.3f} -> {r['CO_C']:.3f}  (lower CO_C is kept)")

# 3. every one-note change of the stable setting (words held): sign of CO_C vs CO
random.seed(1)
agree = dis = coc_only = 0; prefer_more_colour = n_colour = 0
for k in range(len(words)):
    for m in range(55, 72):
        if m == stable[k]: continue
        p = stable[:k] + [m] + stable[k+1:]
        r = rd(p)["per_line"][0]
        dco, dcoc = r["CO"] - b["CO"], r["CO_C"] - b["CO_C"]
        dT = I.tonal_cost(m, 0, "major") - I.tonal_cost(stable[k], 0, "major")
        if abs(dco) < 1e-12 and abs(dcoc) > 1e-12: coc_only += 1
        elif dco * dcoc > 0: agree += 1
        elif dco * dcoc < 0: dis += 1
        if dT > 1e-9:
            n_colour += 1
            if dcoc < -1e-12: prefer_more_colour += 1
print(f"3. one-note changes (words held): CO and CO_C agree {agree}, disagree {dis}, CO_C moves with CO still {coc_only}")
print(f"   of {n_colour} changes that ADD tonal cost, CO_C reads the coloured side as better in {prefer_more_colour}")

# 4. the same notes and words, the section broken into two lines instead of one: CO_C changes
p = stable[:6] + [66] + stable[7:]
one = I.avoid(I._line(words, p, 0), reg, [[0]])["CO_C"]
two_notes = I._line(words[:6], p[:6], 0) + [dict(n, word_id=(1, n["word_id"][1])) for n in I._line(words[6:], p[6:], 1)]
two = I.avoid(two_notes, reg, [[0, 1]])["CO_C"]
print(f"4. F# on 'admitted', one line {one:.3f}; the same words and notes broken after 'attacked' {two:.3f}")
