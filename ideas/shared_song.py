"""Research vectors, Job B, 25 Dec: joins on shared made-up songs, not judgements. The other windows' scripts are
copied READ-ONLY to /tmp (from origin/main and origin/formulas) and run there; nothing of theirs is changed.
 1. test songs' unit learner (unit_learner_check.run) on my song 1, each (pitch, length) note a letter, my lines as strings;
 2. formulas' plain listener (shared_reading_check.read, bar tried at 1, 2, 4) on my song 1's pitches;
 3. my listener on test songs' JOB_B song ('abcd abce fgfg fgfh abcd abci fgfg fgfd': letters as pitches, equal
    lengths, one stream, lines found by the return), beside their own reading.
Made-up songs only."""
import os, subprocess, sys, io, contextlib
R = os.path.dirname(os.path.abspath(__file__)); TS, FM = "/tmp/rv_ts", "/tmp/rv_fm"
def fetch(ref, path, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, "w").write(subprocess.run(["git", "-C", R, "show", f"{ref}:{path}"], capture_output=True, text=True, check=True).stdout)
for f in ("unit_learner_check", "retrieval_check"):
    fetch("origin/main", f"studies/math_checks_test_songs/ideas/{f}.py", f"{TS}/{f}.py")
for f in ("plain_listener_check", "shared_reading_check"):
    fetch("origin/formulas", f"reports/formulas/ideas/{f}.py", f"{FM}/{f}.py")
sys.path[:0] = [TS, FM]
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as U, shared_reading_check as S
from one_page_check import song1, check
from found_lines import cut
from the_return import cut_with_return
# 1. test songs' learner on my song 1
alpha = {}; lines = ["".join(alpha.setdefault((d, p), chr(97 + len(alpha))) for d, p in ln) for ln, r in song1]
out, Ks = U.run(lines); paid = sum(c for _, c, _ in out)
print(f"1. test songs' unit learner on my song 1: lines {lines}; paid {paid} units; per line {[c for _, c, _ in out]}")
# 2. formulas' plain listener on my song 1's pitches
notes = [p for ln, r in song1 for d, p in ln]
for p in (1, 2):
    r = S.read(notes, p); print(f"2. formulas' plain listener on my song 1's pitches, bars of {p}: Paid {r['paid']:.1f}; Learned {r['learned']:.1f}; understood {r['und']:.1f}; rote {r['rote']:.1f}")
# 3. my listener on test songs' song
ts = "abcd abce fgfg fgfh abcd abci fgfg fgfd".replace(" ", "")
stream = [(1.0, ord(c) - 96, 0.0) for c in ts]
lines3, why = cut_with_return(stream)
print(f"3. my listener on test songs' JOB_B song: {len(lines3)} lines, lengths {[len(l) for l, r in lines3]}, ended by {why}")
check(lines3, "test songs' JOB_B song, read by research vectors")
print("   (test songs' own reading of the same song, from their ONE_PAGE: open load 2 slots, paid 55, taught 47)")
# 4. formulas' three made-up songs (BUILD_the_ledger, BUILD_2, their third song), read by my listener: one stream of
#    equal notes, lines found by the return; then the rest by my open load (the_ear_check.ear). Formulas' own readings
#    are quoted from their ONE_PAGE and coord posts, beside mine.
from the_ear_check import ear
G, T_, B_, R_ = [1, 2, 4, 3], [4, 3, 1, 2], [3, 4, 2, 1], [2, 1, 3, 4]
F = {"G": G, "T": T_, "B": B_, "R": R_}
fsongs = [("formulas' first song", "GTGTBRGTBRBRGTGG", "rest 2, stops on 3 (off its rest)"),
          ("formulas' second song (A A C A A D C A, D = T T)", "GTGTBRGTGTTTBRGT", "rest taught clearly (1.02) and stopped on"),
          ("formulas' third song (A A C A C E A F)", "GTGTBRGTBRGRGTBT", "stops on its taught rest (chosen by their two readings)")]
for name, bars, theirs in fsongs:
    stream4 = [(1.0, p, 0.0) for c in bars for p in F[c]]
    lines4, why4 = cut_with_return(stream4)
    print(f"==== {name}: {len(lines4)} lines {[len(l) for l, r in lines4]}")
    with contextlib.redirect_stdout(io.StringIO()) as buf: check(lines4, name)
    keep = [l for l in buf.getvalue().splitlines() if l.startswith(("open load", "rules", "account", "arrow"))]
    print("   " + "\n   ".join(keep))
    ear(lines4, name + ", the rest by my open load")
    print(f"   formulas' own reading: {theirs}")
# 5. test songs' unit learner on my songs 4 and 5 (each distinct length-and-pitch note a letter; my lines as its lines)
from one_page_check import song4
from online_signs import song5
for name, s, mine in (("song 4", song4, "my rules 11 for 42 notes; account 57 of 126 bits"), ("song 5", song5, "")):
    alpha = {}; lines = ["".join(alpha.setdefault((d, p), chr(97 + len(alpha))) for d, p in ln) for ln, r in s]
    out, Ks = U.run(lines)
    print(f"5. test songs' unit learner on my {name}: lines {lines}; paid {sum(c for _, c, _ in out)} units; per line {[c for _, c, _ in out]}"
          + (f"   (mine: {mine})" if mine else ""))
