"""RULE_who_sings's count (studies/math_checks_test_songs/fresh_tunes/RULE_who_sings.md, with its amendments), written and
committed BEFORE it is run on any song. Test songs, 1 Jan 2027.

Source: PDMX (Zenodo 15571083), PDMX.csv and mxl.tar.gz in /home/claude/data/pdmx (outside the repository), fetched as
studies/words/pdmx_words.py says. Only scores whose licence field says public domain or CC0 are used.

  python3 count_who_sings.py --selftest      made-up scores only: checks every step on tiny files written here
  python3 count_who_sings.py --select        reads PDMX.csv only; writes selection.json (which files, in index order)
  python3 count_who_sings.py --extract       pulls only those files from mxl.tar.gz
  python3 count_who_sings.py --count         reads them; classifies JOINED / SOLO / neither from the page; cuts lines;
                                             writes per_song.json (every song's G) BEFORE the tests, then results.json

Everything is fixed here; nothing is tuned after a song is read.

Sixth amendment (1 Jan, before PDMX.csv or any score is read): judging research's mends M1-M8 (HOSTILE_RULE_who_sings.md,
branch judging-research, c958472a) taken as RULE_who_sings.md's sixth amendment says: no lyric is a marking (M1); marks name
people, not sections (M2); a part is a voice only if it carries 10 syllables (M3); SOLO needs no chord and no second voice
inside the lead part (M4); the joined lines must be the returning lines, and a song where another part sings a line of its
own while the lead rests is left out (M5); one telling only (M6, applied as a cut); van Elteren's weights are roughly by
size (M7); the run sees a shift of about 0.45 SD at 60 a set (M8)."""
import os, re, sys, json, math, zipfile, tarfile, collections
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__)); D = "/home/claude/data/pdmx"
sys.path.insert(0, os.path.join(HERE, "..", "..", "words"))
STEP = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
# M2: marks name PEOPLE. "Verse", "Refrain" and a rehearsal or direction "Chorus" name sections and count for neither.
# "Full" is left out because "Full organ" names a stop. A PART named Chorus or Choir counts as all.
ALL_MARK = re.compile(r"\b(all|tutti|choir|unison)\b", re.I)
ALL_PART = re.compile(r"\b(chorus|choir|tutti|satb)\b", re.I)
ONE_MARK = re.compile(r"\b(solo|soloist|leader|cantor)\b", re.I)
MIN_SYLL = 10                                                   # M3: a part is sung only if it carries 10 syllables
MAX_PER_SET, MIN_PER_SET = 60, 30

def load(path):
    if path.endswith(".mxl"):
        z = zipfile.ZipFile(path); name = None
        try:
            c = ET.fromstring(z.read("META-INF/container.xml")); rf = c.find(".//rootfile"); name = rf.get("full-path") if rf is not None else None
        except (KeyError, ET.ParseError): pass
        if not name or name not in z.namelist():
            name = next(n for n in z.namelist() if n.endswith((".xml", ".musicxml")) and not n.startswith("META-INF"))
        root = ET.fromstring(z.read(name))
    else: root = ET.parse(path).getroot()
    for el in root.iter():
        if isinstance(el.tag, str) and "}" in el.tag: el.tag = el.tag.split("}", 1)[1]
    return root

