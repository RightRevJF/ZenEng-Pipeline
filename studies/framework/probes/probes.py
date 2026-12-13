"""probes.py: probes by principle, PR01 to PR05 (PREDICTION.md, committed first). Each probe breaks one thing a principle says matters,
or (a control) one thing it says does not, on our seven songs. Built on degrade.py's views of both record forms.

    python3 probes.py <worktree of luthier-v8-stage1>      writes probes/<song>/*.json.gz, MANIFEST.json, MANIFEST.md
"""
import sys, os, json, gzip, copy, hashlib, random, statistics, collections
HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); REPO = os.path.abspath(os.path.join(FW, "..", ".."))
sys.path.insert(0, FW)
import degrade as D, run_t1 as T

MAJ_IV = [0, 4, 7]; MIN_IV = [0, 3, 7]
NAMES = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]


def rng_for(song, probe, s): return random.Random(int(hashlib.md5(f"{song}|{probe}|{s}".encode()).hexdigest()[:12], 16))
def bstart(V, b): return V.R["bars"][b]["start"] if V.prod else b * V.bar
def blen(V, b): return V.R["bars"][b]["len"] if V.prod else V.bar
def pitched(V): return [(n, ev, pk) for n, ev, pk in V.acc_streams() if not D.is_drums(n, ev)]


def sung_at(V, t):
    c = [n for n in V.notes if n["on"] <= t < n["on"] + n["dur"]]
    if c: return c[-1]["midi"]
    prev = [n for n in V.notes if n["on"] <= t]; return prev[-1]["midi"] if prev else None


def colour_part(V):
    """the accompaniment part (not drums, not the bass line) whose median pitch is nearest the voice's"""
    vm = statistics.median(n["midi"] for n in V.notes); best = None
    for name, ev, pk in pitched(V):
        if pk != "p" or "bass" in name.lower(): continue
        if not any(sung_at(V, e["on"]) is not None and any(n["on"] <= e["on"] < n["on"] + n["dur"] for n in V.notes) for e in ev): continue   # amended: it must sound under the voice
        ps = [p for e in ev for p in e["p"]]
        if not ps: continue
        d = abs(statistics.median(ps) - vm)
        if best is None or d < best[0]: best = (d, name)
    return best[1] if best else None


def chosen_secs(V, s):
    first = next((i for i, S in enumerate(V.secs) if any(n["sec"] == S["name"] for n in V.notes)), 0)
    return [S for i, S in enumerate(V.secs) if s == 2 or (i >= first and (i - first) % 2 == 0)]


def in_secs(t, secs): return any(S["start"] <= t < S["end"] for S in secs)


# ------------------------------------------------------------------ PR01
def p01_band(V, s, rng):
    nm = colour_part(V)
    if not nm: return 0, ["no colour part"]
    secs = chosen_secs(V, s); moved = 0
    for e in V.R["parts"][nm]:
        if not in_secs(e["on"], secs): continue
        v = sung_at(V, e["on"])
        if v is None: continue
        mean = statistics.mean(e["p"]); k = round((v - mean) / 12)
        if k: e["p"] = [p + 12 * k for p in e["p"]]; moved += 1
    return moved, [f"part '{nm}': {moved} events moved by octaves toward the sung pitch in {len(secs)} section(s)"]


def p01_band_ctrl(V, s, rng):
    nm = colour_part(V)
    if not nm: return 0, ["no colour part"]
    for e in V.R["parts"][nm]: e["p"] = [p - 12 for p in e["p"]]
    return len(V.R["parts"][nm]), [f"part '{nm}' an octave down"]


def p01_band_ctrl2(V, s, rng):
    """PREDICTION_P01_ctrl2.md: the colour part mirrored around the sung pitch at every instant (2v - x), events cut where the sung
    pitch changes; notes while the voice is silent kept"""
    nm = colour_part(V)
    if not nm: return 0, ["no colour part"]
    sung = sorted(((n["on"], n["on"] + n["dur"], n["midi"]) for n in V.notes))
    out, cut, mirrored, left = [], 0, 0, 0
    for e in V.R["parts"][nm]:
        a, z = e["on"], e["on"] + e["dur"]
        marks = sorted({a, z} | {t for on, off, _ in sung for t in (on, off) if a < t < z})
        pieces = [(marks[i], marks[i + 1]) for i in range(len(marks) - 1) if marks[i + 1] > marks[i]]
        if len(pieces) > 1: cut += len(pieces) - 1
        for x0, x1 in pieces:
            v = next((m for on, off, m in sung if on <= x0 < off), None)
            piece = dict(e, on=x0, dur=x1 - x0)
            if v is not None:
                q = [2 * v - p for p in e["p"]]
                if all(0 <= p <= 127 for p in q): piece["p"] = q; mirrored += 1
                else: left += 1
            out.append(piece)
    V.R["parts"][nm] = out
    return mirrored, [f"part '{nm}': {mirrored} piece(s) mirrored around the sung pitch; {cut} cut(s) where the sung pitch changes; {left} left (out of range)"]


