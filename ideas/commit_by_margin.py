"""Research vectors, 26 Dec (OPEN_QUESTIONS 3): a third way to make a line's end certain, set beside "by cue"
(open_load) and "by learned chance of at least one half" (commit_by_chance). The end is certain when one more heard
note could not undo it: its learned chance (online_signs, absences counted) stays above one half whether the next
counted note is an end or not. It is the rule found for song 2's beat level, made general. Otherwise the line is held
on until the next line's end is certain. Made-up songs only. Touches no wrapper, runs on no instrument."""
import io, contextlib, math, copy
with contextlib.redirect_stdout(io.StringIO()):
    import online_signs as OS
    from open_load import load
    from one_page_check import song1, song2, song4
    from commit_by_chance import held_by_chance
def logit_of(cnt, ne, nn, sg):
    lo = math.log((ne + .5) / (nn + .5))
    for k, v in sg.items():
        a, b = cnt[k]
        if a + b == 0: continue
        pe, pn = (a + .5) / (ne + 1), (b + .5) / (nn + 1)
        if v: lo += math.log(pe / pn)
        elif pe < 1 and pn < 1: lo += math.log((1 - pe) / (1 - pn))
    return lo
def margins(song):
    """per line: (chance now, chance if one more end with these signs were counted, chance if one more non-end were)"""
    rows = OS.signs_of(song); cnt = {k: [0, 0] for k in ("long", "silence", "return", "reset")}; ne = nn = 0; out = []
    for row in rows:
        sg = row[-1][0]; now = logit_of(cnt, ne, nn, sg)
        c1 = copy.deepcopy(cnt); c2 = copy.deepcopy(cnt)
        for k, v in sg.items():
            if v: c1[k][0] += 1; c2[k][1] += 1
        as_end = logit_of(c1, ne + 1, nn, sg); as_not = logit_of(c2, ne, nn + 1, sg)
        out.append(tuple(1 / (1 + math.exp(-x)) for x in (now, as_end, as_not)))
        for s2, last in row:
            for k, v in s2.items():
                if v: cnt[k][0 if last else 1] += 1
            ne += last; nn += not last
    return out
def held_by_margin(song, tempo=120.0):
    out, stz, H, om, pk, lag, Ts = load(song, tempo); m = margins(song); sec = 60 / tempo
    commit = [o[2] for o in out]; held = []
    for i in range(len(out) - 2, -1, -1):
        if min(m[i]) < 0.5: commit[i] = commit[i + 1]; held.append(i + 1)
    groups = [(o[0], c) for o, c in zip(out, commit)] + stz
    return sum(c - s for s, c in groups) * sec, sum(max(0.0, c - o[1]) for o, c in zip(out, commit)) * sec, sorted(held), m
for name, s in (("song 1", song1), ("song 2", song2), ("song 4", song4), ("song 5", OS.song5)):
    H, U, Hc, Uc, ch = held_by_chance(s); Hm, Um, held, m = held_by_margin(s)
    print(f"{name}: by cue H {H:.1f}, U {U:.1f} | by chance H {Hc:.1f}, U {Uc:.1f}, held on {[i + 1 for i, c in enumerate(ch[:-1]) if c < .5]} "
          f"| by margin H {Hm:.1f}, U {Um:.1f}, held on {held}")
    print("    per line (now, if one more end, if one more non-end): " + "  ".join(f"{a:.2f}/{b:.2f}/{c:.2f}" for a, b, c in m))
