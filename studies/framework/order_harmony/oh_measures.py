"""oh_measures.py: measures that read a song's ORDER and its CHORDS (songwriting session, 9 Dec 2026).

Why this exists. J4 (judging research, 0a04a57e) found that all 45 measures we held fail the floor: none puts a song above its own
damaged copy in 60% of pairs, because they read a song without its order (shuffled lines and sections read the same) and none reads
the chord symbols (108 of 108 chord-damage pairs read as identical). These measures are built from rules the paper already has
(searched first, fix 970) and that need the order of the notes against the chords and the words. Each says why. Higher is better.

    python3 oh_measures.py <record.json[.gz]> [--key Dm] [--turn 55=D]

Reads both record forms (the print chain's .song.json and a production song_record), as degrade.py writes them.

  DOWNBEAT_FIT    share of sung notes that start on a bar's first beat and are a tone of the chord sounding there.
                  Why: the note on the downbeat is heard against the chord; kept songs put a chord tone there 72% of the time
                  (fix 432; 431: an agreed measure on Billboard and Rolling Stone).
  HELD_FIT        share of held notes (a beat or longer, or a line's last note) that are tones of their chord.
                  Why: a long note against the wrong chord is heard as a clash (fix 833; 375: a chord's own tones count).
  CADENCE         each sung section's close, three parts averaged: its last note is a tone of the home chord; the chord
                  under it is the home chord; the chord before it is V, IV, vii or bVII of the key.
                  Why: a section is heard to end where melody and harmony arrive home together (27.23; 27.29's "what comes
                  before each tonic", fix 173).
  LINE_END_HOLD   share of lines whose last note is at least 1.5 times the line's median length.
                  Why: a sung line closes by lengthening its last note (27.38's line-end holds, fix 224).
  STRESS_BEAT     P(on a beat | stressed syllable) minus P(on a beat | unstressed), mapped to 0..1.
                  Why: English stress belongs on the strong beats (749.5 to 749.7).
  TOP_ON_STRESS   share of lines whose highest note falls on a stressed syllable.
                  Why: the top of a line draws the ear; on a weak syllable it bends the word (prosody, 749.5; the design gates).
  RETURN_KEPT     among lines whose words repeat an earlier line, the share sung to the earlier line's intervals.
                  Why: a repeated line sung to its own tune is how a hook is learned (181; Window 108: the engine repeats too little).
  REFRAIN_CLIMB   refrains in order: each refrain's top at or above the one before (110, 117, 133), and each refrain's
                  median at or above the verse before it (the lift). Averaged.
  PART_CELLS      the accompaniment's variety: for each pitched part, distinct one-bar cells (onset places and chord sizes)
                  over its bars with notes; averaged over parts, then averaged with the share of section boundaries where
                  the set of sounding parts changes. Why: the raters' named faults ("almost non-stop" piano figure, "block
                  triads", "generic" cello; V3's rating, 29 Nov) and J3's lead (instruments entering and leaving).
  OH_COMPOSITE    the mean of the measures the song has.
"""
import json, gzip, re, sys, statistics, collections

PCS = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
QUAL = [("maj7", [0, 4, 7, 11]), ("m7b5", [0, 3, 6, 10]), ("dim7", [0, 3, 6, 9]), ("dim", [0, 3, 6]), ("aug", [0, 4, 8]),
        ("sus2", [0, 2, 7]), ("sus4", [0, 5, 7]), ("sus", [0, 5, 7]), ("m7", [0, 3, 7, 10]), ("min", [0, 3, 7]), ("m", [0, 3, 7]),
        ("7", [0, 4, 7, 10]), ("6", [0, 4, 7, 9]), ("", [0, 4, 7])]
MEASURES = ["DOWNBEAT_FIT", "HELD_FIT", "CADENCE", "LINE_END_HOLD", "STRESS_BEAT", "TOP_ON_STRESS", "RETURN_KEPT", "REFRAIN_CLIMB",
            "PART_CELLS"]


