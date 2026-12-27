"""Timing only (judging research, 27 Dec 10:17 pass): research vectors exact_reading.exact (research-vectors a84b3b3b, ideas/) on its own made-up closure tunes of growing length, bound 17. Needs a worktree of research-vectors at /home/claude/rv and formulas reports/formulas/ideas at /tmp/fref. Usage: python3 exact_scaling.py m|u LIMIT_SECONDS PATTERN... No instrument of P_teeth is read."""
import io, contextlib, sys, time
sys.path.insert(0, '/home/claude/rv/ideas'); sys.path.append('/tmp/fref')
with contextlib.redirect_stdout(io.StringIO()):
    from exact_reading import exact
    from the_return_cents_noise import sing, flat
    from closure_from_sound import render
marked = sys.argv[1] == 'm'; lim = float(sys.argv[2])
for pat in sys.argv[3:]:
    nts = flat(sing(render(pat, marked), 0, 1)); t = time.time()
    try:
        r = exact(nts, 17.0, limit=lim); print(pat, len(nts), 'marked' if marked else 'unmarked', 'EXACT', [x+1 for x in r[0]], round(r[2],4), r[3], 'nodes', f'{time.time()-t:.1f}s', flush=True)
    except TimeoutError: print(pat, len(nts), 'marked' if marked else 'unmarked', 'TIMEOUT', f'>{lim:.0f}s', flush=True)
