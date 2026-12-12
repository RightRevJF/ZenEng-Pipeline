"""parts.py (749.288): every player's notes from the design file's `players` (songs/DESIGN_FORM.md), by general jobs.

    from parts import write
    parts, honoured = write(rec, design)

A port of songs/p32/build_p32.py's parts, made general. The record gives what design.py needs (form, bar, melody.notes, line
starts) and the chord of every bar: `bar_chords` ([name per bar], a pair for a bar of two chords), or `chords` ({section: ["Dm",
"Dm G", ...]}). Positions resolve through design.where/bars_of. Jobs are applied in the order written; `held_chord` replaces the
player's other notes in its bars, `silent` clears them, design `silences[]` clear everyone they name. A job not in JOBS, or a place
that does not resolve, raises DesignError. Nothing in the engine calls this module until the maintainer wires it in."""
import re, collections
from design import where, bars_of, section_starts, line_starts, DesignError
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
QUAL = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "maj7": (0, 4, 7, 11), "m7": (0, 3, 7, 10), "sus4": (0, 5, 7), "7sus4": (0, 5, 7, 10),
        "add9": (0, 4, 7, 2), "sus2": (0, 2, 7), "dim": (0, 3, 6)}
def parse(c):
    base, _, bs = c.partition("/"); m = re.fullmatch(r"([A-G])([b#]?)(.*)", base)
    if not m: raise DesignError(f"chord not understood: {c!r}")
    r = (PC[m.group(1)] + {"b": -1, "#": 1, "": 0}[m.group(2)]) % 12; q = m.group(3)
    if q not in QUAL: raise DesignError(f"chord quality not known: {c!r}")
    b = None
    if bs: mb = re.fullmatch(r"([A-G])([b#]?)", bs); b = (PC[mb.group(1)] + {"b": -1, "#": 1, "": 0}[mb.group(2)]) % 12
    return r, q, b
def tones(c): r, q, _ = parse(c); return {(r + i) % 12 for i in QUAL[q]}
def third(c): r, q, _ = parse(c); return (r + QUAL[q][1]) % 12
def at_or_above(pc, lo):
    p = lo
    while p % 12 != pc: p += 1
    return p
def voicing(c, lo, n):
    out, p, T = [], lo, tones(c)
    while len(out) < n:
        if p % 12 in T: out.append(p)
        p += 1
    return out
def bar_chords(rec):
    if rec.get("bar_chords"): return [x if isinstance(x, (list, tuple)) else (x, x) for x in rec["bar_chords"]]
    out = []
    for name, _k, nb in rec["form"]:
        for k in range(nb):
            c = rec["chords"][name][k].split(); out.append((c[0], c[-1]))
    return out
def key_at(design, rec, tick):
    k = design.get("key", {}).get("start", "C major")
    for t in design.get("key", {}).get("turns", []):
        if where(t["at"], rec)["tick"] <= tick: k = t["to"]
    return k
def tonic_pc(key): name = key.split()[0]; return (PC[name[0]] + {"b": -1, "#": 1}.get(name[1:2], 0)) % 12
def base_vel(design, sec):
    for d in design.get("dynamics", []):
        if d.get("section") == sec and "velocity" in d: return d["velocity"]
    return 60
STEP = {"root": lambda r, t: r, "fifth": lambda r, t: r + 7, "tenth": lambda r, t: t, "octave": lambda r, t: r + 12}
EIGHTHS_A_BAR = {"6/8": 6, "3/4": 6, "4/4": 8, "2/4": 4, "12/8": 12, "9/8": 9, "3/8": 3, "5/4": 10, "7/8": 7}
def eighth_ticks(rec, design):
    """the record's ticks in one eighth: every time in a job's options (step_len, beats, the answer's gap and lengths) is in eighths,
    the design's unit, and is scaled by this (song 32's own record: 1; the engine's records, 36 ticks a 6/8 bar: 6)"""
    if rec.get("eighth_ticks"): return rec["eighth_ticks"]
    m = rec.get("metre") or design.get("metre")
    if m not in EIGHTHS_A_BAR: raise DesignError(f"metre {m!r} not known: give the record eighth_ticks")
    e, r = divmod(rec["bar"], EIGHTHS_A_BAR[m])
    if r: raise DesignError(f"a bar of {rec['bar']} ticks does not divide into {EIGHTHS_A_BAR[m]} eighths")
    return e
