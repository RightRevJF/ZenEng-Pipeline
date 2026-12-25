"""Research vectors, Job B, 25 Dec: each end-sign's weight learned ONLINE, line by line, as ONE_PAGE line 5 says
(one_page_check learns the long-note sign once, from stanza 1). Signs on a note: LONG (it outlasts the median, as kinds),
SILENCE (a rest of at least the median after it), RESET (the next line's first note rises above this line's peak), RETURN (the next line begins with this line's opening figure; known only
once the return has sounded). After each line the listener counts, for each sign, how often it fell on an end and on
other notes (half counts; a sign never heard weighs 0) and adds the weights as log-odds (IDEA_evidence_adds). For each
line, before learning from it: the chance that its last note ends it, and the chance that its most end-like other note
does. Made-up songs only."""
import math, statistics as st
from one_page_check import song1, song2, song4, kinds
def signs_of(song):
    notes = [(d, p) for ln, r in song for d, p in ln]; kl = kinds([d for d, _ in notes])
    q = lambda d: min(kl, key=lambda c: abs(math.log2(d / c))); med = st.median(q(d) for d, _ in notes)
    fig = lambda ln: (tuple(b[1] - a[1] for a, b in zip(ln[:3], ln[1:3])), tuple(q(x[0]) for x in ln[:3]))
    out = []
    for i, (ln, r) in enumerate(song):
        row = []
        for j, (d, p) in enumerate(ln):
            last = j == len(ln) - 1
            ret = last and i + 1 < len(song) and len(ln) >= 3 and len(song[i + 1][0]) >= 3 and fig(song[i + 1][0]) == fig(ln)
            rst = last and i + 1 < len(song) and song[i + 1][0][0][1] > max(x[1] for x in ln)   # the next line starts over this line's peak
            row.append(({"long": q(d) > med, "silence": last and r >= med, "return": ret, "reset": rst}, last))
        out.append(row)
    return out
def run(song, name, absent=True):
    rows = signs_of(song); cnt = {k: [0, 0] for k in ("long", "silence", "return", "reset")}; ne = nn = 0
    print(f"==== {name}{'' if absent else ' (present signs only: an absent sign weighs nothing)'}")
    for i, row in enumerate(rows):
        def chance(sg):
            lo = math.log((ne + .5) / (nn + .5))
            for k, v in sg.items():
                a, b = cnt[k]
                if a + b == 0: continue                                   # a sign never heard weighs 0
                pe, pn = (a + .5) / (ne + 1), (b + .5) / (nn + 1)
                if v: lo += math.log(pe / pn)
                elif absent and pe < 1 and pn < 1: lo += math.log((1 - pe) / (1 - pn))
            return 1 / (1 + math.exp(-lo))
        end_c = chance(row[-1][0]); other = max((chance(sg) for sg, last in row if not last), default=0.0)
        on = [k for k, v in row[-1][0].items() if v]
        print(f"  line {i + 1}: signs on its last note {on or ['none']}; chance it ends here {end_c:.2f}; most end-like other note {other:.2f}")
        for sg, last in row:
            for k, v in sg.items():
                if v: cnt[k][0 if last else 1] += 1
            ne += last; nn += not last
run(song1, "song 1"); run(song2, "song 2"); run(song4, "song 4")
run(song1, "song 1", absent=False); run(song2, "song 2", absent=False)
