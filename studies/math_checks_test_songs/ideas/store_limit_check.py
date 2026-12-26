# Test songs, 26 Dec: the mend of the third lack, on paper (the maintainer's 12:15 job). Made-up tunes only. NOT the wrapper,
# and nothing the wrapper imports is changed: this file only imports unit_learner_check for its exact code.
# The rule, from the one cause and with no new constant: a learner with finite memory keeps a thing only if it meets it again
# while it is still held. "Still held" is the four slots: a unit met for the first time waits; it is kept if met again before
# four other new units of its kind have arrived; otherwise it is lost. Events and chunks each obey this. Substrings are sought
# only in the lines still held (the last four), not in everything ever heard.
import io, contextlib, math
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u
SLOTS = 4
class Store:
    def __init__(s): s.kept = set(); s.wait = []          # wait: units met once, oldest first
    def meet(s, x):
        if x in s.kept: return
        if x in s.wait: s.wait.remove(x); s.kept.add(x); return
        s.wait.append(x)
        if len(s.wait) > SLOTS: s.wait.pop(0)               # pushed out of the slots unmet: lost
def found(line, held):
    """substrings of two or more that recur within the line or in the lines still held"""
    hist = "|".join(held); n = len(line); out = set()
    for L in range(n, 1, -1):
        for a in range(n - L + 1):
            sub = line[a:a + L]
            if sub in hist or sub in line[:a] + "|" + line[a + L:]:
                if not any(sub in f for f in out): out.add(sub)
    return out
def read(lines):
    E, C = Store(), Store(); held = []; paid = 0.0
    for x in lines:
        paid += u.cost_log(x, E.kept, C.kept)
        for e in x: E.meet(e)
        subs = found(x, held)
        for sub in subs: C.kept.add(sub)                    # a recurring stretch is already met twice: kept
        C.meet(x)                                            # the whole line is met once more
        held = (held + [x])[-SLOTS:]
    again = sum(u.cost_log(x, E.kept, C.kept) for x in lines)
    return round(paid, 1), round(again, 1), round(paid - again, 1), len(E.kept), len(C.kept)
def read_unlimited(lines):
    costs, Ks = u.run_log(lines); E, C = Ks[-1]
    again = sum(u.cost_log(x, E, C) for x in lines)
    return round(sum(costs), 1), round(again, 1), round(sum(costs) - again, 1), len(E), len(C)
SONGS = [("JOB_B song", "abcd abce fgfg fgfh abcd abci fgfg fgfd"),
         ("the sequence", "cdec defd efge fgaf cdec defd efge fgac"),
         ("difference first", "dabc eabc gfgf hfgf dabc iabc gfgf dfgf"),
         ("loop", "abcd " * 8),
         ("noise", "abcd efgh ijkl mnop qrst uvwx yzAB CDEF")]
if __name__ == "__main__":
    print("song: unlimited (paid, again, S1, events kept, chunks kept) | limited (the same)")
    for name, s in SONGS:
        x = s.split(); print(f"{name}: {read_unlimited(x)} | {read(x)}")
