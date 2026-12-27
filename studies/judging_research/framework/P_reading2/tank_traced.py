"""Judging research, 27 Dec 18:17 pass: research vectors' tank_listener.listen (research-vectors aa41e695), taken from its
own source text and changed in ONE place only: after the pipe drains at each note, the tank's level is recorded,
    max over readings held of (Open + queued bits) + log2 N   (N = merged states held),
which is the quantity the proposal's bound acts on, after that note's drain. Nothing else is changed; the source is not
retyped. build_check() shows the traced copy gives the same lines, figs, bits, most, forced, ends and settled as the
original on made-up tunes from lines E F G only (no forecast row)."""
import io, contextlib, sys, inspect, math, random
RV = "/home/claude/rv/ideas"; sys.path.insert(0, "/tmp/fref"); sys.path.insert(0, RV)
with contextlib.redirect_stdout(io.StringIO()):
    import tank_listener as T
SRC = inspect.getsource(T.listen)
ANCHOR = "            held = h2\n            if any(q for g, b, q, nb in held): had_queue = True\n"
assert SRC.count(ANCHOR) == 1
SRC2 = SRC.replace("def listen(", "def listen_traced(", 1).replace(ANCHOR, "            held = h2\n            TRACE.append(max(N.open_bits(cls[:t], w[0], K) + sum(r for i, r in w[2]) for w in held) + math.log2(len(groups)))\n            if any(q for g, b, q, nb in held): had_queue = True\n", 1)
G = dict(T.__dict__); G["TRACE"] = None
def listen(notes, sec_per_beat=0.3):
    G["TRACE"] = []; exec(SRC2, G); r = G["listen_traced"](notes, sec_per_beat, pipe=True)
    r = dict(r); r["level"] = list(G["TRACE"]); return r
def build_check():
    with contextlib.redirect_stdout(io.StringIO()):
        from the_return_cents_noise import sing, flat
        from closure_from_sound import render
    random.seed(2712); ok = 0
    for _ in range(4):
        pat = "".join(random.choice("EFG") for _ in range(random.randint(2, 3))); m = random.random() < 0.5
        nts = flat(sing(render(pat, m), 0, 1)); a = T.listen(nts, 0.3, pipe=True); b = listen(nts, 0.3)
        ok += all(a[k] == b[k] for k in a) and len(b["level"]) == len(nts)
    return ok
if __name__ == "__main__":
    print("traced copy equals tank_listener.listen (pipe on) on", build_check(), "of 4 non-forecast tunes")
