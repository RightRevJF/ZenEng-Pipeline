"""ONE_PAGE (judging research, 25 Dec 2026): every quantity of the proof system worked on the same eight made-up lines.

The eight lines are JOB_B's worked song, built as P2_A1_R1 in framework/P_proof_instruments/instruments.json
(line endings 5 2 5 1 6 4 2 1, 90 a minute, 5.33 s a line). The "system" read here is a STAND-IN, no window's:
  S0: STATE = JOB_B's open count (a line ending off degree 1 opens a slot, a line ending on 1 closes all);
      V = the held load, the time sum of open slots, in slot-seconds;
      CLOSE = "the last line heard ended on degree 1".
It is the toy of JOB_B section 3, used only to show what each proof quantity is and what its number would say.
Nothing of any window's system is read. Run: python3 one_page_check.py
"""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
INST = os.path.join(HERE, "..", "framework", "P_proof_instruments")
sys.path.insert(0, INST)
import ceiling as CE

I = json.load(open(os.path.join(INST, "instruments.json")))
A1 = next(s for s in I["P2_crossed"] if s["id"] == "P2_A1_R1")
G = dict(I["P3_generator"]); G.setdefault("q_final_on_1", 0.85); G.setdefault("q_other_on_1", 0.05)
SCALE = {0: 1, 2: 2, 4: 3, 5: 4, 7: 5, 9: 6, 11: 7}

def lines_of(s): return [ln for sec in s["sections"] for ln in sec["lines"]]
def degree(note, key=0): return SCALE[(int(note[1]) - 60 - key) % 12]
def line_secs(ln, bpm): return sum(d for d, _ in ln) * 60.0 / bpm

def open_counts(endings):
    s, out = 0, []
    for e in endings:
        s = 0 if e == 1 else s + 1
        out.append(s)
    return out

def since_last_one(endings):
    c, out = 0, []
    for e in endings:
        c = 0 if e == 1 else c + 1
        out.append(c)
    return out

def held_load(lines, bpm):
    ends = [degree(ln[-1]) for ln in lines]
    return sum(o * line_secs(ln, bpm) for o, ln in zip(open_counts(ends), lines))

L = lines_of(A1); bpm = A1["tempo_bpm"]
ends = [degree(ln[-1]) for ln in L]
oc = open_counts(ends)
print("A1 line endings:", ends, " line length s:", round(line_secs(L[0], bpm), 2))
print("open count after each line:", oc)
V = held_load(L, bpm)
print("held load V (slot-seconds): %.1f   last state: %d" % (V, oc[-1]))

# P1, a metamer edit: line 2 ends on 4 instead of 2 (the last note moved); declared state unchanged?
L2 = [list(map(list, ln)) for ln in L]; L2[1][-1][1] = 65
ends2 = [degree(ln[-1]) for ln in L2]
print("\nP1 metamer edit (line 2 ends on 4): endings", ends2, "open count", open_counts(ends2),
      "V %.1f" % held_load(L2, bpm), "-> row difference 0 for S0; a system whose verdict also reads the degree must declare a second number")

# P2: A1's row of the crossed table under R1..R4
row = []
for r in ("R1", "R2", "R3", "R4"):
    s = next(x for x in I["P2_crossed"] if x["id"] == "P2_A1_" + r)
    row.append(round(held_load(lines_of(s), s["tempo_bpm"]), 1))
print("\nP2 A1 under rhythms R1..R4, S0's V:", row, "(constant: S0 is blind to rhythm, so it passes cancellation trivially)")

# P3: the ideal listener's expectation on A1 that line t+1 ends a phrase, with G's numbers, at M = 3 and M = 8
flags = [e == 1 for e in ends]
print("\nP3 ideal P(line t+1 ends a phrase | heard t lines), G applied to A1 (A1 is not drawn from G; illustration):")
for M in (1, 3, 8):
    ps = [CE.ideal_p(flags[max(0, t - M):t], t, M, G) for t in range(1, 8)]
    print("  M=%d:" % M, [round(p, 2) for p in ps])
dp = [0.812, 0.935, 0.928, 1.388, 1.483, 1.571, 1.592, 1.592]   # selftest_output.txt, ceiling over the 240 G songs
print("  S0's CLOSE (last ending on 1) has d' 0.812 on the 240 G songs: eta = %.2f at M=1, %.2f against M=8"
      % ((0.812 / dp[0]) ** 2, (0.812 / dp[7]) ** 2))

# P5: two routes to one quantity on A1
r2 = since_last_one(ends)
print("\nP5 open count", oc, "vs lines since last ending on 1", r2, "agree on", sum(a == b for a, b in zip(oc, r2)), "of 8 (by construction here)")

# P6: line order reversed, and played backwards
Lr = L[::-1]; endr = [degree(ln[-1]) for ln in Lr]
Lb = [ln[::-1] for ln in L[::-1]]; endb = [degree(ln[-1]) for ln in Lb]
print("\nP6 reversed lines: endings", endr, "open", open_counts(endr), "V %.1f last %d" % (held_load(Lr, bpm), open_counts(endr)[-1]))
print("P6 played backwards: endings", endb, "open", open_counts(endb), "V %.1f last %d" % (held_load(Lb, bpm), open_counts(endb)[-1]))

# P4: constants of S0
print("\nP4 constants S0 sets: 0 fitted; told: home degree, the line as unit, 90 a minute (from the record)")