def p01_fourth(V, s, rng):
    secs = chosen_secs(V, s); new = []; sixteenth = 3; step = 9
    for S in secs:
        for k in range(S["nbars"]):
            b = S["b0"] + k; ct = D.chord_tones(V.chord(b))
            if ct is None: continue
            r, iv = ct; tones = sorted(48 + ((r + i - 48) % 12) for i in iv)
            t = bstart(V, b) + sixteenth; j = 0
            while t + step <= bstart(V, b) + blen(V, b):
                e = dict(on=t, dur=step - 1, p=[tones[j % 3]], vel=60)
                if V.prod: e["art"] = ""
                elif any("sec" in x for _, ev, _ in V.acc_streams() for x in ev): e["sec"] = S["name"]
                new.append(e); t += step; j += 1
    if not new: return 0, ["no chords to draw a part from"]
    V.R.setdefault("parts", {})["added stream (probe)"] = new
    return len(secs), [f"a new part of {len(new)} notes, dotted-eighth pulses offset a sixteenth, in {len(secs)} section(s)"]


def p01_fourth_ctrl(V, s, rng):
    nm = colour_part(V)
    if not nm: return 0, ["no colour part"]
    V.R["parts"]["doubling (probe)"] = [dict(e, p=[p + 12 for p in e["p"]]) for e in V.R["parts"][nm]]
    return 1, [f"an octave doubling of '{nm}'"]


# ------------------------------------------------------------------ harmony helpers (PR02, PR04)
def retarget_bar(V, b, root, iv, name):
    """the bar's chord set to name; every accompaniment and bass note sounding from the bar moved to the nearest tone of the new chord"""
    tones = {(root + i) % 12 for i in iv}; a, z = bstart(V, b), bstart(V, b) + blen(V, b); n = 0
    def near(p): return min((p + d for d in range(-6, 7) if (p + d) % 12 in tones), key=lambda q: (abs(q - p), q))
    for nm, ev, pk in pitched(V):
        for e in ev:
            if a <= e["on"] < z:
                if pk == "p": e["p"] = [near(p) for p in e["p"]]
                else: e["midi"] = near(e["midi"])
                n += 1
    old = V.chord(b); V.set_chord(b, name)
    if V.prod and "roman" in V.R["bars"][b]: V.R["bars"][b]["roman"] = None
    return n, old


def diatonic(V, b, name):
    ct = D.chord_tones(name)
    if ct is None: return None
    sc = set(V.scale(b)); return all((ct[0] + i) % 12 in sc for i in ct[1])


def plain_cadence_after(V):
    """the bar after the first V (major) to I (tonic major or minor) where both are diatonic or V is the major dominant"""
    nb = V.nbars()
    for b in range(1, nb - 1):
        t, m = V.key_at(b); c0, c1 = D.chord_tones(V.chord(b - 1)), D.chord_tones(V.chord(b))
        if not c0 or not c1: continue
        if c0[0] == (t + 7) % 12 and c0[1][1] == 4 and c1[0] == t: return b + 1
    return None


def flat_six(V, b):
    t, m = V.key_at(b); r = (t + 8) % 12; return r, MAJ_IV, NAMES[r]


def p02_plain(V, s, rng):
    b = plain_cadence_after(V)
    if b is None or b >= V.nbars(): return 0, ["no plain V to I cadence"]
    r, iv, nm = flat_six(V, b)
    if diatonic(V, b, nm): return 0, [f"bVI ({nm}) is inside the key here (a minor key): no out-of-key chord by this rule"]
    n, old = retarget_bar(V, b, r, iv, nm)
    return 1, [f"bar {b + 1}: {old} replaced by {nm} (bVI), {n} accompaniment notes moved"]


