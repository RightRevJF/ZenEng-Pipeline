"""RULE_who_sings's count (studies/math_checks_test_songs/fresh_tunes/RULE_who_sings.md, with its amendments), written and
committed BEFORE it is run on any song. Test songs, 1 Jan 2027.

Source: PDMX (Zenodo 15571083), PDMX.csv and mxl.tar.gz in /home/claude/data/pdmx (outside the repository), fetched as
studies/words/pdmx_words.py says. Only scores whose licence field says public domain or CC0 are used.

  python3 count_who_sings.py --selftest      made-up scores only: checks every step on tiny files written here
  python3 count_who_sings.py --select        reads PDMX.csv only; writes selection.json (which files, in index order)
  python3 count_who_sings.py --extract       pulls only those files from mxl.tar.gz
  python3 count_who_sings.py --count         reads them; classifies JOINED / SOLO / neither from the page; cuts lines;
                                             writes per_song.json (every song's G) BEFORE the tests, then results.json

Everything is fixed here; nothing is tuned after a song is read."""
import os, re, sys, json, math, zipfile, tarfile, collections
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__)); D = "/home/claude/data/pdmx"
sys.path.insert(0, os.path.join(HERE, "..", "..", "words"))
STEP = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ALL_MARK = re.compile(r"\b(chorus|refrain|tutti|all|full|choir)\b", re.I)
ONE_MARK = re.compile(r"\b(solo|verse|soloist|leader|cantor)\b", re.I)
LYRIC_MARK = re.compile(r"^\s*(chorus|refrain|solo|all|tutti)\s*[:.]?\s*$", re.I)   # a lyric syllable that IS a marker
VOICE = re.compile(r"sop|alt|ten|bass|bari|voice|vocal|choir|chor|harmon|backing|lead|singer|vox|stimme|solo", re.I)
INST = re.compile(r"piano|organ|guitar|violin|flute|drum|keyboard|string|bass guitar|synth|cello|trumpet|sax|clarinet|harp|ukulele|accordion", re.I)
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
        div = 1; t = 0.0; notes = []; spans = []; marks = []; nly = 0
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
                    lys = [l.find("text").text for l in el.findall("lyric") if l.find("text") is not None and l.find("text").text]
                    for ly in lys:
                        if LYRIC_MARK.match(ly): marks.append((t + start, ly.strip()))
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
        parts.append({"name": names.get(part.get("id"), ""), "notes": notes, "spans": spans, "marks": marks, "n_lyrics": nly})
    return parts, (ts or (4, 4))

def voice_parts(parts):
    return [p for p in parts if any(n[2] is not None for n in p["notes"]) and (p["n_lyrics"] >= 10 or (VOICE.search(p["name"]) and not INST.search(p["name"])))]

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

def voices_on(line, others):
    """How many voice parts sound on this line: the lead, plus each other voice part sounding at half or more of its onsets."""
    k = 1
    for p in others:
        hit = sum(1 for o, _, _ in line if any(a <= o + 1e-9 < b for a, b in p["spans"]))
        if hit * 2 >= len(line): k += 1
    return k

def classify(parts, lines, lead, others):
    text = " ".join([p["name"] for p in parts] + [w for p in parts for _, w in p["marks"]])
    all_mark, one_mark = bool(ALL_MARK.search(text)), bool(ONE_MARK.search(text))
    if all_mark and one_mark: return "JOINED", "marks"
    ks = [voices_on(l, others) for l in lines]
    if others and any(k >= 2 for k in ks) and any(k == 1 for k in ks): return "JOINED", "voices"
    if not others and not all_mark: return "SOLO", "one voice"
    return None, "neither"

def song_G(path):
    parts, ts = read_score(path)
    vp = voice_parts(parts)
    if not vp: return None
    lead = max(vp, key=lambda p: (p["n_lyrics"], len(p["notes"])))
    others = [p for p in vp if p is not lead]
    lines = cut_lines(lead["notes"], ts)
    kind, why = classify(parts, lines, lead, others)
    if kind is None: return {"kind": None, "why": why}
    cnt = collections.Counter(shape(l) for l in lines)
    R = {shape(l): l for l in lines if cnt[shape(l)] >= 2}; V = [l for l in lines if cnt[shape(l)] == 1]
    if not R or not V: return {"kind": kind, "why": why, "G": None, "n_lines": len(lines)}
    gR = sum(dear_share(l) for l in R.values()) / len(R); gV = sum(dear_share(l) for l in V) / len(V)
    return {"kind": kind, "why": why, "G": gV - gR, "dear_R": gR, "dear_V": gV, "n_R": len(R), "n_V": len(V), "n_lines": len(lines),
            "step_R": sum(abs(b[2] - a[2]) for l in R.values() for a, b in zip(l, l[1:])) / max(1, sum(len(l) - 1 for l in R.values())),
            "step_V": sum(abs(b[2] - a[2]) for l in V for a, b in zip(l, l[1:])) / max(1, sum(len(l) - 1 for l in V))}