def pc_of(name):
    m = re.match(r"([A-G])([#b]?)", name)
    return (PCS[m.group(1)] + (1 if m.group(2) == "#" else -1 if m.group(2) == "b" else 0)) % 12


def parse_chord(sym):
    """symbol -> (root pc, set of pcs) or None"""
    s = (sym or "").strip()
    m = re.match(r"([A-G][#b]?)(.*)", s)
    if not m: return None
    root = pc_of(m.group(1)); rest = m.group(2); bass = None
    if "/" in rest:
        rest, b = rest.split("/", 1)
        if re.match(r"[A-G]", b): bass = pc_of(b)
    for q, ivs in QUAL:
        if rest.startswith(q):
            pcs = {(root + i) % 12 for i in ivs}
            tail = rest[len(q):]
            if "9" in tail or "add9" in rest or "add2" in rest: pcs.add((root + 2) % 12)
            if "7" in tail and q not in ("maj7", "m7", "7", "m7b5", "dim7"): pcs.add((root + 10) % 12)
            if bass is not None: pcs.add(bass)
            return root, pcs
    return root, {(root + i) % 12 for i in (0, 4, 7)}


def key_tonic(k):
    """'G major' / 'D minor' / 'Dm' / 'D' -> (tonic pc, minor?)"""
    k = k.strip(); minor = "minor" in k or bool(re.match(r"^[A-G][#b]?m$", k))
    return pc_of(k), minor