def read_score(path):
    """Per part: name; notes of voice 1 as (onset, length, midi or None for a rest, has_syllable); every sounding span of
    the part (any voice); marks (direction words, rehearsal marks, marker-lyrics) with onsets; time signature at start."""
    root = load(path)
    names = {sp.get("id"): ((sp.find("part-name").text or "") if sp.find("part-name") is not None else "") for sp in root.iter("score-part")}
    parts = []; ts = None
    for part in root.findall("part"):
        div = 1; t = 0.0; notes = []; spans = []; marks = []; nly = 0; inner = []; nchord = 0
        for meas in part.findall("measure"):
            pos = 0.0; mlen = 0.0; last_start = 0.0
            for el in meas:
                if el.tag == "attributes":
                    d = el.find("divisions")
                    if d is not None: div = float(d.text)
                    tm = el.find("time")
                    if tm is not None and ts is None and tm.find("beats") is not None:
                        try: ts = (int(tm.find("beats").text), int(tm.find("beat-type").text))
                        except ValueError: pass
                elif el.tag == "backup": pos -= float(el.find("duration").text) / div
                elif el.tag == "forward": pos += float(el.find("duration").text) / div; mlen = max(mlen, pos)
                elif el.tag == "direction":
                    for w in list(el.iter("words")) + list(el.iter("rehearsal")):
                        if w.text and w.text.strip(): marks.append((t + pos, w.text.strip()))
                elif el.tag == "note":
                    if el.find("grace") is not None: continue
                    dur = el.find("duration"); q = float(dur.text) / div if dur is not None else 0.0
                    chord = el.find("chord") is not None
                    start = last_start if chord else pos
                    voice = (el.find("voice").text if el.find("voice") is not None else "1").strip()
                    rest = el.find("rest") is not None
                    if not rest: spans.append((t + start, t + start + q))
                    if not rest and (chord or voice != "1"): inner.append((t + start, t + start + q))
                    if not rest and chord and voice == "1": nchord += 1
                    lys = [l.find("text").text for l in el.findall("lyric") if l.find("text") is not None and l.find("text").text]
                    if voice == "1" and not chord:
                        if rest: midi = None
                        else:
                            p = el.find("pitch")
                            midi = None if p is None else 12 * (int(p.find("octave").text) + 1) + STEP[p.find("step").text] + int(float(p.find("alter").text) if p.find("alter") is not None else 0)
                        tied_on = any(tg.get("type") == "stop" for tg in el.findall("tie"))
                        if tied_on and notes and notes[-1][2] == midi and midi is not None:
                            o, l, m, s = notes[-1]; notes[-1] = (o, l + q, m, s)
                        else:
                            notes.append((t + start, q, midi, bool(lys)))
                            nly += bool(lys)
                    if not chord: last_start = pos; pos += q; mlen = max(mlen, pos)
            t += mlen
        parts.append({"name": names.get(part.get("id"), ""), "notes": notes, "spans": spans, "marks": marks, "n_lyrics": nly,
                      "inner": inner, "n_chord": nchord})
    return parts, (ts or (4, 4))

def voice_parts(parts):   # M3: sung parts only, whatever their names
    return [p for p in parts if any(n[2] is not None for n in p["notes"]) and p["n_lyrics"] >= MIN_SYLL]

def beat_length(ts):
    b, bt = ts
    return 3 * 4 / bt if (bt == 8 and b % 3 == 0 and b > 3) else 4 / bt    # compound metres beat in three

def cut_lines(notes, ts):
    """Lines of the lead part: cut at every rest (or run of rests) of a beat or more. Lines of fewer than 3 notes are dropped."""
    beat = beat_length(ts); lines = []; cur = []; rest_run = 0.0
    for o, q, m, s in notes:
        if m is None:
            rest_run += q
            if rest_run >= beat - 1e-9 and cur: lines.append(cur); cur = []
        else:
            rest_run = 0.0; cur.append((o, q, m))
    if cur: lines.append(cur)
    return [l for l in lines if len(l) >= 3]

def dear_share(line):
    ps = [m for _, _, m in line]; n = len(ps)
    return sum(1 for i in range(n) for j in range(i + 1, n) if ps[j] > ps[i]) / (n * (n - 1) / 2)

def shape(line):  # pitches and rhythm, as the line's identity (exact recurrence; transposition NOT counted as the same)
    return tuple((m, round(q, 4)) for _, q, m in line)

def sounding(line, spans):
    return sum(1 for o, _, _ in line if any(a <= o + 1e-9 < b for a, b in spans)) * 2 >= len(line)

def voices_on(line, others, lead=None):
    """How many voices sound on this line: the lead, plus each other voice part sounding at half or more of its onsets,
    plus one if a chord or a second voice inside the lead part sounds at half or more of them (M4)."""
    k = 1 + sum(1 for p in others if sounding(line, p["spans"]))
    if lead is not None and lead["inner"] and sounding(line, lead["inner"]): k += 1
    return k

def mark_state(o, marks):
    """The people-mark in force at onset o: the last ALL or ONE mark at or before it (M2), else None."""
    st = None
    for t, w in marks:
        if t > o + 1e-9: break
        if ALL_MARK.search(w): st = "all"
        elif ONE_MARK.search(w): st = "one"
    return st