def van_elteren(strata, larger):
    """Stratified Wilcoxon rank-sum (van Elteren): each genre a stratum, weight 1/(n_s + 1), so genres count alike.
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
        if g["kind"] is None: why["neither JOINED nor SOLO"] += 1; continue
        if g.get("G") is None: why[f"{g['kind']}: no returning line or no other line"] += 1; continue
        if len(taken[g["kind"]]) >= MAX_PER_SET: continue
        taken[g["kind"]].append(r["mxl"]); per.append(dict(g, mxl=r["mxl"], genre=r["genre"]))
    # match by genre: only genres with songs in both sets
    genres = {s["genre"] for s in per if s["kind"] == "JOINED"} & {s["genre"] for s in per if s["kind"] == "SOLO"}
    kept = [s for s in per if s["genre"] in genres]
    json.dump({"songs": kept, "left_out_unmatched": len(per) - len(kept), "reasons": dict(why)}, open(os.path.join(HERE, "per_song.json"), "w"), indent=1)
    n = collections.Counter(s["kind"] for s in kept)
    out = {"n": dict(n), "genres": sorted(genres), "reasons": dict(why)}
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
def _xml(parts, marks=()):
    head = '<?xml version="1.0"?><score-partwise><part-list>' + "".join(f'<score-part id="P{i}"><part-name>{n}</part-name></score-part>' for i, (n, _) in enumerate(parts)) + '</part-list>'
    body = ""
    for i, (n, bars) in enumerate(parts):
        body += f'<part id="P{i}">'
        for bi, bar in enumerate(bars):
            body += '<measure>' + ('<attributes><divisions>1</divisions><time><beats>4</beats><beat-type>4</beat-type></time></attributes>' if bi == 0 else '')
            for (bn, w) in marks:
                if i == 0 and bn == bi: body += f'<direction><direction-type><words>{w}</words></direction-type></direction>'
            for ev in bar:
                if ev == "r": body += '<note><rest/><duration>1</duration><voice>1</voice></note>'
                else:
                    step, octv = ev[0], int(ev[1])
                    body += f'<note><pitch><step>{step}</step><octave>{octv}</octave></pitch><duration>1</duration><voice>1</voice><lyric><text>la</text></lyric></note>'
            body += '</measure>'
        body += '</part>'
    return head + body + '</score-partwise>'

def selftest():
    import tempfile
    d = tempfile.mkdtemp()
    A = ["C4", "D4", "E4", "r"]; B = ["G4", "E4", "C4", "r"]; C = ["E4", "G4", "A4", "r"]; X = ["A4", "G4", "F4", "r"]
    solo = [A, B, A, C, A, X, A, B]                             # A returns (four times), B twice, C and X once
    f1 = os.path.join(d, "solo.xml"); open(f1, "w").write(_xml([("Voice", solo)]))
    g1 = song_G(f1); print("SOLO test:", g1)
    assert g1["kind"] == "SOLO" and g1["n_R"] == 2 and g1["n_V"] == 2
    exp = ((dear_share([(0, 1, 64), (0, 1, 67), (0, 1, 69)]) + dear_share([(0, 1, 69), (0, 1, 67), (0, 1, 65)])) / 2
           - (dear_share([(0, 1, 60), (0, 1, 62), (0, 1, 64)]) + dear_share([(0, 1, 67), (0, 1, 64), (0, 1, 60)])) / 2)
    assert abs(g1["G"] - exp) < 1e-9, (g1["G"], exp)
    f2 = os.path.join(d, "marked.xml"); open(f2, "w").write(_xml([("Voice", solo)], marks=[(0, "Solo"), (1, "Chorus")]))
    assert song_G(f2)["kind"] == "JOINED" and song_G(f2)["why"] == "marks"
    quiet = [["r"] * 4] * 8; alto = [A if i in (0, 2) else ["r"] * 4 for i in range(8)]
    f3 = os.path.join(d, "voices.xml"); open(f3, "w").write(_xml([("Soprano", solo), ("Alto", alto)]))
    g3 = song_G(f3); assert g3["kind"] == "JOINED" and g3["why"] == "voices", g3
    f4 = os.path.join(d, "allmark_one_voice.xml"); open(f4, "w").write(_xml([("Voice", solo)], marks=[(1, "All")]))
    assert song_G(f4)["kind"] is None
    assert dear_share([(0, 1, 60), (0, 1, 62), (0, 1, 64)]) == 1.0 and dear_share([(0, 1, 64), (0, 1, 62), (0, 1, 60)]) == 0.0
    strata = {"x": {"SOLO": [0.5, 0.6, 0.7], "JOINED": [0.1, 0.2, 0.3]}}
    assert van_elteren(strata, "SOLO")["z"] > 0
    print("self-test passed: SOLO and JOINED (by marks, by voices) read from the page; neither left out; G and the test as written")

if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    {"--selftest": selftest, "--select": select, "--extract": extract, "--count": count}[a[0]]()