class Rec:
    def __init__(self, r, key=None, turns=None):
        self.r = r
        if "lead" in r:                                    # production song_record
            self.notes = sorted([dict(on=n["on"], dur=n["dur"], midi=n["midi"], sec=n["sec"], line=n.get("line", 0),
                                      text=n.get("text", ""), stress=n.get("stress")) for n in r["lead"] if n["dur"] > 0],
                                key=lambda n: (n["on"], n["midi"]))
            self.bars = [(b["start"], b["start"] + b["len"], b.get("meter", "4/4"), b.get("key")) for b in r["bars"]]
            self.chords = []
            for i, sym in enumerate(r["chords2"]):
                s, e, _, _ = self.bars[i // 2]; h = (e - s) // 2
                self.chords.append((s + (i % 2) * h, s + (i % 2 + 1) * h, sym))
            self.kinds = {p[0]: p[4] if len(p) > 4 else p[0] for p in r.get("plan", [])}
            self.parts = {k: v for k, v in (r.get("parts") or {}).items()}
        else:                                              # print chain .song.json
            m = r["melody"]
            self.notes = sorted([dict(on=n["on"], dur=n["dur"], midi=n["midi"], sec=n["sec"], line=n.get("line", 0),
                                      text=n.get("text", ""), stress=n.get("stress")) for n in m["notes"] if n["dur"] > 0],
                                key=lambda n: (n["on"], n["midi"]))
            bar = r.get("bar", 36); metre = r.get("metre", "4/4"); t = 0; self.bars = []; self.chords = []
            if key is None:
                tk = r["key"]; key = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"][tk["tonic_midi"] % 12]
                if tk.get("mode", "").startswith("min") or tk.get("minor"): key += "m"
            for f in r["form"]:
                name, nb = f[0], f[2]
                cl = r["chords"].get(name, [])
                for j in range(nb):
                    self.bars.append((t, t + bar, metre, None))
                    if j < len(cl) and cl[j]:
                        syms = cl[j].split(); w = bar // len(syms)
                        for q, sym in enumerate(syms): self.chords.append((t + q * w, t + (q + 1) * w, sym))
                    t += bar
            self.kinds = {f[0]: f[1] for f in r["form"]}
            self.parts = {k: v for k, v in (r.get("parts") or {}).items() if k not in ("harmony",)}
        # key in force at each bar
        bk = []
        cur = key
        for i, b in enumerate(self.bars):
            if turns and (i + 1) in turns: cur = turns[i + 1]
            bk.append(b[3] if b[3] else cur)
        self.barkey = [key_tonic(k) for k in bk]
        self.bstarts = [b[0] for b in self.bars]

    def bar_of(self, t):
        lo, hi = 0, len(self.bars) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self.bstarts[mid] <= t: lo = mid
            else: hi = mid - 1
        return lo

    def beat(self, t):
        s, e, met, _ = self.bars[self.bar_of(t)]
        return 18 if met in ("6/8", "9/8", "12/8") else 12

    def chord_at(self, t):
        for s, e, sym in self.chords:
            if s <= t < e: return parse_chord(sym)
        return None

    def chord_idx(self, t):
        for i, (s, e, sym) in enumerate(self.chords):
            if s <= t < e: return i
        return None

    def lines(self):
        d = collections.OrderedDict()
        for n in self.notes: d.setdefault((n["sec"], n["line"]), []).append(n)
        return list(d.items())

    def sections(self):
        d = collections.OrderedDict()
        for n in self.notes: d.setdefault(n["sec"], []).append(n)
        return list(d.items())

    def kind(self, sec):
        k = str(self.kinds.get(sec, sec)).lower()
        if "chorus" in k or "refrain" in k: return "chorus"
        if "verse" in k: return "verse"
        return k


def share(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def downbeat_fit(R):
    out = []
    for n in R.notes:
        b = R.bar_of(n["on"])
        if n["on"] == R.bstarts[b]:
            c = R.chord_at(n["on"])
            if c: out.append(n["midi"] % 12 in c[1])
    return share(out)


def held_fit(R):
    last = {id(ns[-1]) for _, ns in R.lines()}
    out = []
    for n in R.notes:
        if n["dur"] >= R.beat(n["on"]) or id(n) in last:
            c = R.chord_at(n["on"])
            if c: out.append(n["midi"] % 12 in c[1])
    return share(out)


def cadence(R):
    scores = []
    for sec, ns in R.sections():
        n = ns[-1]; b = R.bar_of(n["on"]); ton, minor = R.barkey[b]
        home = {ton, (ton + (3 if minor else 4)) % 12, (ton + 7) % 12}
        c = R.chord_at(n["on"]); i = R.chord_idx(n["on"])
        parts = [n["midi"] % 12 in home, bool(c and c[0] == ton)]
        prev = None
        if i is not None:
            j = i - 1
            while j >= 0:
                p = parse_chord(R.chords[j][2])
                if p and c and p[0] != c[0]: prev = p; break
                if p and not c: prev = p; break
                j -= 1
        parts.append(bool(prev and (prev[0] - ton) % 12 in (5, 7, 10, 11)))
        scores.append(sum(parts) / 3)
    return share(scores)


def line_end_hold(R):
    out = []
    for _, ns in R.lines():
        if len(ns) < 3: continue
        med = statistics.median(x["dur"] for x in ns)
        out.append(ns[-1]["dur"] >= 1.5 * med)
    return share(out)


def stress_beat(R):
    st, un = [], []
    for n in R.notes:
        if n["stress"] is None: continue
        on = n["on"] - R.bstarts[R.bar_of(n["on"])]
        (st if n["stress"] else un).append(on % R.beat(n["on"]) == 0)
    if len(st) < 5 or len(un) < 5: return None
    return (share(st) - share(un) + 1) / 2


def top_on_stress(R):
    out = []
    for _, ns in R.lines():
        if len(ns) < 3 or any(x["stress"] is None for x in ns): continue
        top = max(x["midi"] for x in ns)
        first = next(x for x in ns if x["midi"] == top)
        out.append(bool(first["stress"]))
    return share(out) if out else None


def _words(ns):
    return " ".join(re.sub(r"[^a-z']", "", (x["text"] or "").lower()) for x in ns).strip()


def return_kept(R):
    seen = {}; out = []
    for _, ns in R.lines():
        w = _words(ns)
        if len(w) < 6: continue
        iv = tuple(b["midi"] - a["midi"] for a, b in zip(ns, ns[1:]))
        if w in seen: out.append(iv == seen[w])
        else: seen[w] = iv
    return share(out) if out else None


def refrain_climb(R):
    secs = R.sections(); out = []; prev_top = None; last_verse_med = None
    for sec, ns in secs:
        k = R.kind(sec)
        if k == "verse": last_verse_med = statistics.median(x["midi"] for x in ns)
        if k == "chorus":
            top = max(x["midi"] for x in ns); med = statistics.median(x["midi"] for x in ns)
            if prev_top is not None: out.append(top >= prev_top)
            if last_verse_med is not None: out.append(med >= last_verse_med)
            prev_top = top
    return share(out) if out else None


def part_cells(R):
    pitched = {k: v for k, v in R.parts.items() if v and k not in ("drums", "perc", "percussion")}
    if not pitched: return None
    var = []
    active_by_sec = collections.OrderedDict()
    secstart = []
    for sec, ns in R.sections(): secstart.append((ns[0]["on"], sec))
    for name, evs in pitched.items():
        cells = collections.defaultdict(list)
        for e in evs:
            if e.get("dur", 0) <= 0 or not e.get("p"): continue
            b = R.bar_of(e["on"]); cells[b].append((e["on"] - R.bstarts[b], len(e["p"])))
        if len(cells) >= 4:
            var.append(len({tuple(sorted(v)) for v in cells.values()}) / len(cells))
    # texture change at section boundaries: the set of parts sounding in each sung section
    bounds = [s for s, _ in secstart] + [10 ** 9]
    sets = []
    for i in range(len(secstart)):
        a, z = bounds[i], bounds[i + 1]
        sets.append(frozenset(k for k, v in R.parts.items() if v and any(a <= e["on"] < z and e.get("dur", 0) > 0 for e in v)))
    ch = [sets[i] != sets[i - 1] for i in range(1, len(sets))]
    parts = [share(var) if var else None, share(ch) if ch else None]
    return share(parts)


FUNCS = dict(DOWNBEAT_FIT=downbeat_fit, HELD_FIT=held_fit, CADENCE=cadence, LINE_END_HOLD=line_end_hold, STRESS_BEAT=stress_beat,
             TOP_ON_STRESS=top_on_stress, RETURN_KEPT=return_kept, REFRAIN_CLIMB=refrain_climb, PART_CELLS=part_cells)


def load(path):
    return json.load(gzip.open(path)) if path.endswith(".gz") else json.load(open(path))


def measure(r, key=None, turns=None):
    R = Rec(r, key, turns)
    out = {k: f(R) for k, f in FUNCS.items()}
    out["OH_COMPOSITE"] = share([v for v in out.values()])
    return out


if __name__ == "__main__":
    a = sys.argv[1:]; key = None; turns = {}
    if "--key" in a: key = a[a.index("--key") + 1]
    for i, x in enumerate(a):
        if x == "--turn": b, k = a[i + 1].split("="); turns[int(b)] = k
    print(json.dumps(measure(load(a[0]), key, turns or None), indent=1))


def cadence_arrival(R):
    """CADENCE_ARRIVAL (rewrite of CADENCE, maintainer 18:46: reward motion INTO home). The share of sung lines whose close is a
    prepared arrival: the chord under the line's last note has the key's tonic as root, the last different chord before it (within
    two bars) is V, IV, vii or bVII of the key, and the last note is a tone of the home triad. A line closing on a held tonic with no
    chord moving into it scores 0, so a tonic-throughout copy reads 0. Why: closure is heard where harmony and tune move into home
    together (27.23; 27.29's 'what comes before each tonic', 173)."""
    out = []
    for _, ns in R.lines():
        n = ns[-1]; b = R.bar_of(n["on"]); ton, minor = R.barkey[b]
        home = {ton, (ton + (3 if minor else 4)) % 12, (ton + 7) % 12}
        c = R.chord_at(n["on"]); i = R.chord_idx(n["on"]); ok = False
        if c and c[0] == ton and n["midi"] % 12 in home and i is not None:
            j = i - 1; lim = R.bstarts[max(0, b - 2)]
            while j >= 0 and R.chords[j][1] > lim:
                p = parse_chord(R.chords[j][2])
                if p and p[0] != ton:
                    ok = (p[0] - ton) % 12 in (5, 7, 10, 11); break
                j -= 1
        out.append(ok)
    return share(out)


def cadence_in(R):
    """CADENCE_IN: CADENCE_ARRIVAL with the approach chord inside the same sung section as the arrival (RESULT_cadence.md: a tonic
    section after an untouched section's V was counted across the boundary)."""
    first = {}
    for sec, ns in R.sections(): first[sec] = R.bstarts[R.bar_of(ns[0]["on"])]
    out = []
    for (sec, _), ns in R.lines():
        n = ns[-1]; b = R.bar_of(n["on"]); ton, minor = R.barkey[b]
        home = {ton, (ton + (3 if minor else 4)) % 12, (ton + 7) % 12}
        c = R.chord_at(n["on"]); i = R.chord_idx(n["on"]); ok = False
        if c and c[0] == ton and n["midi"] % 12 in home and i is not None:
            j = i - 1; lim = max(R.bstarts[max(0, b - 2)], first[sec])
            while j >= 0 and R.chords[j][1] > lim:
                p = parse_chord(R.chords[j][2])
                if p and p[0] != ton:
                    ok = R.chords[j][0] >= first[sec] and (p[0] - ton) % 12 in (5, 7, 10, 11); break
                j -= 1
        out.append(ok)
    return share(out)


def part_motion(R):
    """PART_MOTION (rewrite of PART_CELLS, maintainer 18:46: vector 65's INNER_MOTION as a floor inside a section). For each sung
    section and each pitched part with 4 or more attacks in it: the mean of (a) distinct one-bar cells over the part's bars with notes
    in the section and (b) INNER_MOTION, the share of its attacks that are not block chords of 3 or more notes. Averaged over parts,
    then over sections. The boundary term is dropped: a lurch between a figure and a held chord is not variety (RESULT.md). Why: the
    raters' named faults (an 'almost non-stop' figure, 'block triads'; V3, 29 Nov) and vector 65."""
    pitched = {k: v for k, v in R.parts.items() if isinstance(v, list) and v and k not in ("drums", "perc", "percussion")}
    if not pitched: return None
    secs = R.sections(); starts = [ns[0]["on"] for _, ns in secs] + [10 ** 9]
    sc = []
    for i in range(len(secs)):
        a, z = starts[i], starts[i + 1]; ps = []
        for name, evs in pitched.items():
            ev = [e for e in evs if a <= e["on"] < z and e.get("dur", 0) > 0 and e.get("p")]
            if len(ev) < 4: continue
            cells = collections.defaultdict(list)
            for e in ev:
                b = R.bar_of(e["on"]); cells[b].append((e["on"] - R.bstarts[b], len(e["p"])))
            var = len({tuple(sorted(v)) for v in cells.values()}) / len(cells)
            inner = sum(1 for e in ev if len(e["p"]) < 3) / len(ev)
            ps.append((var + inner) / 2)
        if ps: sc.append(sum(ps) / len(ps))
    return share(sc) if sc else None


def support(R):
    """SUPPORT: the share of the voice's sung bars in which the pitched accompaniment (every part but drums, percussion and harmony
    voices) makes 4 attacks or more. Why: NINES_PARTS.md rule 1, a bed of 4 to 8 attacks a bar under the voice; a thin bed leaves the
    voice exposed (the maintainer's reading of V4's piano, 19:32). Reads support, which PART_MOTION cannot (RESULT_v4.md)."""
    sung = sorted({R.bar_of(n["on"]) for n in R.notes})
    cnt = collections.Counter()
    for name, evs in R.parts.items():
        if not isinstance(evs, list) or name.lower() in ("drums", "perc", "percussion", "harmony", "harm"): continue
        for e in evs:
            if e.get("dur", 0) > 0 and e.get("p"): cnt[R.bar_of(e["on"])] += 1
    if not sung or not cnt: return None
    return sum(cnt[b] >= 4 for b in sung) / len(sung)
