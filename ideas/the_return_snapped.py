"""Research vectors, 25 Dec (OPEN_QUESTIONS 10): the return by SNAPPED intervals. Each note, as it is heard, is snapped
to the nearest pitch class heard so far if within 20 cents (octave kept); a note far from every class heard so far
starts a new class at its own cents. Figures are compared by the intervals between snapped notes (within 2 x 20 cents,
for the raw case) and by their length kinds. One-way: nothing ahead is used, and a class once placed never moves.
Run clean on songs 1-7 and through the singings of the_return_cents_noise. Touches no wrapper."""
import io, contextlib, math, statistics as st
with contextlib.redirect_stdout(io.StringIO()):
    from one_page_check import kinds
    from the_return import K
    from the_return_cents import cut_with_return_cents, ends_of, TOL
    from the_return_cents_noise import sing, flat, steps_ends, W
    from one_way_frame import song1, song2, song4, song5, song6, song7
def snap_one_way(notes):
    heard, out = [], []
    for d, c, r in notes:
        pc = c % 1200; best = None
        for h in heard:
            dist = min(abs(pc - h), 1200 - abs(pc - h))
            if dist <= TOL and (best is None or dist < best[0]): best = (dist, h)
        if best is None: heard.append(pc); out.append((d, c, r))
        else:
            h = best[1]; k = round((c - h) / 1200); out.append((d, h + 1200 * k, r))
    return out
def snap_mean(notes, radius):
    cls, out = [], []   # [sum_pc, n]
    for d, c, r in notes:
        pc = c % 1200; best = None
        for i, (sm, n) in enumerate(cls):
            h = sm / n; dist = min(abs(pc - h), 1200 - abs(pc - h))
            if dist <= radius and (best is None or dist < best[0]): best = (dist, i)
        if best is None: cls.append([pc, 1]); out.append((d, c, r)); continue
        i = best[1]; h = cls[i][0] / cls[i][1]
        # keep the mean on the same side of 0/1200
        pcu = pc if abs(pc - h) <= 600 else (pc + 1200 if pc < h else pc - 1200)
        cls[i][0] += pcu; cls[i][1] += 1; h2 = cls[i][0] / cls[i][1]
        out.append((d, h2 + 1200 * round((c - h2) / 1200), r))
    return out
def cut_with_return_snapped(notes): return cut_with_return_cents(snap_one_way(notes))
if __name__ == "__main__":
    songs = (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7))
    print("clean (sung within +-12 cents, seed 1): lines found - steps (whole-tune) / cents / snapped")
    for name, s in songs:
        sc = flat(sing(s, 0, 1))
        print(f"song {name}: {len(steps_ends(sing(s, 0, 1)))} / {len(cut_with_return_cents(sc)[0])} / {len(cut_with_return_snapped(sc)[0])}")
    print("\nsingings agreeing with the clean ends, of 10 each: cents / steps / snapped")
    print("song   " + "  ".join(f"  +-{w:>2}c   " for w in W))
    for name, s in songs:
        bc = cut_with_return_cents(flat(sing(s, 0, 1)))[0]; bs = steps_ends(sing(s, 0, 1)); row = []
        for w in W:
            kc = ks = kn = 0
            for seed in range(1, 11):
                sc = sing(s, w, seed); f = flat(sc)
                kc += cut_with_return_cents(f)[0] == bc; kn += cut_with_return_snapped(f)[0] == bc
                try: ks += steps_ends(sc) == bs
                except Exception: pass
            row.append(f"{kc:>2}/{ks:>2}/{kn:<2}  ")
        print(f"{name:6s} " + "  ".join(row))
    print("\nvariant: classes as running means; a new class only beyond R cents (one-way still). Agreeing of 10:")
    for R in (20, 50):
        for name, s in (("4", song4), ("7", song7)):
            bc = cut_with_return_cents(flat(sing(s, 0, 1)))[0]
            row = [sum(cut_with_return_cents(snap_mean(flat(sing(s, w, seed)), R))[0] == bc for seed in range(1, 11)) for w in W]
            print(f"  R {R}, song {name}: " + "  ".join(f"+-{w}c {k:>2}" for w, k in zip(W, row)))
