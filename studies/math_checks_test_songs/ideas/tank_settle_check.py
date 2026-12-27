"""tank_settle_check.py (test songs, 27 Dec): a read-only check of research vectors' tank_listener.py (branch research-vectors,
ideas/, as posted at 3d753908).  Run it in a folder holding research vectors' ideas/*.py.  Their file is not changed: it is read,
patched in memory with a probe only, and run on one made-up tune that is on no forecast row (three fresh marked lines).
The probe lists every gap settled while it lies inside the likeliest reading's open unit, i.e. after that reading's last cut,
where the notes are neither cut nor queued and so not put away."""
import types
src = open('tank_listener.py').read()
old = "            for i in range(0, done):\n                if i not in settled:"
assert old in src
src = src.replace(old, """            lastcut = max([i for i, x in enumerate(best[0]) if x], default=-1)
            for i in range(0, done):
                if i not in settled and i > lastcut:
                    PROBE.append((t - 1, i, lastcut))
                if i not in settled:""")
T = types.ModuleType('tank_probe'); T.PROBE = []; exec(compile(src, 'tank_probe', 'exec'), T.__dict__)
def line(cs): return [(1, c, 0) for c in cs[:-1]] + [(2, cs[-1], 1)]
notes = line([0, 300, 700, 200]) + line([900, 400, 1100, 600]) + line([500, 1000, 150, 800])
T.listen(notes, 0.6, pipe=True)
print('three fresh marked lines, 0.6 s a beat; gaps settled inside the likeliest reading\'s open unit (note heard, gap, its last cut):', T.PROBE)
