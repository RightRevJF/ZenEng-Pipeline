"""Research vectors, 25 Dec (OPEN_QUESTIONS 10): the one cause applied to the return. Commit as early as the notes
allow, revise only by what comes after. Classes are running means with a new class beyond R = 50 cents, as in
the_return_snapped. At each note t the notes 0..t are re-snapped to the classes as they stand at t (nothing ahead is
used), and the cut is read again. An end once committed may be revised by later notes. The ends heard are the
last reading. Counted: how often an end committed at some t is later withdrawn or added (the cost of revising).
Touches no wrapper."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from the_return_cents import cut_with_return_cents
    from the_return_cents_noise import sing, flat, steps_ends, W
    from one_way_frame import song1, song2, song4, song5, song6, song7
R = 50.0
def classes_at(notes, R=R):
    cls = []
    for d, c, r in notes:
        pc = c % 1200; best = None
        for i, (sm, n) in enumerate(cls):
            h = sm / n; dist = min(abs(pc - h), 1200 - abs(pc - h))
            if dist <= R and (best is None or dist < best[0]): best = (dist, i)
        if best is None: cls.append([pc, 1]); continue
        i = best[1]; h = cls[i][0] / cls[i][1]
        cls[i][0] += pc if abs(pc - h) <= 600 else (pc + 1200 if pc < h else pc - 1200); cls[i][1] += 1
    return [sm / n for sm, n in cls]
def resnap(notes, cl):
    out = []
    for d, c, r in notes:
        h = min(cl, key=lambda h: min(abs(c % 1200 - h), 1200 - abs(c % 1200 - h)))
        out.append((d, h + 1200 * round((c - h) / 1200), r))
    return out
def cut_revised(notes):
    """returns the final ends, and two counts over the hearing: return-ends committed and later withdrawn (or found
    late, after a later note), and all ends so revised. The long-note and silence signs also re-read the partial song
    (its kinds and median change as notes come), so the second count is not the return's alone."""
    prev_r, prev_a, rev_r, rev_a = set(), set(), 0, 0
    for t in range(1, len(notes) + 1):
        part = notes[:t]; e, why = cut_with_return_cents(resnap(part, classes_at(part)))
        a = {x for x in e if x < t - 1}; r = {x for x, y in zip(e, why) if y == "return" and x < t - 1}
        fresh = {t - 2}                                   # an end at the note just before the last heard is a first commit
        rev_r += len((r ^ prev_r) - (r - prev_r & fresh)); rev_a += len((a ^ prev_a) - (a - prev_a & fresh))
        prev_r, prev_a = r, a
    return cut_with_return_cents(resnap(notes, classes_at(notes)))[0], rev_r, rev_a
if __name__ == "__main__":
    songs = (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7))
    print("singings agreeing with the clean ends, of 10 each: steps (whole tune) / revised; [mean revisions a singing: of return-ends, of all ends]")
    print("song   " + "  ".join(f"   +-{w:>2}c     " for w in W))
    for name, s in songs:
        bc = cut_with_return_cents(flat(sing(s, 0, 1)))[0]; bs = steps_ends(sing(s, 0, 1)); row = []
        for w in W:
            ks = kr = rv = ra = 0
            for seed in range(1, 11):
                sc = sing(s, w, seed); e, n, m = cut_revised(flat(sc)); kr += e == bc; rv += n; ra += m
                try: ks += steps_ends(sc) == bs
                except Exception: pass
            row.append(f"{ks:>2}/{kr:<2}[{rv / 10:.1f},{ra / 10:.0f}]")
        print(f"{name:6s} " + "   ".join(row))
