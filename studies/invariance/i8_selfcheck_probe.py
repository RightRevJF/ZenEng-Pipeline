# I8 self-check probe (test songs, 14 Dec 2026): made-up tunes and rhyme schemes only.
# Does RHYME_FIT sit away from 0 for tunes and rhyme schemes drawn independently (a universal confound)?
import random
import i8_rhyme as m
reg = [(0, 0, "major")]
dia = [0, 2, 4, 5, 7, 9, 11]
pairs = [("night", "light"), ("door", "more"), ("rain", "again"), ("home", "alone"), ("day", "away")]
def line(rng, end_deg):
    return [60 + rng.choice(dia) for _ in range(5)] + [60 + end_deg]
def song(rng, form, scheme):
    ends = {f: rng.choice([0, 2, 4, 7]) for f in set(form)}
    words, used = {}, {}
    for k, s in enumerate(scheme):
        used.setdefault(s, 0)
        words[k] = pairs[ord(s) - 65][used[s] % 2]; used[s] += 1
    return m._song([(line(rng, ends[f]), words[k]) for k, f in enumerate(form)])
rng = random.Random(5)
for form in ("ABAB", "AABB", "AAAA", "ABCD"):
    for scheme in ("ABAB", "AABB"):
        vals = [m.rhyme_fit(song(rng, form, scheme), reg)["RHYME_FIT"] for _ in range(300)]
        vals = [v for v in vals if v is not None]
        print(f"melodic form {form}, rhyme scheme {scheme}: " + (f"mean RHYME_FIT {sum(vals)/len(vals):+.3f} (n {len(vals)})" if vals else "no reading (every rhyme pair holds a group close)"))
