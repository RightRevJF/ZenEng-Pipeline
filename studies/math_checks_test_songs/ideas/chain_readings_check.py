# Test songs, 25 Dec: JOB_B §17, the three readings of greatness through the chain (OPEN_QUESTIONS 15), side by side.
# Made-up tunes only (chain_check.SONGS). No verdict, no choosing. Nothing run on any song.
#   F            the share of events that survive one passing (chain_check.fidelity)
#   S1 at rest   taught bits of the song the chain comes to rest at (exact code)
#   S1 no name   taught bits with the price of an event's name, log2 RANGE, taken out (RANGE = 1), on the song as written
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u, chain_check as cc
def no_name(lines):
    old = u.RANGE; u.RANGE = 1
    try: return cc.taught(lines)
    finally: u.RANGE = old
if __name__ == "__main__":
    for name, s in cc.SONGS:
        x = s.split(); g, path = cc.age(x); rest = path[-1]
        print(f"{name}: F {cc.fidelity(x):.3f} | S1 at rest {cc.taught(rest):.1f} | S1 no name {no_name(x):.1f} | "
              f"S1 no name at rest {no_name(rest):.1f}")
