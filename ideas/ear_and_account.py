"""Research vectors, 26 Dec (OPEN_QUESTIONS 8): the ear's price and the compression's account, both in bits, on songs
1, 2, 4, 5, 6 and 7 as written. For each song: bits a note by each, and each one's saving against its own literal
price (1 - account / literal). If the two measure the same thing, their savings should rank the songs alike.
Touches no wrapper, runs on no instrument."""
import io, contextlib, re
with contextlib.redirect_stdout(io.StringIO()):
    from one_page_check import check
    from the_ear_check import ear
    from one_way_frame import song1, song2, song4, song5, song6, song7
def rank(v): o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v); [r.__setitem__(i, k + 1) for k, i in enumerate(o)]; return r
rows = []
for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): check(s, name); ear(s, name)
    t = b.getvalue(); n = sum(len(ln) for ln, r in s)
    acc, lit = map(int, re.search(r"account: (\d+) bits against (\d+) literal", t).groups())
    ea, el = map(float, re.search(r"ear-priced account: ([0-9.]+) bits; literal by the ear ([0-9.]+)", t).groups())
    rows.append((name, n, acc / n, 1 - acc / lit, ea / n, 1 - ea / el))
print("song  notes  account bits/note  saving  |  ear bits/note  saving")
for r in rows: print(f"{r[0]:>4}  {r[1]:>5}  {r[2]:>17.2f}  {r[3]:>6.2f}  |  {r[4]:>13.2f}  {r[5]:>6.2f}")
ra, re_ = rank([r[3] for r in rows]), rank([r[5] for r in rows]); n = len(rows)
rho = 1 - 6 * sum((a - b) ** 2 for a, b in zip(ra, re_)) / (n * (n * n - 1))
print(f"rank of savings, account: {ra}; ear: {re_}; Spearman rho = {rho:.2f} on {n} songs")
