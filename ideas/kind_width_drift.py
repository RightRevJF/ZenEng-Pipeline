"""Research vectors, 26 Dec (OPEN_QUESTIONS 4): the width of a kind of length under a drifting tempo. On songs 1-7
under the four tempi of the_cut_after_tempo, the number of length kinds found is counted at h = 0.1, 0.25 and 0.4
octave, from the raw lengths and from the lengths against the tracked beat (the_beat_window.tracked_by_gaps). The songs
are written with 2 or 3 kinds. Touches no wrapper, runs on no instrument."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from one_page_check import kinds
    from the_beat_window import tracked_by_gaps
    from the_cut_after_tempo import DRIFTS, drifted
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
TEMPI = [("steady", lambda x: 1.0)] + list(DRIFTS.items())
print("kinds found (written kinds in brackets): raw lengths / against the tracked beat, at h = 0.1, 0.25, 0.4 octave")
for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
    base = flat(sing(s, 0, 1)); written = len({d for d, _, _ in base}); cells = []
    for k, f in TEMPI:
        n = drifted(base, f); raw = [d for d, _, _ in n]; P = tracked_by_gaps(n); rel = [d / p for d, p in zip(raw, P)]
        cells.append(f"{k.split()[0]}: " + " ".join(f"{len(kinds(raw, h))}/{len(kinds(rel, h))}" for h in (0.1, 0.25, 0.4)))
    print(f"song {name} [{written}]: " + "; ".join(cells))