def one_telling(lines):
    """M6 applied as a cut: if the song's first four lines recur whole later, keep only the lines before that recurrence."""
    sh = [shape(l) for l in lines]
    if len(sh) >= 8:
        for j in range(4, len(sh) - 3):
            if sh[j:j + 4] == sh[0:4]: return lines[:j], True
    return lines, False

def own_line_elsewhere(lead, others, ts):
    """M5: another voice part sings a line of its own (3 notes or more) while the lead sounds at under half its onsets."""
    for p in others:
        for l in cut_lines(p["notes"], ts):
            if not sounding(l, lead["spans"]): return True
    return False

def classify(parts, lead, others, R_occ, V):
    """JOINED only where the returning lines are the joined ones (M5); SOLO only with one sung part, no chord or second
    voice inside it (M4) and no all-mark; else neither."""
    marks = sorted(m for p in parts for m in p["marks"])
    part_all = any(ALL_PART.search(p["name"]) for p in parts)
    all_mark = part_all or any(ALL_MARK.search(w) for _, w in marks)
    one_mark = any(ONE_MARK.search(w) for _, w in marks) or any(ONE_MARK.search(p["name"]) for p in parts)
    kR = [voices_on(l, others, lead) for l in R_occ]; kV = [voices_on(l, others, lead) for l in V]
    mean = lambda x: sum(x) / len(x)
    if mean(kR) > mean(kV): return "JOINED", "voices on the returns"
    if all_mark and one_mark:
        aR = mean([mark_state(l[0][0], marks) == "all" for l in R_occ]); aV = mean([mark_state(l[0][0], marks) == "all" for l in V])
        if aR > aV: return "JOINED", "marks on the returns"
    if not others and not lead["n_chord"] and not all_mark and max(kR + kV) == 1: return "SOLO", "one voice"
    if others or lead["inner"] or all_mark: return None, "joined, but not on the returns"
    return None, "neither"

def song_G(path):
    parts, ts = read_score(path)
    vp = voice_parts(parts)
    if not vp: return None
    lead = max(vp, key=lambda p: (p["n_lyrics"], len(p["notes"])))
    others = [p for p in vp if p is not lead]
    if own_line_elsewhere(lead, others, ts): return {"kind": None, "why": "another part sings a line of its own"}
    lines, cut = one_telling(cut_lines(lead["notes"], ts))
    cnt = collections.Counter(shape(l) for l in lines)
    R = {shape(l): l for l in lines if cnt[shape(l)] >= 2}; V = [l for l in lines if cnt[shape(l)] == 1]
    if not R or not V: return {"kind": "?", "why": "no returning line or no other line", "G": None, "n_lines": len(lines), "cut": cut}
    R_occ = [l for l in lines if cnt[shape(l)] >= 2]
    kind, why = classify(parts, lead, others, R_occ, V)
    if kind is None: return {"kind": None, "why": why}
    gR = sum(dear_share(l) for l in R.values()) / len(R); gV = sum(dear_share(l) for l in V) / len(V)
    return {"kind": kind, "why": why, "G": gV - gR, "dear_R": gR, "dear_V": gV, "n_R": len(R), "n_V": len(V), "n_lines": len(lines), "cut": cut,
            "step_R": sum(abs(b[2] - a[2]) for l in R.values() for a, b in zip(l, l[1:])) / max(1, sum(len(l) - 1 for l in R.values())),
            "step_V": sum(abs(b[2] - a[2]) for l in V for a, b in zip(l, l[1:])) / max(1, sum(len(l) - 1 for l in V))}

def van_elteren(strata, larger):
    """Stratified Wilcoxon rank-sum (van Elteren): each genre a stratum, weight 1/(n_s + 1). M7: its weights are roughly BY
    SIZE (a genre of 50 + 50 adds about ten times what 5 + 5 adds), not "each genre alike" as the 21:39 amendment said.
    `larger` is the set whose G is tested for being larger; returns z and one-sided and two-sided p (normal approximation)."""
    T = ET_ = VT = 0.0
    for s in strata.values():
        a, b = s[larger], s["JOINED" if larger == "SOLO" else "SOLO"]
        m, n = len(a), len(b)
        if m == 0 or n == 0: continue
        allv = sorted((v, i) for i, v in enumerate(a + b))
        ranks = [0.0] * (m + n); i = 0
        while i < m + n:
            j = i
            while j + 1 < m + n and allv[j + 1][0] == allv[i][0]: j += 1
            for k in range(i, j + 1): ranks[allv[k][1]] = (i + j) / 2 + 1
            i = j + 1
        w = 1 / (m + n + 1); W = sum(ranks[:m])
        T += w * W; ET_ += w * m * (m + n + 1) / 2; VT += w * w * m * n * (m + n + 1) / 12
    if VT == 0: return None
    z = (T - ET_) / math.sqrt(VT); phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
    return {"z": z, "p_one_sided": 1 - phi(z), "p_two_sided": 2 * (1 - phi(abs(z)))}