def p02_chromatic(V, s, rng):
    for b in range(2, V.nbars()):
        if all(diatonic(V, x, V.chord(x)) is False for x in (b - 2, b - 1)):
            r, iv, nm = flat_six(V, b); n, old = retarget_bar(V, b, r, iv, nm)
            return 1, [f"bar {b + 1}: {old} replaced by {nm} (bVI) after two bars outside the key, {n} accompaniment notes moved"]
    return 0, ["no two bars in a row outside the key: no chromatic stretch"]


def transpose_name(nm, k):
    r = D.chord_root(nm)
    if r is None: return nm
    import re
    m = re.match(r"\s*([A-G][#b]?)(.*)", nm); rest = m.group(2)
    if "/" in rest:
        q, bass = rest.split("/", 1); br = D.chord_root(bass)
        rest = q + "/" + (NAMES[(br + k) % 12] if br is not None else bass)
    return NAMES[(r + k) % 12] + rest


def p_transpose(V, s, rng, k=2):
    for n in V.notes + V.harm(): n["midi"] += k
    for nm, ev in (V.R.get("parts") or {}).items():
        if D.is_drums(nm, ev): continue
        for e in ev:
            if "p" in e: e["p"] = [p + k for p in e["p"]]
            elif "midi" in e: e["midi"] += k
    if isinstance(V.R.get("bass"), list):
        for e in V.R["bass"]:
            if "midi" in e: e["midi"] += k
    if V.prod:
        for x in V.R["bars"]:
            for f in ("chord", "chord2"):
                if x.get(f): x[f] = transpose_name(x[f], k)
            if x.get("key"):
                kt, km = D.parse_key(x["key"]); x["key"] = f"{NAMES[(kt + k) % 12]} {km}"
        V.R["chords2"] = [transpose_name(c, k) if c else c for c in V.R["chords2"]]
    else:
        V.R["chords"] = {sec: [" ".join(transpose_name(c, k) for c in str(x).split()) for x in cs] for sec, cs in V.R["chords"].items()}
        if isinstance(V.R.get("key"), dict):
            if V.R["key"].get("key"):
                kt, km = D.parse_key(V.R["key"]["key"]); V.R["key"]["key"] = f"{NAMES[(kt + k) % 12]} {km}"
            if "tonic_midi" in V.R["key"]: V.R["key"]["tonic_midi"] += k
        V.R["probe_transposed_by"] = k                                                        # for records whose key comes from outside
    return 1, [f"the whole song {'up' if k > 0 else 'down'} {abs(k)} semitone{'s' if abs(k) != 1 else ''} (voice, harmony voices, parts, bass, chords, key)"]


# ------------------------------------------------------------------ PR03
def p03_ctrl(V, s, rng):
    n = 0
    for S in V.secs:
        L = V.lines(S["name"])
        if not L: continue
        first = L[next(iter(L))]
        for x in first: x["midi"] += 2
        n += 1
    return n, [f"the first line of {n} section(s) up a whole tone"]


# ------------------------------------------------------------------ PR04
def cadences(V):
    """(V bar, I bar) pairs where a section's last two bars go V (major) to I (tonic)"""
    out = []
    for S in V.secs:
        b1 = S["b0"] + S["nbars"] - 1; b0 = b1 - 1
        if b0 < S["b0"]: continue
        t, m = V.key_at(b1); c0, c1 = D.chord_tones(V.chord(b0)), D.chord_tones(V.chord(b1))
        if c0 and c1 and c0[0] == (t + 7) % 12 and c0[1][1] == 4 and c1[0] == t: out.append((b0, b1))
    return out


def p04_deceptive(V, s, rng):
    C = cadences(V)
    if not C: return 0, ["no section ends V to I"]
    notes = []
    for b0, b1 in (C[:1] if s == 1 else C):
        t, m = V.key_at(b1); r = (t + 9) % 12 if m == "major" else (t + 8) % 12; iv = MIN_IV if m == "major" else MAJ_IV
        nm = NAMES[r] + ("m" if m == "major" else ""); n, old = retarget_bar(V, b1, r, iv, nm)
        notes.append(f"bar {b1 + 1}: {old} to {nm}")
    return len(notes), ["; ".join(notes)]


