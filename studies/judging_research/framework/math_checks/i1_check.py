"""I1 check (judging research, 13 Dec 2026): what locks I1's frame on one note, and what that does to step 7's exchange check.
Reads test songs' i1_frame.py from main at e223268b:
    git show e223268b:studies/invariance/i1_frame.py > i1_frame.py; python3 -I i1_check.py"""
import sys, random, itertools
sys.path.insert(0, ".")
import i1_frame as I
print("margin after one note, and after the tonic then that note (C major declared):")
for pc in (0, 2, 4, 5, 7, 9, 11):
    print(f"  pc {pc:2d}: one note M {I.margins([(60 + pc, 1.0)], 0, 'major')[0]:+.4f};  C then it: "
          + " ".join(f"{m:+.4f}" for m in I.margins([(60, 1.0), (60 + pc, 1.0)], 0, "major")))
rng = random.Random(7); dia = [0, 2, 4, 5, 7, 9, 11]; zero = 0; Ls = []
def spent(order):
    rd = I.region_reading([(60 + pc, 1.0) for pc in order], 0, "major")
    return None if rd["L"] is None else (sum(I.identity_bits(pc, 0, "major") for pc in order[:rd["L"]]), rd["L"])
for _ in range(200):                                                 # the same 200 openings as i1_frame.exchange_check (seed 7)
    ms = [rng.choice(dia) for _ in range(6)]
    vals = [s for s in (spent(p) for p in set(itertools.permutations(ms))) if s is not None]
    if not vals: continue
    zero += min(v[0] for v in vals) < 1e-9
    Ls.append(spent(sorted(ms, key=lambda pc: I.identity_bits(pc, 0, "major")))[1])
print(f"openings that can lock: {len(Ls)}; the best order spends 0 bits before the lock in {zero}; "
      f"stable-first's lock note (0-based): {dict(sorted((k, Ls.count(k)) for k in set(Ls)))}")