def licence_ok(row):
    txt = " ".join(str(row.get(k, "")) for k in row.keys() if "licen" in k.lower()).lower()
    return ("public domain" in txt or "publicdomain" in txt or "cc0" in txt or "/zero/" in txt) and "by-" not in txt.replace("cc0", "")

def select():
    import pandas as pd
    from pdmx_words import category
    d = pd.read_csv(f"{D}/PDMX.csv", low_memory=False)
    lic_cols = [c for c in d.columns if "licen" in c.lower()]
    if not lic_cols: sys.exit("PDMX.csv has no licence column: RULE_who_sings cannot be run as written. Stop and report.")
    d = d[(d.has_lyrics == True) & (d["subset:deduplicated"] == True) & (d["subset:no_license_conflict"] == True) & d.mxl.notna()]
    d = d[d.apply(lambda r: licence_ok(r.to_dict()), axis=1)]
    d = d.assign(genre=d.apply(category, axis=1))
    json.dump({"licence_columns": lic_cols, "rows": [{"mxl": m, "genre": g} for m, g in zip(d.mxl, d.genre)]}, open(os.path.join(HERE, "selection.json"), "w"))
    print(len(d), "scores pass the licence and PDMX's own filters; licence columns:", lic_cols)

def extract():
    want = set(r["mxl"].lstrip("./") for r in json.load(open(os.path.join(HERE, "selection.json")))["rows"])
    with tarfile.open(f"{D}/mxl.tar.gz") as tf:
        for m in tf:
            if m.name.lstrip("./") in want: tf.extract(m, f"{D}/x", filter="data")

def count():
    rows = json.load(open(os.path.join(HERE, "selection.json")))["rows"]
    taken = {"JOINED": [], "SOLO": []}; why = collections.Counter(); per = []
    for r in rows:                                   # PDMX's own index order; stop a set at 60
        if all(len(v) >= MAX_PER_SET for v in taken.values()): break
        path = os.path.join(D, "x", r["mxl"].lstrip("./"))
        if not os.path.exists(path): why["missing"] += 1; continue
        try: g = song_G(path)
        except Exception: why["unreadable"] += 1; continue
        if g is None: why["no voice part"] += 1; continue
        if g["kind"] is None: why[g["why"]] += 1; continue
        if g.get("G") is None: why["no returning line or no other line"] += 1; continue
        if len(taken[g["kind"]]) >= MAX_PER_SET: continue
        taken[g["kind"]].append(r["mxl"]); per.append(dict(g, mxl=r["mxl"], genre=r["genre"]))
    # match by genre: only genres with songs in both sets
    genres = {s["genre"] for s in per if s["kind"] == "JOINED"} & {s["genre"] for s in per if s["kind"] == "SOLO"}
    kept = [s for s in per if s["genre"] in genres]
    json.dump({"songs": kept, "left_out_unmatched": len(per) - len(kept), "reasons": dict(why)}, open(os.path.join(HERE, "per_song.json"), "w"), indent=1)
    n = collections.Counter(s["kind"] for s in kept)
    out = {"n": dict(n), "genres": sorted(genres), "reasons": dict(why),
           "cut_to_one_telling": {k: sum(s["cut"] for s in kept if s["kind"] == k) for k in n},
           "mean_n_lines": {k: sum(s["n_lines"] for s in kept if s["kind"] == k) / n[k] for k in n if n[k]},
           "why_by_set": {k: dict(collections.Counter(s["why"] for s in kept if s["kind"] == k)) for k in n},
           "M8": "at 60 a set the test sees a shift of about 0.45 SD (0.65 SD at 30); a null is 'no difference shown', not 'the same'",
           "M7": "van Elteren's weights, roughly by size"}
    if n["JOINED"] < MIN_PER_SET or n["SOLO"] < MIN_PER_SET:
        out["verdict"] = "VOID for want of songs (fewer than 30 in a set after matching)"
    else:
        strata = {g: {"JOINED": [s["G"] for s in kept if s["genre"] == g and s["kind"] == "JOINED"],
                      "SOLO": [s["G"] for s in kept if s["genre"] == g and s["kind"] == "SOLO"]} for g in genres}
        solo_larger = van_elteren(strata, "SOLO")
        out["van_elteren_SOLO_larger"] = solo_larger
        out["first_principles"] = "STRUCK (G larger in SOLO, one-sided p < .05)" if solo_larger["p_one_sided"] < 0.05 else "not struck"
        out["deep_reading"] = "STRUCK (G differs, two-sided p < .05)" if solo_larger["p_two_sided"] < 0.05 else "holds (no difference shown)"
        out["reported_mean_G"] = {k: sum(s["G"] for s in kept if s["kind"] == k) / n[k] for k in n}
        out["reported_G_above_nought"] = {k: sum(s["G"] > 0 for s in kept if s["kind"] == k) for k in n}
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1); print(json.dumps(out, indent=1))

