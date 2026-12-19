"""adapter.py (the maintainer, 18 Dec 2026): an engine record -> the song form the joined EQUATIONS read
(clone_test / path_test's form: {"key": tonic pitch class, "beats": beats a bar, "bpm": beats a minute,
 "sections": [{"kind", "lines": [[(beats, midi or None), ...]], "chords": [[(beats, root degree 0..6 or None), ...]]}]}).
Nothing in lib/ is touched. What the form cannot carry is printed by notes(): mode (the set's ladders use the major scale
only), the bass, the words' stresses, pickups (a line begins at its first sung note; the silence before it is the tail of
the line before), and instrumental sections (they become rests: the bar clock runs on, sounding time does not)."""
import json, re
SCALE = [0, 2, 4, 5, 7, 9, 11]
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
KIND = {"verse": "V", "refrain": "C", "chorus": "C", "bridge": "B"}


def _root_pc(sym):
    m = re.match(r"^([A-G])([#b]?)", sym or "")
    if not m: return None
    return (PC[m.group(1)] + (1 if m.group(2) == "#" else -1 if m.group(2) == "b" else 0)) % 12


MINOR = (0, 2, 3, 5, 7, 8, 10)
def _deg(pc, tonic, scale=None):
    scale = scale or SCALE; rel = (pc - tonic) % 12
    return max(i for i, v in enumerate(scale) if v <= rel), rel in scale


def song_of(rec, eighths=False, mode=False, keys=False):
    # keys=True (18 Dec, eighth reading): a section after a recorded key turn carries its own "key" and its chord roots are mapped against it
    _turn = {}
    for t_ in (rec["key"].get("turns") or []) if keys else []:
        _turn[t_["at"]["section"]] = PC[t_["to"][0]] + (1 if t_["to"][1:2] == "#" else -1 if t_["to"][1:2] == "b" else 0)
    _seckey, _cur = {}, None
    for x_ in (rec.get("sections") or rec.get("form") or []) if keys else []:
        if x_[0] in _turn: _cur = _turn[x_[0]] % 12
        if _cur is not None: _seckey[x_[0]] = _cur
    # mode=True (18 Dec, fourth reading): a minor record is passed with "mode": "minor" and its chord roots on the natural minor scale
    minor_ = mode and str(rec["key"].get("mode", "")).lower().startswith("min")
    # eighths=True (18 Dec, second reading): a compound metre is passed as its eighths (6/8 as six beats a bar), not as its dotted beats
    bar = rec["bar"]; nb_ = (bar // 6 if eighths and rec.get("metre") in ("6/8", "9/8", "12/8") else len(rec["beats"])); unit = bar / nb_; tonic = rec["key"]["tonic_midi"] % 12
    quarter = (rec.get("tempo") or [{}])[0].get("quarter") or rec.get("bpm")
    barchord, secs, t = [], [], 0
    for name, kind, nb in rec["form"]:
        ch = (rec.get("chords") or {}).get(name) or []
        for i in range(nb): barchord.append(ch[i] if i < len(ch) else (ch[-1] if ch else None))
        secs.append((name, kind, t, t + nb * bar)); t += nb * bar
    end = t
    notes = rec["melody"]["notes"]; lines, cur, last = [], [], None
    for n in notes:
        k = (n["sec"], n["line"])
        if k != last and cur: lines.append((last, cur)); cur = []
        cur.append(n); last = k
    if cur: lines.append((last, cur))
    offscale = 0; out = {}; order = []
    for j, (k, ns) in enumerate(lines):
        a = ns[0]["on"]; b = lines[j + 1][1][0]["on"] if j + 1 < len(lines) else end
        ln, u = [], a
        for n in ns:
            if n["on"] > u: ln.append(((n["on"] - u) / unit, None))
            d = min(n["dur"], b - n["on"]); ln.append((d / unit, n["midi"])); u = n["on"] + d
        if b > u: ln.append(((b - u) / unit, None))
        chs, x = [], a
        while x < b - 1e-9:
            bi = int(x // bar); y = min(b, (bi + 1) * bar); sym = barchord[bi] if bi < len(barchord) else None
            pc = _root_pc(sym)
            if pc is None: r = None
            else:
                r, ok = _deg(pc, _seckey.get(k[0], tonic), MINOR if minor_ else None); offscale += 0 if ok else 1
            if chs and chs[-1][1] == r: chs[-1] = (chs[-1][0] + (y - x) / unit, r)
            else: chs.append(((y - x) / unit, r))
            x = y
        if k[0] not in out: out[k[0]] = {"kind": KIND.get(next((kd for nm, kd, _, _ in secs if nm == k[0]), ""), "V"), "lines": [], "chords": [], "name": k[0]}; order.append(k[0])
        out[k[0]]["lines"].append(ln); out[k[0]]["chords"].append(chs)
    song = {"key": tonic, "beats": nb_, "bpm": quarter * 12.0 / unit, "sections": [out[n] for n in order]}
    for n_, x_ in zip(order, song["sections"]):
        if n_ in _seckey: x_["key"] = _seckey[n_]
    if minor_: song["mode"] = "minor"
    info = {"mode": rec["key"].get("mode"), "metre": rec.get("metre"), "chord_roots_off_the_major_scale": offscale, "sung_sections": len(order),
            "instrumental_sections_as_rests": sum(1 for nm, kd, _, _ in secs if nm not in out), "beats_total": sum(d for s in song["sections"] for l in s["lines"] for d, _ in l),
            "beats_from_first_note_to_end": (end - lines[0][1][0]["on"]) / unit}
    return song, info


if __name__ == "__main__":
    import sys
    s, i = song_of(json.load(open(sys.argv[1]))); print(json.dumps(i)); print(len(s["sections"]), "sections;", sum(len(x["lines"]) for x in s["sections"]), "lines")