def p04_ctrl(V, s, rng):
    n = 0
    for nm, ev, pk in pitched(V):
        if pk != "p": continue
        for e in ev:
            if len(e["p"]) >= 3:
                lo = min(e["p"]); up = sorted(lo + 1 + ((p - lo - 1) % 12) for p in e["p"] if p != lo)
                if sorted(e["p"]) != [lo] + up: e["p"] = [lo] + up; n += 1
    return n, [f"{n} events of three or more notes revoiced inside the octave above their lowest note"]


# ------------------------------------------------------------------ PR05
def p05_repeat(V, s, rng):
    nb = V.nbars()
    if nb <= 20: return 0, ["16 bars or fewer to repeat over"]
    start = nb // 2 if s == 1 else 16; L = bstart(V, 16) - bstart(V, 0)
    if V.prod and any(V.R["bars"][b]["len"] != V.bar for b in range(nb)): return 0, ["bars of more than one length"]
    src_n = [dict(n) for n in V.notes if n["on"] < bstart(V, 16)]
    keep = [n for n in V.notes if n["on"] < bstart(V, start)]
    new = []
    for b in range(start, nb):
        sb = b % 16; off = bstart(V, b) - bstart(V, sb); sec = V.sec_of_bar(b)["name"]
        for n in src_n:
            if bstart(V, sb) <= n["on"] < bstart(V, sb) + V.bar: new.append(dict(n, on=n["on"] + off, sec=sec, line=1000 + (b - start) // 2))
    V.notes[:] = keep + new
    for h in V.harm_keys: V.R[h] = [x for x in V.R[h] if x["on"] < bstart(V, start)]
    for nm, ev in (V.R.get("parts") or {}).items():
        src = [e for e in ev if e["on"] < bstart(V, 16)]; ev[:] = [e for e in ev if e["on"] < bstart(V, start)]
        for b in range(start, nb):
            sb = b % 16; off = bstart(V, b) - bstart(V, sb); sec = V.sec_of_bar(b)["name"]
            for e in src:
                if bstart(V, sb) <= e["on"] < bstart(V, sb) + V.bar:
                    x = dict(e, on=e["on"] + off)
                    if "sec" in e: x["sec"] = sec
                    ev.append(x)
    if isinstance(V.R.get("bass"), list) and not V.prod:
        src = [e for e in V.R["bass"] if e["on"] < bstart(V, 16)]; V.R["bass"] = [e for e in V.R["bass"] if e["on"] < bstart(V, start)]
        for b in range(start, nb):
            sb = b % 16; off = bstart(V, b) - bstart(V, sb)
            V.R["bass"] += [dict(e, on=e["on"] + off) for e in src if bstart(V, sb) <= e["on"] < bstart(V, sb) + V.bar]
    for b in range(start, nb): V.set_bar_harmony(b, V.bar_harmony(b % 16))
    return nb - start, [f"bars 1 to 16 repeated over bars {start + 1} to {nb} (voice, harmony voices cut there, parts, bass, chords)"]


def p05_shuffle(V, s, rng):
    n = 0
    for b in range(V.nbars()):
        if s == 1 and b % 2: continue
        ns = [x for x in V.notes if bstart(V, b) <= x["on"] < bstart(V, b) + blen(V, b)]
        if len(set(x["midi"] for x in ns)) < 2: continue
        ps = [x["midi"] for x in ns]
        for _ in range(20):
            q = ps[:]; rng.shuffle(q)
            if q != ps: break
        for x, p in zip(ns, q): x["midi"] = p
        n += 1
    return n, [f"pitches shuffled within {n} bar(s)"]


def p05_tempo_ctrl(V, s, rng):
    R = V.R
    if "qbpm" in R and R["qbpm"]: R["qbpm"] = round(R["qbpm"] * 1.1, 3); return 1, ["qbpm raised 10%"]
    if R.get("bpm"): R["bpm"] = round(R["bpm"] * 1.1, 3); return 1, ["bpm raised 10%"]
    if isinstance(R.get("tempo"), list):
        for x in R["tempo"]:
            for k in ("quarter", "dotted_quarter"):
                if k in x: x[k] = round(x[k] * 1.1, 3)
        return 1, ["every tempo mark raised 10%"]
    return 0, ["the record carries no tempo"]


# ------------------------------------------------------------------ PREDICTION_PR01b_PR10.md
def lines_order(V): return [(sec, li, sorted(ns, key=lambda n: n["on"])) for sec, li, ns in D._lines_all(V)]


def refrain_line(V, k=4):
    L = lines_order(V); ref = {S["name"] for S in V.secs if S["kind"] == "chorus"}
    for sec, li, ns in L:
        if sec in ref and len(ns) >= k: return sec, li, ns, "the first line of the first refrain"
    for sec, li, ns in L:
        if len(ns) >= k: return sec, li, ns, "the first sung line (no refrain)"
    return None


def next_sung_after(V, t):
    later = [n["on"] for n in V.notes if n["on"] > t]; return min(later) if later else None


def where(sec, li, ns): return f"{sec}, line {li} ({len(ns)} notes, from tick {ns[0]['on']})"


def p01b_n1(V, s, rng):
    sung = sorted((n["on"], n["on"] + n["dur"]) for n in V.notes); n = 0
    def overlaps(a, z): return any(x < z and a < y for x, y in sung)
    for nm, ev, pk in pitched(V):
        for e in ev:
            if overlaps(e["on"], e["on"] + e["dur"]): continue
            if pk == "p":
                k = 12 if max(e["p"]) + 12 <= 108 else -12; e["p"] = [p + k for p in e["p"]]
            else:
                k = 12 if e["midi"] + 12 <= 108 else -12; e["midi"] += k
            n += 1
    return n, [f"{n} accompaniment events heard only in the voice's silences re-pitched an octave"]


def p01b_n2_up(V, s, rng): return p_transpose(V, s, rng, 1)
def p01b_n2_down(V, s, rng): return p_transpose(V, s, rng, -1)


def mirror_direction(V):
    nm = colour_part(V)
    if not nm: return None
    below = above = 0
    for e in V.R["parts"][nm]:
        for n in V.notes:
            ov = min(e["on"] + e["dur"], n["on"] + n["dur"]) - max(e["on"], n["on"])
            if ov > 0:
                for p in e["p"]:
                    if p < n["midi"]: below += ov
                    elif p > n["midi"]: above += ov
    tot = below + above
    if not tot: return None
    sh = below / tot
    return dict(part=nm, share_below=round(sh, 3), predicted="CLEAR rises" if sh > 0.5 else "CLEAR falls" if sh < 0.5 else "no direction")


def p06_refrain_low(V, s, rng):
    ref = [S for S in V.secs if S["kind"] == "chorus"]
    if len(ref) < 2: return 0, [f"{len(ref)} refrain(s): no middle refrain"]
    S = ref[len(ref) // 2]; n = 0
    for x in V.notes + V.harm():
        if x["sec"] == S["name"]: x["midi"] -= 3; n += 1
    return 1, [f"{S['name']} (refrain {len(ref) // 2 + 1} of {len(ref)}): {n} sung notes down 3 semitones"]


def p07_line_late(V, s, rng):
    c = refrain_line(V)
    if not c: return 0, ["no line of 4 notes"]
    sec, li, ns, why = c; end = ns[-1]["on"] + ns[-1]["dur"]
    for x in ns: x["on"] += 3
    nx = next_sung_after(V, ns[-1]["on"])
    if nx is not None and ns[-1]["on"] + ns[-1]["dur"] > nx: ns[-1]["dur"] = max(1, nx - ns[-1]["on"])
    return 1, [f"{why}: {where(sec, li, ns)}; every onset 3 ticks late"]


def p07_synco_ctrl(V, s, rng):
    c = refrain_line(V)
    if not c: return 0, ["no line of 4 notes"]
    sec, li, ns, why = c; beat = D.beat_of(V); n = skip = 0
    allv = sorted(V.notes, key=lambda x: x["on"])
    for x in ns:
        b = x["on"] // V.bar if not V.prod else next(i for i in range(V.nbars()) if bstart(V, i) <= x["on"] < bstart(V, i) + blen(V, i))
        if x.get("stress") is not True or (x["on"] - bstart(V, b)) % beat: continue
        prev = [y for y in allv if y["on"] < x["on"]]
        new = x["on"] - 6
        if prev and prev[-1]["on"] + prev[-1]["dur"] > new:
            if new - prev[-1]["on"] < 3: skip += 1; continue
            prev[-1]["dur"] = new - prev[-1]["on"]
        x["dur"] += 6; x["on"] = new; n += 1
    return n, [f"{why}: {where(sec, li, ns)}; {n} stressed on-beat notes anticipated an eighth" + (f"; {skip} skipped (no room)" if skip else "")]


def p08_line(V):
    """PREDICTION_P08_amended.md (13 Dec): the first line with a leap of 7+ inside it (not its last
    interval) whose next interval turns back against it, so the probe breaks an answered leap."""
    for sec, li, ns in lines_order(V):
        m = [x["midi"] for x in ns]
        for i in range(len(m) - 2):
            leap, nxt = m[i + 1] - m[i], m[i + 2] - m[i + 1]
            if abs(leap) >= 7 and nxt != 0 and (nxt > 0) != (leap > 0): return sec, li, ns
    return None


def p08_leap_continued(V, s, rng):
    c = p08_line(V)
    if not c: return 0, ["no leap of 7 semitones or more inside a line"]
    sec, li, ns = c; n = 0
    orig = [x["midi"] for x in ns]
    for i in range(len(ns) - 2):
        leap = orig[i + 1] - orig[i]
        if abs(leap) < 7: continue
        nxt = orig[i + 2] - orig[i + 1]
        if nxt == 0 or (nxt > 0) == (leap > 0): continue
        ns[i + 2]["midi"] = orig[i + 1] + (abs(nxt) if leap > 0 else -abs(nxt)); n += 1
    if not n: return 0, [f"{where(sec, li, ns)}: every leap already continues or repeats"]
    return n, [f"{where(sec, li, ns)}: {n} note(s) after a leap turned to continue it"]


def p08_step_ctrl(V, s, rng):
    c = p08_line(V)
    if not c: return 0, ["no leap of 7 semitones or more inside a line"]
    sec, li, ns = c; m = [x["midi"] for x in ns]
    iv = [m[i + 1] - m[i] for i in range(len(m) - 1)]
    for j in range(1, len(iv)):
        if 1 <= abs(iv[j - 1]) <= 2 and 1 <= abs(iv[j]) <= 2 and not any(abs(iv[k]) >= 7 for k in range(max(0, j - 2), min(len(iv), j + 3))):
            ns[j + 1]["midi"] = m[j] - iv[j]
            for k in range(j + 2, len(ns)): pass                       # only that note moves
            return 1, [f"{where(sec, li, ns)}: the step after note {j + 1} reversed"]
    return 0, [f"{where(sec, li, ns)}: no step after a step away from a leap"]


def p09_line(V):
    L = lines_order(V)
    for sec, li, ns in L:
        if len(ns) >= 6 and any(ns[i]["on"] + ns[i]["dur"] < ns[i + 1]["on"] for i in range(len(ns) - 1)): return sec, li, ns, "the first line of 6 notes with a rest inside"
    for sec, li, ns in L:
        if len(ns) >= 6: return sec, li, ns, "the first line of 6 notes (none has a rest inside)"
    return None


def p09_groups_fused(V, s, rng):
    c = p09_line(V)
    if not c: return 0, ["no line of 6 notes"]
    sec, li, ns, why = c; a = ns[0]["on"]; z = ns[-1]["on"] + ns[-1]["dur"]; span = z - a; g = 3
    ons = [a + int(round(span * i / len(ns) / g)) * g for i in range(len(ns))]
    if len(set(ons)) < len(ons) or ons[-1] >= z: return 0, [f"{why}: {where(sec, li, ns)} too dense to even on the grid"]
    for i, x in enumerate(ns): x["on"] = ons[i]; x["dur"] = (ons[i + 1] if i + 1 < len(ns) else z) - ons[i]
    return 1, [f"{why}: {where(sec, li, ns)}; rests removed, lengths evened"]


def p09_ctrl(V, s, rng):
    c = p09_line(V)
    if not c: return 0, ["no line of 6 notes"]
    sec, li, ns, why = c
    for x in ns: x["midi"] += 2
    return 1, [f"{why}: {where(sec, li, ns)} up a whole tone"]


def p10_scale(V, f, label):
    c = refrain_line(V)
    if not c: return 0, ["no line of 4 notes"]
    sec, li, ns, why = c; a = ns[0]["on"]; nx = next_sung_after(V, ns[-1]["on"])
    for x in ns: x["on"] = a + int(round((x["on"] - a) * f)); x["dur"] = max(1, int(round(x["dur"] * f)))
    for x, y in zip(ns, ns[1:]):
        if x["on"] + x["dur"] > y["on"]: x["dur"] = max(1, y["on"] - x["on"])
    if nx is not None and ns[-1]["on"] + ns[-1]["dur"] > nx: ns[-1]["dur"] = max(1, nx - ns[-1]["on"])
    if len({x["on"] for x in ns}) < len(ns): return 0, [f"{where(sec, li, ns)}: two notes fell on one tick"]
    return 1, [f"{why}: {where(sec, li, ns)} {label}"]


def p10_double(V, s, rng): return p10_scale(V, 0.5, "at twice the speed")
def p10_slow_ctrl(V, s, rng): return p10_scale(V, 1.1, "10% slower")


PROBES = [("PR01", "P01_band", p01_band, (1, 2), {"parts"}), ("PR01", "P01_band_ctrl", p01_band_ctrl, (1,), {"parts"}),
          ("PR01", "P01_band_ctrl2", p01_band_ctrl2, (1,), {"parts"}),
          ("PR01", "P01_fourth", p01_fourth, (1, 2), {"parts"}), ("PR01", "P01_fourth_ctrl", p01_fourth_ctrl, (1,), {"parts"}),
          ("PR02", "P02_plain", p02_plain, (1,), {"parts", "bass", "chords", "bars", "chords2"}),
          ("PR02", "P02_chromatic", p02_chromatic, (1,), {"parts", "bass", "chords", "bars", "chords2"}),
          ("PR02 PR05", "P02_ctrl_transpose", p_transpose, (1,), None),
          ("PR03", "P03_ctrl", p03_ctrl, (1,), {"lead", "melody"}),
          ("PR04", "P04_deceptive", p04_deceptive, (1, 2), {"parts", "bass", "chords", "bars", "chords2"}),
          ("PR04", "P04_ctrl", p04_ctrl, (1,), {"parts"}),
          ("PR05", "P05_repeat", p05_repeat, (1, 2), None),
          ("PR05", "P05_shuffle", p05_shuffle, (1, 2), {"lead", "melody"}),
          ("PR05", "P05_tempo_ctrl", p05_tempo_ctrl, (1,), {"qbpm", "bpm", "tempo"}),
          ("PR01b", "P01b_N1", p01b_n1, (1,), {"parts", "bass"}),
          ("PR01b", "P01b_N2_up", p01b_n2_up, (1,), None), ("PR01b", "P01b_N2_down", p01b_n2_down, (1,), None),
          ("PR06", "P06_refrain_low", p06_refrain_low, (1,), {"lead", "melody", "harm", "harm_hi", "harm_lo"}),
          ("PR07", "P07_line_late", p07_line_late, (1,), {"lead", "melody", "harm", "harm_hi", "harm_lo"} | {"RHYTHM"}), ("PR07", "P07_synco_ctrl", p07_synco_ctrl, (1,), {"lead", "melody", "harm", "harm_hi", "harm_lo"} | {"RHYTHM"}),
          ("PR08", "P08_leap_continued", p08_leap_continued, (1,), {"lead", "melody", "harm", "harm_hi", "harm_lo"}), ("PR08", "P08_step_ctrl", p08_step_ctrl, (1,), {"lead", "melody", "harm", "harm_hi", "harm_lo"}),
          ("PR09", "P09_groups_fused", p09_groups_fused, (1,), {"lead", "melody", "harm", "harm_hi", "harm_lo"} | {"RHYTHM"}), ("PR09", "P09_ctrl", p09_ctrl, (1,), {"lead", "melody", "harm", "harm_hi", "harm_lo"}),
          ("PR10", "P10_double", p10_double, (1,), {"lead", "melody", "harm", "harm_hi", "harm_lo"} | {"RHYTHM"}), ("PR10", "P10_slow_ctrl", p10_slow_ctrl, (1,), {"lead", "melody", "harm", "harm_hi", "harm_lo"} | {"RHYTHM"})]


def check(orig, dam, allowed, probe):
    if allowed is None: return []
    bad = [k for k in set(orig) | set(dam) if k not in allowed and orig.get(k) != dam.get(k)]
    prod = "lead" in orig
    if "lead" in allowed or "melody" in allowed:
        a, b = (orig["lead"], dam["lead"]) if prod else (orig["melody"]["notes"], dam["melody"]["notes"])
        keys = (lambda x: x.get("text")) if "RHYTHM" in allowed else (lambda x: (x["on"], x["dur"], x.get("text")))
        if len(a) != len(b) or any(keys(x) != keys(y) for x, y in zip(a, b)): bad.append("voice rhythm or words")
        if "RHYTHM" in allowed and any(y["dur"] < 1 for y in b): bad.append("a note under one tick")
        if not prod and {k: v for k, v in orig["melody"].items() if k != "notes"} != {k: v for k, v in dam["melody"].items() if k != "notes"}: bad.append("melody fields")
    if prod and "bars" in allowed:
        for x, y in zip(orig["bars"], dam["bars"]):
            ex = {k for k in set(x) | set(y) if x.get(k) != y.get(k)} - {"chord", "chord2", "roman"}
            if ex: bad.append(f"bars:{sorted(ex)}"); break
    return bad


def main(lv8):
    out_root = os.path.join(HERE); man = []
    for song, path, key, turns, mark in T.ours(lv8):
        R = json.load(open(path)); os.makedirs(os.path.join(out_root, song), exist_ok=True)
        for pr, probe, fn, strengths, allowed in PROBES:
            for s in strengths:
                Dm = copy.deepcopy(R); V = D.Rec(Dm, key, turns)
                try: done, notes = fn(V, s, rng_for(song, probe, s))
                except Exception as e: done, notes = 0, [f"error: {type(e).__name__}: {e}"]
                changed = json.dumps(R, sort_keys=True) != json.dumps(Dm, sort_keys=True)
                bad = check(R, Dm, allowed, probe) if changed else []
                f = None
                if done and changed and not bad:
                    f = os.path.join(out_root, song, f"{song}__{probe}_s{s}.json.gz")
                    with gzip.GzipFile(f, "wb", mtime=0) as g: g.write(json.dumps(Dm, separators=(",", ":"), sort_keys=True).encode())
                    f = os.path.relpath(f, REPO)
                man.append(dict(song=song, principle=pr, probe=probe, strength=s, control="ctrl" in probe, made=bool(f), file=f,
                                notes=notes + ([f"CHECK FAILED: {bad}"] if bad else []) + ([] if changed or not done else ["nothing changed"])))
    for e in man:
        if e["probe"] == "P01_band_ctrl2":
            song = e["song"]; rec = next(x for x in T.ours(lv8) if x[0] == song); md = mirror_direction(D.Rec(json.load(open(rec[1])), rec[2], rec[3]))
            e["mirror_direction"] = md
            if md: e["notes"].append(f"PR01b direction, written from the original before scoring: share of '{md['part']}' below the voice {md['share_below']}: {md['predicted']}")
        if e["probe"] in ("P02_ctrl_transpose", "P01b_N2_up", "P01b_N2_down") and e["file"] and e["song"].startswith("gardener"):
            e["notes"].append("the Gardener's key comes from outside the record: read the copy with its tonic moved by probe_transposed_by")
    for e in man:
        if e["probe"] == "P02_ctrl_transpose" and e["file"]: e["notes"].append("records whose key comes from outside (the Gardener) carry probe_transposed_by: 2; read them in E minor turning to E major")
    json.dump(man, open(os.path.join(out_root, "MANIFEST.json"), "w"), indent=1)
    songs = list(dict.fromkeys(m["song"] for m in man)); keys = list(dict.fromkeys((m["probe"], m["strength"]) for m in man))
    by = {(m["song"], m["probe"], m["strength"]): m for m in man}
    L = ["# Probes by principle: manifest", "", "Rule and predictions: `PREDICTION.md` (committed before any copy). Made by `probes.py`; gzipped JSON, "
         "`json.load(gzip.open(f))`; seeds md5(song|probe|strength), so a rerun writes the same bytes. ✓ made · ✗ not made (see notes). "
         "PR03's damage is T1's k5 copies in `../degraded/<song>/`.", "",
         "| song | " + " | ".join(f"{p} s{s}" for p, s in keys) + " |", "|" + "---|" * (len(keys) + 1)]
    for sg in songs: L.append(f"| {sg} | " + " | ".join("✓" if by[(sg, p, s)]["made"] else "✗" for p, s in keys) + " |")
    L += ["", "## Every copy", "", "| song | principle | probe | s | made | notes |", "|---|---|---|---|---|---|"]
    for m in man: L.append(f"| {m['song']} | {m['principle']} | {m['probe']} | {m['strength']} | {'yes' if m['made'] else 'no'} | {'; '.join(m['notes'])} |")
    open(os.path.join(out_root, "MANIFEST.md"), "w").write("\n".join(L) + "\n")
    c = collections.Counter(m["made"] for m in man); print(f"{c[True]} made, {c[False]} not made, of {len(man)}")
    return man


if __name__ == "__main__": main(sys.argv[1])