# ---------- self-test on made-up scores (no song) ----------
def _ev(ev, voice=1, ly="la"):
    if ev == "r": return f'<note><rest/><duration>1</duration><voice>{voice}</voice></note>'
    if isinstance(ev, dict):
        out = _ev(ev["n"], voice, ev.get("ly", ly))
        for c in ev.get("chord", []):
            out += f'<note><chord/><pitch><step>{c[0]}</step><octave>{c[1]}</octave></pitch><duration>1</duration><voice>{voice}</voice></note>'
        return out
    lyt = f'<lyric><text>{ly}</text></lyric>' if ly else ''
    return f'<note><pitch><step>{ev[0]}</step><octave>{ev[1]}</octave></pitch><duration>1</duration><voice>{voice}</voice>{lyt}</note>'

def _xml(parts, marks=()):
    """parts: (name, bars, sung); a bar is a list of events, or a pair (voice-1 events, voice-2 events).
    marks: (bar, text, 'words' or 'rehearsal'), put in the first part."""
    head = '<?xml version="1.0"?><score-partwise><part-list>' + "".join(f'<score-part id="P{i}"><part-name>{p[0]}</part-name></score-part>' for i, p in enumerate(parts)) + '</part-list>'
    body = ""
    for i, (n, bars, sung) in enumerate(parts):
        body += f'<part id="P{i}">'
        for bi, bar in enumerate(bars):
            body += '<measure>' + ('<attributes><divisions>1</divisions><time><beats>4</beats><beat-type>4</beat-type></time></attributes>' if bi == 0 else '')
            for (bn, w, kind) in marks:
                if i == 0 and bn == bi: body += f'<direction><direction-type><{kind}>{w}</{kind}></direction-type></direction>'
            v1, v2 = bar if isinstance(bar, tuple) else (bar, None)
            body += "".join(_ev(e, 1, "la" if sung else None) for e in v1)
            if v2:
                body += f'<backup><duration>{len(v1)}</duration></backup>' + "".join(_ev(e, 2, None) for e in v2)
            body += '</measure>'
        body += '</part>'
    return head + body + '</score-partwise>'