JOBS = ("figure", "bare", "chord_on_beats", "held_chord", "root_held", "answer", "sing", "pad", "swell", "build", "state_cell", "silent", "hold", "drums")
def write(rec, design):
    B = rec["bar"]; BC = bar_chords(rec); S = section_starts(rec); E = eighth_ticks(rec, design)
    sec_of = []
    for name, _k, nb in rec["form"]: sec_of += [name] * nb
    def k_in_sec(b): return b - S[sec_of[b]][0] // B
    parts = collections.defaultdict(list); honoured = []
    lines = collections.OrderedDict()
    for n in sorted(rec["melody"]["notes"], key=lambda n: n["on"]): lines.setdefault((n["sec"], n["line"]), []).append(n)
    def ch(b, half=0): return BC[b][half]
    def roots(b, reg):
        c = ch(b); r = at_or_above(parse(c)[0] if parse(c)[2] is None else parse(c)[2], reg[0]); return r, at_or_above(third(c), r + 12)
    for pl in design.get("players", []):
        name = pl["name"]; P = parts[name]
        for job in pl["jobs"]:
            j = job["job"]; o = job.get("options", {})
            if j not in JOBS: raise DesignError(f"{name}: job {j!r} is not in the fixed list")
            bars = bars_of(job, rec); done = []
            if j in ("silent", "held_chord", "hold") and j != "hold":
                P[:] = [e for e in P if e["on"] // B not in bars]
            if j == "silent": honoured.append((name, j, bars)); continue
            for b in bars:
                st = b * B; sec = sec_of[b]; k = k_in_sec(b); v = base_vel(design, sec); c = ch(b)
                if j in ("figure", "bare"):
                    reg = o.get("register", [36, 47]); r, t = roots(b, reg); L = o.get("step_len", 1) * E
                    if o.get("together"): P.append(dict(on=st, dur=B, p=[r, r + 7], vel=v - 2 - 3 * k, sec=sec, job=j))
                    else:
                        for i, s in enumerate(o["steps"]):
                            if i * L >= B: break
                            P.append(dict(on=st + i * L, dur=L, p=[STEP[s](r, t)], vel=v - (0 if i == 0 else (8 if j == "figure" else 6)), sec=sec, job=j))
                elif j == "chord_on_beats":
                    last = _last_line_bar(rec, sec, b)
                    n_ = o.get("last_line_n", o.get("n", 3)) if last else o.get("n", 3)
                    beats = [x * E for x in ([0] if last and "last_line_n" in o else o.get("beats", [0]))]
                    for e in beats:
                        dur = (B - e if o.get("hold") else (beats[beats.index(e) + 1] - e if beats.index(e) + 1 < len(beats) else B - e)) if not (last and "last_line_n" in o) else B // 2
                        P.append(dict(on=st + e, dur=dur, p=voicing(c, o.get("low", 62), n_), vel=v - 6 - (14 if last and "last_line_n" in o else 0) - (4 if e else 0), sec=sec, job=j))
                elif j == "drums":      # 749.309 (11 Dec): the drums as a part placed by the design, with 827's own bar (band.drum_bar: the genre's commonest kept kick and snare, eighth-note hats); options: genre, level {section: 0..1}, fills_before [sections]
                    import band as _B
                    if "_dr" not in o:
                        g_, _w = _B.band_genre(o.get("genre", "pop")); o["_dr"] = _B.drum_bar(rec["metre"], g_, B, rec.get("beats") or list(range(0, B, 12)))
                    if sec in (o.get("from_line") or {}) and st < line_starts(rec, sec)[o["from_line"][sec] - 1] // B * B: continue      # 749.309b (12 Dec): from_line {section: line}: the drums enter at the bar where that line begins
                    kick_, snare_, hats_, _src = o["_dr"]; lv = (o.get("level") or {}).get(sec, 1.0); dv = max(30, v - int(14 * (1 - lv))); bt_ = set(rec.get("beats") or [])
                    nxt_ = sec_of[b + 1] if b + 1 < len(sec_of) else None
                    if nxt_ != sec and nxt_ in o.get("fills_before", []):
                        half = B // 2
                        for x in sorted(set(kick_) | set(snare_) | set(hats_)):
                            if x < half: P.append(dict(on=st + x, dur=3, p=[_B.DR["kick"] if x in kick_ else _B.DR["snare"] if x in snare_ else _B.DR["hat"]], vel=dv, sec=sec, job=j))
                        for i_, x in enumerate(range(half, B, 6)): P.append(dict(on=st + x, dur=3, p=[_B.DR[["snare", "tom_hi", "tom_mid", "tom_lo"][min(3, i_)]]], vel=dv + i_, sec=sec, job=j))
                    else:
                        kit_ = (o.get("kit") or {}).get(sec, ["kick", "snare", "hat"])      # 749.309a: kit {section: [pieces]} (the bridge "kick alone"); open_hat_offbeats: the hat on the off-beat eighths is the open hat (46), the disco bar
                        if "kick" in kit_:
                            for x in ([int(q) * E for q in o["kick_on"]] if o.get("kick_on") else kick_): P.append(dict(on=st + x, dur=3, p=[_B.DR["kick"]], vel=dv, sec=sec, job=j))      # 749.315 (12 Dec; song 69): kick_on [eighths from 0]: the design names where the kick falls (6/8 on 1 and 4 is [0, 3]); unset, 827's bar as before. 749.317: snare_on, the same for the snare
                        if "snare" in kit_:
                            for x in ([int(q) * E for q in o["snare_on"]] if o.get("snare_on") else snare_): P.append(dict(on=st + x, dur=3, p=[_B.DR["snare"]], vel=dv - (12 if lv < 1 else 0), sec=sec, job=j))
                        if "hat" in kit_:
                            for x in hats_: P.append(dict(on=st + x, dur=3, p=[46 if (o.get("open_hat_offbeats") and x not in bt_) else _B.DR["hat"]], vel=dv - 26 + (6 if x in bt_ else 0), sec=sec, job=j))
                elif j == "held_chord":
                    r, t = roots(b, [36, 47]); left = [STEP[s](r, t) for s in o.get("left", ["root", "fifth"])]
                    right = o.get("right") or voicing(c, o.get("right_low", 62), o.get("n", 3))
                    if "at" in job: P += [dict(on=st, dur=B, p=left, vel=v, sec=sec, job=j), dict(on=st, dur=B, p=right, vel=v - 4, sec=sec, job=j)]
                    else: P.append(dict(on=st, dur=B, p=left + right, vel=v - 4, sec=sec, job=j))
                elif j == "root_held":
                    reg = o.get("register", [36, 52]); r = at_or_above(parse(c)[0], 36)
                    q = r + 12 if (o.get("prefer_upper") and r + 12 <= reg[1]) else r
                    P.append(dict(on=st, dur=B, p=[q], vel=v - 4, sec=sec, job=j))
                elif j in ("pad", "swell", "build", "hold"):
                    pad = voicing(c, o.get("low", 57), o.get("n", 3)); sv = v - 10
                    if j in ("swell", "build"): sv += o.get("step", 4) * ((bars.index(b) + 1) if j == "swell" else k)
                    top = o.get("add_top") or o.get("add_top_in", {}).get(sec)
                    if top and not (o.get("last_line_softer") and _last_line_bar(rec, sec, b)): pad = pad + [voicing(c, top, 1)[0]]
                    if o.get("last_line_softer") and _last_line_bar(rec, sec, b): sv = max(30, sv - o["last_line_softer"])
                    if j == "hold" and any(e["on"] == st for e in P): done.append(b); continue      # the pad already holds there: honoured
                    P.append(dict(on=st, dur=B, p=pad, vel=sv, sec=sec, job=j))
                done.append(b)
            if j == "answer":
                for (sec_, li), ns in lines.items():
                    if sec_ not in job.get("sections", []): continue
                    t = ns[-1]["on"] + E; stop = line_starts(rec, sec_)[li] + 2 * B
                    sung_ = bool(o.get("sung")) or bool(re.search(r"sing|vocal|voice|choir|crowd", name, re.I))      # 749.311 (12 Dec): an answer sung by other voices is a sung line, not accompaniment under the voice: 749.291 leaves it where the design put it
                    after_ = not sung_ and (o.get("after_lead") or (design.get("answers") or {}).get("after_lead"))
                    if after_:      # 749.314 (12 Dec; song 69): an instrument's answer begins when the lead's last note has ended, and ends before the lead sings again; where the gap is short it takes as many of his last notes as fit
                        t = max(t, ns[-1]["on"] + ns[-1]["dur"]); stop = min([stop] + [x["on"] for x in rec["melody"]["notes"] if x["on"] > ns[-1]["on"]])
                    fig = [x["midi"] + o.get("displace", -12) for x in ns[-o.get("n", 3):]]
                    if after_: fig = fig[len(fig) - min(len(fig), (stop - t) // E):] if stop - t >= E else []
                    if (not fig) if after_ else (t + 3 * E > stop): continue
                    b0 = t // B * B; held = [e for e in P if e["on"] == b0 and e["job"] == "root_held"]
                    P[:] = [e for e in P if not (e["on"] == b0 and e["job"] == "root_held")]
                    if held and t > b0: P.append(dict(held[0], dur=t - b0, vel=50))
                    for i, q in enumerate(fig):
                        P.append(dict(on=t + i * E, dur=E if i < len(fig) - 1 else max(E, min(2 * E, stop - (t + i * E))), p=[q], vel=56, sec=sec_, job=j, **({"sung": True} if sung_ else {})))
                    done.append(t // B)
            elif j == "sing":
                src = o["source"]; s0 = S[src["section"]][0]; d = S[job["sections"][0]][0] - s0; end = S[job["sections"][0]][1]
                for (sec_, li), ns in lines.items():
                    if sec_ != src["section"] or li + 1 not in src["lines"]: continue
                    for n in ns:
                        q = n["midi"] + o.get("displace", 0); dur = n["dur"]
                        for chg in o.get("changes", []):
                            if re.sub(r"[^a-z]", "", n["text"].lower()) == chg["word"] and chg["to"] == "leading_tone":
                                lt = (tonic_pc(key_at(design, rec, n["on"] + d)) - 1) % 12; q = at_or_above(lt, q)
                                if chg.get("hold_to") == "section_end": dur = end - (n["on"] + d)
                        P.append(dict(on=n["on"] + d, dur=dur, p=[q], vel=54, sec=job["sections"][0], job=j, **({"sung": True} if (o.get("sung") or re.search(r"sing|vocal|voice|choir|crowd", name, re.I)) else {}))); done.append((n["on"] + d) // B)      # 749.311a (12 Dec): a doubled sung line on a singing part is a sung line too
            elif j == "state_cell":
                src = o["source"]; ns = lines[(src["section"], src["line"] - 1)]; at0 = line_starts(rec, src["section"])[src["line"] - 1]
                c0 = S[job["sections"][0]][0]
                for i, n in enumerate(ns):
                    P.append(dict(on=c0 + (n["on"] - at0), dur=n["dur"] if i < len(ns) - 1 else 4 * E, p=[n["midi"] + o.get("displace", 0)], vel=50, sec=job["sections"][0], job=j))
                done.append(c0 // B)
            honoured.append((name, j, sorted(set(done))))
    for sil in design.get("silences", []):
        who = sil["who"]; w = where(sil.get("at") or sil["between"], rec); bs = set(range(w["bar"], w["bar"] + int(sil.get("bars", 1))))
        if "at" not in sil and who == "voice": continue                 # a silence of the voice inside a line: the parts go on
        names = list(parts) if who == "band" else [x for x in parts if x in who]
        for x in names: parts[x] = [e for e in parts[x] if e["on"] // B not in bs]
    if design.get("parts_mode") == "song": honoured.append(("voice", "parts_mode song", _keep_out_of_the_voice(rec, parts, BC)))
    for x, P in parts.items():
        P.sort(key=lambda e: (e["on"], e["p"][0]))
        for a, b_ in zip(P, P[1:]):
            if a["on"] + a["dur"] > b_["on"] and a["job"] in ("root_held", "sing") and b_["job"] in ("sing", "answer", "root_held"): a["dur"] = b_["on"] - a["on"]
    return dict(parts), honoured
def _last_line_bar(rec, sec, b):
    """the bar lies in the last line of the song's last sung section (song 32: refrain 3's line 5)"""
    sung = [n for n, k, _ in rec["form"] if k not in ("intro", "instrumental", "interlude", "coda", "outro")]
    return bool(sung) and sec == sung[-1] and b * rec["bar"] >= line_starts(rec, sec)[-1]

FLOOR = {"bass": 28, "double bass": 28, "guitar": 40, "electric guitar": 40, "piano": 36, "cello": 36, "fiddle": 55, "violin": 55, "strings": 48}
def _keep_out_of_the_voice(rec, parts, BC):
    """749.291 (research vector D5, V1, V2, V4; song mode only, V7): an accompaniment note that starts while a sung note sounds goes
    below the voice's note minus 2 (down by octaves, inside the instrument's floor; in a chord, dropped where the octave below is
    already there), and none starts on a sung onset at its pitch class (to the next chord tone below, or dropped). Answers and sung
    lines in the voice's gaps are not touched."""
    B = rec["bar"]; mel = sorted(rec["melody"]["notes"], key=lambda n: n["on"]); moved = dropped = 0
    def sounding(t):
        for n in mel:
            if n["on"] <= t < n["on"] + n["dur"]: return n
            if n["on"] > t: break
        return None
    onsets = {}
    for n in mel: onsets.setdefault(n["on"], set()).add(n["midi"] % 12)
    def ctones(t):
        a, b = BC[min(len(BC) - 1, t // B)]; return tones(a if t % B < B // 2 else b)
    for name, P in parts.items():
        floor = FLOOR.get(name, 36)
        for e in P:
            if e.get("job") == "drums" or e.get("sung"): continue        # 749.309: a drum is not a pitch in the voice's band; 749.311: a sung answer keeps its notes
            v = sounding(e["on"])
            if v is None: continue                                       # in a gap: answers, sung lines and fills keep their place
            ps = []
            for q in e["p"]:
                if q >= v["midi"] - 2:                                   # V1: below the voice
                    while q >= v["midi"] - 2 and q - 12 >= floor: q -= 12
                    if q >= v["midi"] - 2 or (len(e["p"]) > 1 and q in ps): dropped += 1; continue
                    moved += 1
                if q % 12 in onsets.get(e["on"], ()) and e["on"] == v["on"]:     # V2 and V4: no onset with a sung note at its pitch class
                    T = ctones(e["on"]); r = q - 1
                    while r >= floor and (r % 12 not in T or r % 12 in onsets[e["on"]]): r -= 1
                    if r < floor or (len(e["p"]) > 1 and r in ps): dropped += 1; continue
                    q = r; moved += 1
                ps.append(q)
            if not ps:                                                   # keep the bar's sound: the lowest chord tone above the floor
                T = ctones(e["on"]); q = floor
                while q % 12 not in T: q += 1
                ps = [q]
            e["p"] = sorted(set(ps))
    return dict(moved=moved, dropped=dropped)
