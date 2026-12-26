"""Research vectors, Job B, 25 Dec: the gap of JOB_B_online_signs worked one way. open_load.py makes a line's end
certain by its cue (long note, silence, return, reset) whatever has been learned. Here the end is certain by its cue
only if the learned chance at its last note (online_signs, absences counted) is at least one half, more likely than not;
otherwise the line is held on until the next line's end is certain. Held H and the uncertain-end time U are compared.
One half is not tuned: it is the point at which an end becomes more likely than not. Made-up songs only."""
import io, contextlib, re
import online_signs as OS
from open_load import load
from one_page_check import song1, song2, song4
def chances(song):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): OS.run(song, "x")
    return [float(m) for m in re.findall(r"chance it ends here ([0-9.]+)", buf.getvalue())]
def held_by_chance(song, tempo=120.0):
    out, stz, H, om, pk, lag, Ts = load(song, tempo); ch = chances(song); sec = 60 / tempo
    commit = [o[2] for o in out]
    for i in range(len(out) - 2, -1, -1):
        if ch[i] < 0.5: commit[i] = commit[i + 1]                   # not yet more likely than not: held on
    groups = [(o[0], c) for o, c in zip(out, commit)] + stz
    Hc = sum(c - s for s, c in groups) * sec; Uc = sum(max(0.0, c - o[1]) for o, c in zip(out, commit)) * sec
    return H, lag, Hc, Uc, ch
for name, s in (("song 1", song1), ("song 2", song2), ("song 4", song4), ("song 5", OS.song5)):
    H, U, Hc, Uc, ch = held_by_chance(s)
    held_on = [i + 1 for i, c in enumerate(ch[:-1]) if c < 0.5]
    print(f"{name}: by cue H {H:.1f} slot-s, U {U:.1f} s | by learned chance H {Hc:.1f} slot-s, U {Uc:.1f} s; lines held on {held_on}")
