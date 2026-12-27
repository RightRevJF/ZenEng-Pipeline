"""After the mend of 14:0x ET: test songs' probe (13:45) on the mended tank_listener.py, on test songs' own made-up tune
(three fresh marked lines at 0.6 s a beat, on no forecast row): no gap may be settled while it lies after the
likeliest reading's last cut."""
import types
src = open("tank_listener.py").read()
old = "            for i in range(0, done):\n                if i not in settled:"
assert old in src
src = src.replace(old, "            for i in range(0, done):\n                if i not in settled and i > lastcut: PROBE.append((t - 1, i, lastcut))\n                if i not in settled:")
T = type(__import__("sys"))("tank_probe"); T.PROBE = []; exec(compile(src, "tank_probe", "exec"), T.__dict__)
def line(cs): return [(1, c) for c in cs[:-1]] + [(2, cs[-1])]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from the_return_cents_noise import sing, flat
    from closure_from_sound import LINES
song = [(line(LINES[k]), 1.0) for k in "EFG"]
T.listen(flat(sing(song, 0, 1)), 0.6, pipe=True)
print("gaps settled inside the likeliest reading's open unit after the mend:", T.PROBE)
