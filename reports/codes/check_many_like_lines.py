"""On learning progress's BETTERED_the_first_place_they_part, section 1: what if the warning note does not tell every line from every other?
Forecast: FORECAST_many_like_lines.md, pushed before this was run. Made-up rooms; no song opened."""
import random
R = random.Random(20270102)
def room(v, q, s, T=400000):
    """v lines alike but for a word; the note before the word has q kinds, line i having kind i % q. Line 0 is due. One singer a trial."""
    note = word = either = 0
    for _ in range(T):
        if R.random() < s: continue
        g = R.randrange(v); n = g % q != 0                       # he sings the note of the line he guessed
        left = [i for i in range(v) if i % q == 0]               # he then follows the note that is due; these lines still have it
        h = g if not n else R.choice(left)                       # if his note was right he goes on with his own guess
        w = h != 0
        note += n; word += w; either += n or w
    return [round(100 * x / T, 1) for x in (note, word, either)]
def by_form(v, q, s): return [round(100 * (1 - s) * x, 1) for x in (1 - 1 / q, 1 - q / v, 1 - 1 / v)]
print("lines, kinds of note, share that know | count: note wrong, word wrong, either | by form: note, word, one place alone | both together over one place alone")
for v, q, s in ((2, 1, .3), (2, 2, .3), (4, 1, .3), (4, 2, .3), (4, 4, .3), (8, 1, .3), (8, 2, .3), (8, 4, .3), (8, 8, .3), (8, 2, 0)):
    c, f = room(v, q, s), by_form(v, q, s)
    print(v, q, s, "|", c, "|", f, "|", round(c[0] + c[1] - f[2], 1), round(100 * (1 - s) * (1 - 1 / q) * (1 - q / v), 1))
print("G4: n lines of K places, one new word in each after the first. joined + news = whole:")
for n, K in ((2, 8), (4, 8), (8, 8), (8, 6)):
    J = (n - 1) * (K - 1); N = K + (n - 1); print("  ", n, K, "join", round(100 * J / (n * K), 1), "news", round(100 * N / (n * K), 1), "sum", 100 * (J + N) / (n * K))
