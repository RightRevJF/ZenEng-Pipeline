"""A reading aid, not a module: what the module of record sees in one song, scale by scale and section by section
(formulas window, 18 Dec 2026). For whoever holds a song; I open none.
    from equations_explain import explain
    print(explain(song)); print(explain(changed_song))
Each call gives: Q; for each scale its worth and its effort (Q = (sum of worths / T) / (sum of efforts / T)^(p/2),
before the tempo factor); and for each section its length in seconds, the mean height of the path in it (the three
streams summed, each above nothing), and how firmly the listener holds its matter on average (phi, 0 to 1).
"""
import numpy as np
import equations as E
import equations_join_nobar as M            # the module of record


def explain(song):
    q, parts = M.Q(song, detail=True)
    on, dur, X, scales = E.path(song)
    phi = E.path.phi
    spb = 60.0 / float(song.get("bpm", E.TEMPO))
    tw = sum(v[0] for v in parts.values()) or 1.0
    tc = sum(v[1] for v in parts.values()) or 1.0
    out = [f"Q {q:.4f}" + ("" if not song.get("mode") else f"   (mode {song['mode']})")]
    for k, v in parts.items():
        out.append(f"  scale {k:8s} worth {v[0]:10.3f} ({v[0] / tw:.2f} of all)   effort {v[1]:10.3f} ({v[1] / tc:.2f} of all)")
    sb = dict(scales).get("section")
    if sb is not None:
        lvl = X.sum(1)
        for i in range(len(sb) - 1):
            m = (on >= sb[i] - 1e-9) & (on < sb[i + 1] - 1e-9)
            if m.any():
                kind = song["sections"][i].get("kind", "?") if i < len(song["sections"]) else "?"
                out.append(f"  section {i + 1} ({kind}): {dur[m].sum() * spb:6.1f} s sounding; mean height {np.average(lvl[m], weights=dur[m]):.3f}; "
                           f"held {'-' if phi is None else '%.2f' % float(np.average(np.asarray(phi)[m], weights=dur[m]))}")
                lb = dict(scales).get("line")
                if lb is not None:                                   # the lines of this section, in order: mean height of each
                    hs = []
                    for j in range(len(lb) - 1):
                        if lb[j] >= sb[i] - 1e-9 and lb[j] < sb[i + 1] - 1e-9:
                            mm = (on >= lb[j] - 1e-9) & (on < lb[j + 1] - 1e-9)
                            if mm.any():
                                hs.append(float(np.average(lvl[mm], weights=dur[mm])))
                    if hs:
                        out.append("      its lines' mean heights, in order: " + " ".join("%.2f" % h for h in hs)
                                   + f"   (highest: line {int(np.argmax(hs)) + 1} of {len(hs)})")
    return "\n".join(out)


if __name__ == "__main__":
    print(explain(E.write("ABAB", 3)))
