"""Judging research's third check of I8, as mended 15 Dec 10:39 (test songs: each rhyme group's closing line left out).
Made-up lines and songs only; test songs' code read-only from a worktree of origin/main (i8_rhyme.py blob checked below).
No song, no P1 record and no rated record is read.  Run: python3 i8_third.py"""
import subprocess, sys
sys.dont_write_bytecode = True
MAINRO = "/home/claude/mainro/studies/invariance"
B = subprocess.run(["git", "hash-object", MAINRO + "/i8_rhyme.py"], capture_output=True, text=True).stdout.strip()
print("i8_rhyme.py blob", B)
sys.path.insert(0, MAINRO)
import i8_rhyme as I8   # noqa: E402
REG = [(0, 0, "major")]
I8.selftest()
a_end = [60, 62, 64, 62]; x_end = [64, 65, 67, 64]; home = [64, 62, 60]; c_end = [60, 64, 67, 65]
F = lambda lines: I8.rhyme_fit(I8._song(lines), REG)["RHYME_FIT"]
print("\n1. the 10:27 fault: XAXA XBXB (eight lines, one section)")
sec = lambda l4, l8: [(x_end, "day"), (a_end, "night"), (x_end, "rain"), (l4, "light"), (x_end, "road"), (a_end, "door"), (x_end, "home"), (l8, "more")]
print("   lines 4 and 8 home (two periods):", F(sec(home, home)))
print("   lines 4 and 8 on degree 2 (never home):", F(sec(a_end, a_end)))
print("2. ABAB ABAB (eight lines), the A and C rhymes' first lines matched or not")
ab = lambda l3, l7, l4, l8: [(a_end, "night"), (x_end, "door"), (l3, "light"), (l4, "more"), (a_end, "day"), (x_end, "home"), (l7, "way"), (l8, "roam")]
print("   rhymes' cadences matched, closes home:", F(ab(a_end, a_end, home, home)))
print("   rhymes' cadences matched, never home:", F(ab(a_end, a_end, a_end, a_end)))
print("   rhymes' cadences crossed, closes home:", F(ab(c_end, c_end, home, home)))
print("   rhymes' cadences crossed, never home:", F(ab(c_end, c_end, a_end, a_end)))
print("3. AABA (four lines): the first pair read, the close left out")
print("   matched:", F([(a_end, "night"), (a_end, "light"), (x_end, "door"), (home, "bright")]),
      " crossed:", F([(a_end, "night"), (c_end, "light"), (x_end, "door"), (home, "bright")]))
print("4. AABB (couplets): no reading, as stated:", F([(a_end, "night"), (a_end, "light"), (x_end, "door"), (home, "more")]))
print("5. a rhyme left unanswered at the section's end (ABCA... ABAC): its group never closes",
      F([(a_end, "night"), (x_end, "door"), (a_end, "light"), (c_end, "tree")]))
print("6. ABBA (four lines): the inner B pair is read (the A pair holds the close)")
print("   B matched:", F([(x_end, "night"), (a_end, "door"), (a_end, "more"), (home, "light")]),
      " B crossed:", F([(x_end, "night"), (a_end, "door"), (c_end, "more"), (home, "light")]))
print("7. AABA with an unrhymed third line written as the page's example: AA's group closes at line 2, so no rhyme pair is left")
print("   AAXA:", F([(a_end, "night"), (a_end, "light"), (x_end, "door"), (a_end, "bright")]), " AABX:", F([(a_end, "night"), (a_end, "light"), (x_end, "door"), (home, "tree")]))