def selftest():
    import tempfile
    d = tempfile.mkdtemp(); R4 = ["r"] * 4
    A = ["C4", "D4", "E4", "r"]; B = ["G4", "E4", "C4", "r"]; C = ["E4", "G4", "A4", "r"]; X = ["A4", "G4", "F4", "r"]
    Y = ["F4", "A4", "G4", "r"]; Z = ["D4", "F4", "E4", "r"]
    solo = [A, B, A, C, A, X, A, B]                             # A returns (four times), B twice, C and X once
    def run(name, parts, marks=()):
        f = os.path.join(d, name + ".xml"); open(f, "w").write(_xml(parts, marks)); return song_G(f)
    g1 = run("solo", [("Voice", solo, True)]); print("SOLO test:", g1)
    assert g1["kind"] == "SOLO" and g1["n_R"] == 2 and g1["n_V"] == 2
    exp = ((dear_share([(0, 1, 64), (0, 1, 67), (0, 1, 69)]) + dear_share([(0, 1, 69), (0, 1, 67), (0, 1, 65)])) / 2
           - (dear_share([(0, 1, 60), (0, 1, 62), (0, 1, 64)]) + dear_share([(0, 1, 67), (0, 1, 64), (0, 1, 60)])) / 2)
    assert abs(g1["G"] - exp) < 1e-9, (g1["G"], exp)
    # R1 (M1): a sung "All" and a rehearsal mark "Verse 2" leave a one-voice song SOLO
    allsung = [list(b) for b in solo]; allsung[3] = [{"n": "E4", "ly": "All"}, "G4", "A4", "r"]
    assert run("r1", [("Voice", allsung, True)], [(4, "Verse 2", "rehearsal")])["kind"] == "SOLO"
    # R2 (M2): section marks Verse and Chorus leave it SOLO; "Full organ" too
    assert run("r2", [("Voice", solo, True)], [(0, "Verse", "rehearsal"), (4, "Chorus", "rehearsal"), (0, "Full organ", "words")])["kind"] == "SOLO"
    # R3 (M3): an unsung part named Electric Bass playing on some lines leaves it SOLO
    bass = [A if i in (1, 3) else R4 for i in range(8)]
    assert run("r3", [("Voice", solo, True), ("Electric Bass", bass, False)])["kind"] == "SOLO"
    # R4 (M4): chords on voice 1, or a second voice in the same part, on every line: not SOLO
    ch = [[{"n": e, "chord": ["C3"]} if e != "r" else e for e in b] for b in solo]
    assert run("r4a", [("Voice", ch, True)])["kind"] is None
    v2 = [(b, ["C3", "C3", "C3", "r"]) for b in solo]
    assert run("r4b", [("Voice", v2, True)])["kind"] is None
    # M5: a second voice on the returning line A -> JOINED; on the one-off lines only -> not JOINED
    alto = [A if b is A else R4 for b in solo]
    g = run("m5a", [("Soprano", solo, True), ("Alto", alto, True)]); assert g["kind"] == "JOINED" and g["why"] == "voices on the returns", g
    solo2 = [A, C, A, X, A, Y, A, Z]; alto2 = [b if b is not A else R4 for b in solo2]
    g = run("m5b", [("Soprano", solo2, True), ("Alto", alto2, True)]); assert g["kind"] is None and g["why"] == "joined, but not on the returns", g
    # M5: a Choir part sings the refrain while the Solo part rests -> left out
    solo3 = [C if i % 2 == 0 else R4 for i in range(8)]; solo3[2] = X; solo3[4] = Y; solo3[6] = Z
    solo3 = [A, R4, C, R4, A, R4, X, R4] + [A, Y, A, Z]
    choir = [R4, B, R4, B, R4, B, R4, B] + [R4] * 4
    g = run("m5c", [("Solo", solo3, True), ("Choir", choir, True)]); assert g["why"] == "another part sings a line of its own", g
    # marks tied to the returns: "Solo" before the one-off lines, "All" before the returning ones -> JOINED by marks
    mk = [(i, "All" if solo[i] is A else "Solo", "words") for i in range(8)]
    g = run("marks", [("Voice", solo, True)], mk); assert g["kind"] == "JOINED" and g["why"] == "marks on the returns", g
    mk2 = [(i, "Solo" if solo[i] is A else "All", "words") for i in range(8)]
    assert run("marks2", [("Voice", solo, True)], mk2)["kind"] is None
    # M6: a tune written out twice is cut to one telling; G is the first telling's
    g = run("twice", [("Voice", solo + solo, True)]); assert g["cut"] and g["n_lines"] == 8 and abs(g["G"] - g1["G"]) < 1e-9, g
    assert dear_share([(0, 1, 60), (0, 1, 62), (0, 1, 64)]) == 1.0 and dear_share([(0, 1, 64), (0, 1, 62), (0, 1, 60)]) == 0.0
    strata = {"x": {"SOLO": [0.5, 0.6, 0.7], "JOINED": [0.1, 0.2, 0.3]}}
    assert van_elteren(strata, "SOLO")["z"] > 0
    print("self-test passed: R1-R6 of judging research's hostile reading now come out as what they are (M1-M6); G and the test as written")

if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    {"--selftest": selftest, "--select": select, "--extract": extract, "--count": count}[a[0]]()
