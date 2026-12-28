"""Deep reading's forecast (02:56; admitted by the maintainer 03:09, MARKED "made after the second draw's print-out was
seen"), counted once: gap = ADD + UNDO, where ADD = the small listener's price less the price of the cheapest reading that
crosses none of its stretches, UNDO = that price less the cheapest of all (prices: the instrument's final cost; the small
listener = tank_listener pipe off; the cheapest = c/exact_nest.c, bound 17, and the same with the no-crossing
constraint). A stretch is a figure's span or a line's span; two spans cross if they overlap and neither holds the other.
Forecast: UNDO is over half the gap on at least 7 of the second draw's ten returning tunes, and 0 on every certified marked
pattern (A B C A, A B C B, A B C C, A B C D, A A A A, A B C D E A, marked). It fails if either is missed."""
import io, contextlib, json, sys, os
os.environ["EXACT_EXE"] = "exact_nest"
with contextlib.redirect_stdout(io.StringIO()):
    import tank_listener as T
    import exact_c
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
def spans(lines, figs, n):
    cuts = sorted(set(lines) | set(figs)); s = set()
    for seq in (cuts, sorted(set(lines))):
        a = 0
        for e in seq: s.add((a, e)); a = e + 1
    return sorted(s)
def split(notes):
    S = T.listen(notes, pipe=False); n = len(notes); L = spans(S["lines"], S["figs"], n)
    X = exact_c.exact(notes, 17.0); Y = exact_c.exact(notes, 17.0, nocross=L)
    gap = S["bits"] - X[2]; add = S["bits"] - Y[2]; undo = Y[2] - X[2]
    return gap, add, undo
if __name__ == "__main__":
  D = json.load(open(sys.argv[1])); k = 0
  print("second draw, returning tunes:")
  for tu in D["tunes"][:10]:
      g, a, u = split([tuple(x) for x in tu["notes"]]); big = u > 0.5 * g; k += big
      print(f"  tune {tu['tune']:2d} {tu['pattern']}: gap {g:.2f} = ADD {a:.2f} + UNDO {u:.2f}; UNDO over half: {big}", flush=True)
  print("certified marked patterns:")
  zero = True
  for pat in ("ABCA", "ABCB", "ABCC", "ABCD", "AAAA", "ABCDEA"):
      g, a, u = split(flat(sing(render(pat, True), 0, 1))); zero = zero and abs(u) < 1e-9
      print(f"  {pat} marked: gap {g:.2f} = ADD {a:.2f} + UNDO {u:.2f}", flush=True)
  print(f"\nFORECAST: UNDO over half the gap on {k} of 10 returning tunes (at least 7); UNDO 0 on every certified marked pattern: {zero}")
