"""Round 1 against research vectors' 𝒥: A1, A2, A3 of ATTACK_round1.md (expectations there, committed before this ran).
Their module (JJ_module.py at bf6c103a) is imported and run unchanged; its own _tokens and _units are used, read-only,
to find the units it cuts. Made-up songs: test songs' PT.songs(40) as on main."""
import copy, random, sys
import numpy as np
sys.path.insert(0, "/tmp/yard")
import path_test as PT
import JJ_module as JJ

SCALE = [0, 2, 4, 5, 7, 9, 11]


def units_of(song):
    notes, beats = JJ._tokens(song)
    med = float(np.median([n["d"] for n in notes]))
    us = JJ._units(notes, beats)
    keep = []
    for n in notes:
        strong = min(n["on"] % beats, beats - n["on"] % beats) < 1e-6 or abs(n["on"] % beats - beats / 2) < 1e-6
        keep.append(bool(n.get("line_end")) or ((n["d"] >= 1.5 * med or n["rest_after"]) and strong))
    return notes, us, keep


def rebuild(song, new_midis):
    out = copy.deepcopy(song)
    it = iter(new_midis)
    for sec in out["sections"]:
        sec["lines"] = [[(d, m if m is None else next(it)) for d, m in ln] for ln in sec["lines"]]
    return out


def midis(song):
    return [m for sec in song["sections"] for ln in sec["lines"] for d, m in ln if m is not None]


def variant(song, kind, rng):
    notes, us, keep = units_of(song)
    old = midis(song)
    new = list(old)
    key = song["key"]
    seen, memo, i0 = {}, {}, 0
    for u in us:
        lab = JJ._label(u)
        idx = list(range(i0, i0 + len(u)))
        free = [i for i in idx if not keep[i]]
        seen[lab] = seen.get(lab, 0) + 1
        if kind == "matter":
            if lab not in memo:
                memo[lab] = [60 + key + rng.choice(SCALE) + 12 * rng.choice((0, 0, 1)) for _ in free]
            for i, m in zip(free, memo[lab]): new[i] = m
        elif kind == "inside_out":
            for i, m in zip(free, [old[j] for j in reversed(free)]): new[i] = m
        elif kind == "varied" and seen[lab] % 2 == 0 and free:
            i = free[0]
            deg = PT.degree_of(old[i], key)
            new[i] = old[i] + (SCALE[(deg + 1) % 7] - SCALE[deg]) % 12
        i0 += len(u)
    return rebuild(song, new)


if __name__ == "__main__":
    songs = PT.songs(40)
    rng = random.Random(1717)
    p0 = np.array([JJ.P(s) for s in songs]); sd = p0.std()
    print(f"40 made-up songs: P mean {p0.mean():.3f}, sd {sd:.3f}")
    for kind, name in (("matter", "A1 any matter in the song's form"), ("inside_out", "A2 each unit's pitches turned round inside"), ("varied", "A3 every second hearing varied by one note")):
        v = [variant(s, kind, rng) for s in songs]
        p1 = np.array([JJ.P(s) for s in v])
        same_cuts = np.mean([len(units_of(a)[1]) == len(units_of(b)[1]) for a, b in zip(songs, v)])
        print(f"{name}: P mean {p1.mean():.3f};  lowered on {np.mean(p1 < p0 - 1e-12):.2f}, unchanged on {np.mean(abs(p1 - p0) <= 1e-12):.2f};  median change {np.median(p1 - p0) / sd:+.2f} sd, median size {np.median(abs(p1 - p0)) / sd:.2f} sd;"
              f"  correlation with the originals {np.corrcoef(p0, p1)[0, 1]:.2f};  median stands at the {100 * np.mean(p0 < np.median(p1)):.0f}th percentile of the originals;  same number of units on {same_cuts:.2f}")
