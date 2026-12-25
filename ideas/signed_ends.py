"""Research vectors, Job B, 25 Dec: the signed-ends test of JOB_B_formulas_songs. Formulas' three made-up songs
again, with the last note of each LINE (A, C, ... as formulas wrote them: 8 notes) or of each BAR (4 notes) made twice
as long. My listener then cuts by long notes, and the rest is found by my open load. Does my rest move to formulas'?
Made-up songs only; formulas' readings quoted from their pages."""
import io, contextlib
from the_ear_check import ear
from found_lines import cut
G, T_, B_, R_ = [1, 2, 4, 3], [4, 3, 1, 2], [3, 4, 2, 1], [2, 1, 3, 4]
F = {"G": G, "T": T_, "B": B_, "R": R_}
fsongs = [("first", "GTGTBRGTBRBRGTGG", "rest 2; stops off it, on 3"),
          ("second", "GTGTBRGTGTTTBRGT", "rest taught clearly; stops on it"),
          ("third", "GTGTBRGTBRGRGTBT", "stops on its rest")]
for name, bars, theirs in fsongs:
    notes = [p for c in bars for p in F[c]]
    for every, label in ((8, "each line's last note long"), (4, "each bar's last note long")):
        stream = [((2.0 if (i + 1) % every == 0 else 1.0), p, 0.0) for i, p in enumerate(notes)]
        lines = cut(stream)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf): ear(lines, name)
        rest = [l.strip() for l in buf.getvalue().splitlines() if "rest r" in l][0]
        print(f"formulas' {name} song, {label}: {len(lines)} lines; {rest}   | formulas: {theirs}")
