"""Research vectors, 26 Dec (OPEN_QUESTIONS 7): the two loads line by line. Paid is bits a second per line (the rate,
one_page_check). Held is the slot-seconds a line's group is open (open_load: from its first note to the note its end
is certain). On songs 1, 2, 4 and 5 as written: do the lines that cost most also hold most? Spearman rho per song.
Touches no wrapper, runs on no instrument."""
import io, contextlib, re
with contextlib.redirect_stdout(io.StringIO()):
    from open_load import load
    from one_page_check import check
    from one_way_frame import song1, song2, song4, song5
def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def rho(a, b):
    ra, rb = rank(a), rank(b); ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb)); den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** .5
    return num / den if den else float("nan")
for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5)):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): check(s, name)
    paid = [float(x) for x in re.search(r"bits a second per line \[([^\]]+)\]", b.getvalue()).group(1).split(",")]
    out = load(s, 120.0)[0]; held = [(o[2] - o[0]) * 0.5 for o in out]
    print(f"song {name}: paid (bits/s) {paid}; held (slot-s) {held}; rho = {rho(paid, held):+.2f} on {len(paid)} lines")
