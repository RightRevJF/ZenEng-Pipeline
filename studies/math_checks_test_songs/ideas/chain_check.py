# Test songs, 25 Dec: the chain made exact (JOB_B §16), at the maintainer's 10:25 word. Made-up tunes only; nothing run on any song.
# One generation T is built only from the listener's own parts, with no toy rule:
#   hearing   each line is parsed with the chunks known so far (greedy longest, as the exact code). The slots hold at most
#             SLOTS tokens: if the parse has more, only the span of its first SLOTS tokens is held. Only what is held is
#             learned (unit_learner_check.learn on the held span) and counted for the place chain.
#   singing   each line is sung as its held span, then filled to the line's length (the frame of lengths is kept) with
#             the place chain's best guess: the event that most often followed the previous one in what was held (ties by
#             first hearing); with none, the previous event again.
# Age g = generations until T changes nothing (cycles reported); fidelity F = share of events unchanged by one passing.
# Timeless = S1 / (1 + g), S1 the taught bits of the exact code (JOB_B §6).
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u
SLOTS = 4
def parse_spans(line, C):
    i = 0; spans = []
    while i < len(line):
        best = None
        for ch in C:
            if len(ch) >= 2 and line.startswith(ch, i) and (best is None or len(ch) > len(best)): best = ch
        L = len(best) if best else 1; spans.append((i, i + L)); i += L
    return spans
def T(lines):
    E, C, prev, held = set(), set(), [], []
    for x in lines:
        sp = parse_spans(x, C)
        h = x[:sp[min(SLOTS, len(sp)) - 1][1]] if sp else ""
        held.append(h); u.learn(h, prev, E, C); prev.append(h)
    succ, first = {}, {}
    for h in held:
        for a, b in zip(h, h[1:]):
            succ.setdefault(a, {}); succ[a][b] = succ[a].get(b, 0) + 1
    order = {}
    for ch in "".join(held): order.setdefault(ch, len(order))
    out = []
    for x, h in zip(lines, held):
        s = h
        while len(s) < len(x):
            nxt = succ.get(s[-1])
            s += max(nxt, key=lambda b: (nxt[b], -order[b])) if nxt else s[-1]
        out.append(s)
    return out
def taught(lines):
    costs, Ks = u.run_log(lines); E, C = Ks[-1]
    return sum(costs) - sum(u.cost_log(x, E, C) for x in lines)
def age(lines, cap=30):
    seen = [lines]; cur = lines
    for k in range(cap):
        nxt = T(cur)
        if nxt == cur: return k, seen
        if nxt in seen: return None, seen + [nxt]       # a cycle: never at rest
        seen.append(nxt); cur = nxt
    return None, seen
def fidelity(lines):
    t = T(lines); n = sum(len(x) for x in lines)
    return 1 - sum(a != b for x, y in zip(lines, t) for a, b in zip(x, y)) / n
SONGS = [("JOB_B song, lines of 8", "abcdabce fgfgfgfh abcdabci fgfgfgfd"),
         ("the sequence, lines of 8", "cdecdefd efgefgaf cdecdefd efgefgac"),
         ("four events only, lines of 8", "abcdabcb dcdcdcda abcdabcc dcdcdcdb"),
         ("loop, lines of 8", "abcdabcd abcdabcd abcdabcd abcdabcd"),
         ("noise, lines of 8", "abcdefgh ijklmnop qrstuvwx yzABCDEF"),
         ("JOB_B song, lines of 4 (slots never bind)", "abcd abce fgfg fgfh abcd abci fgfg fgfd")]
if __name__ == "__main__":
    for name, s in SONGS:
        x = s.split(); g, path = age(x); S = taught(x); rest = path[-1]
        print(f"{name}: F {fidelity(x):.3f}  g {g}  S1 {S:.1f}  Timeless {'' if g is None else round(S/(1+g),1)}  "
              f"S1 at rest {taught(rest):.1f}  at rest: {' '.join(rest)}")

# ---- added the same hour, after the first table was seen: S1 read by the SAME slot-bound learner as T (rule 11: one listener).
# Paid line by line with the chunks held so far; learned only from held spans; less what each line costs at the end.
def taught_held(lines):
    E, C, prev, paid = set(), set(), [], 0.0
    for x in lines:
        paid += u.cost_log(x, E, C)
        sp = parse_spans(x, C); h = x[:sp[min(SLOTS, len(sp)) - 1][1]] if sp else ""
        E |= set(x)                                    # every event heard is known (as in the exact code); only spans are learned as chunks
        u.learn(h, prev, E, C); prev.append(h)
    return paid - sum(u.cost_log(x, E, C) for x in lines)
if __name__ == "__main__":
    print("-- S1 by the slot-bound learner")
    for name, s in SONGS:
        x = s.split(); g, path = age(x); S = taught_held(x)
        print(f"{name}: g {g}  S1_held {S:.1f}  Timeless_held {'' if g is None else round(S/(1+g),1)}  S1_held at rest {taught_held(path[-1]):.1f}")
