"""Research vectors, 25 Dec: does the tracked beat (level from the gaps, speed from the last 8 notes, rests as kinds;
the_beat_window.tracked_by_gaps) keep the_cut_after's results under a singer's pitch error? Steady tempo; songs 1-7
sung +-0..50 cents, ten singings each, as in the_cut_after. Touches no wrapper, runs on no instrument."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from the_cut_after import cut_after
    from the_beat_window import cut_window, tracked_by_gaps
    from the_return_cents_noise import sing, flat, W
    from one_way_frame import song1, song2, song4, song5, song6, song7
print("singings agreeing with the clean ends, of 10: whole-song beat (the_cut_after) / tracked beat")
print("song   " + "  ".join(f"+-{w:>2}c " for w in W))
for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
    base = cut_after(flat(sing(s, 0, 1)))[0]; row = []
    for w in W:
        ka = kt = 0
        for seed in range(1, 11):
            f = flat(sing(s, w, seed)); ka += cut_after(f)[0] == base; kt += cut_window(f, tracked_by_gaps)[0] == base
        row.append(f"{ka:>2}/{kt:<2} ")
    print(f"{name:6s} " + "  ".join(row))
