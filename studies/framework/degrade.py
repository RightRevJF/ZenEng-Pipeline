"""degrade.py: named, controlled damage of a song record, one kind at a time, nothing else changed (T1, coord/PLAN_the_framework.md;
the maintainer's 13:14 assignment, 9 Dec 2026). Each pair (a song, its damaged copy) is a known answer: a judge that knows the music
works must put the song above its damage.

    python3 degrade.py <record.json> <outdir> [--name NAME] [--key Dm] [--turn 55=D ...] [--kinds 1,2,...] [--strengths 1,2]

Reads either record form the framework reads (judging research's common_fw.read): the print chain's (.song.json: melody.notes, chords by
section, form, parts) or a production song_record (lead, harm*, bars, chords2, plan, parts). It writes each damaged copy in the same form,
as <outdir>/<name>__<kind>_s<strength>.json, and returns one manifest entry per copy: what was done, whether it was done cleanly, and why
not where it was not. Nothing is forced: a kind that cannot be made on a song is reported, and no file is written for it.

The kinds (strength 1 is the lighter, strength 2 the full):
  k1_lines          each section's lines shuffled in place (each line's notes and words move together into another line's slot; the
                    chords and parts stay). s1: one pair of lines swapped in each section; s2: every line moved (a derangement). A
                    line is moved only into a slot it fits; a section where that fails is left as it was and named.
  k2_sections       the sections' order shuffled (everything in a section moves with it: tune, words, chords, parts; the intro and the
                    last section stay in place). s1: two sections of different kinds swapped; s2: every movable section moved.
  k3_refrain_low    every refrain lowered toward the verse's register, the lift removed (diatonic shift in the key, voice only).
                    s1: half the lift; s2: the whole lift. Refrain: kind chorus or refrain; where no section is marked (Hooktheory),
                    the clip with the highest median is taken as the refrain, the others as verses.
  k4_top_unstressed the top note of the first verse moved onto an unstressed syllable (its pitch swapped with the nearest unstressed
                    syllable's in the same line). s1: the first verse; s2: every verse. Needs syllable stresses.
  k5_even_rhythm    each line's pitches kept, its rhythm made even across the line's own span (on a 3-tick grid; harmony voices that
                    sing the line's syllables follow). s1: every other line; s2: every line.
  k6_random_pitch   each line's rhythm kept, its pitches replaced by a random walk in the key's scale from the line's first note
                    (steps of 1 or 2 degrees, inside the voice's own range). s1: every other line; s2: every line.
  k7_title_returns  every return of the title line made different from its first statement (its pitches walked as in k6, rhythm
                    kept). s1: the first two notes of each return kept; s2: only the first. Needs words.
  k8a_held_chord    the accompaniment replaced by one held chord a bar (root low, close triad above), voices kept. s1: every other
                    section; s2: every section.
  k8b_same_figure   each accompaniment part's first figure (its first bar with notes in the first sung section) played in every bar,
                    moved to each bar's chord root (drums unmoved). s1: every other section; s2: every section.
  k9a_tonic         the chords replaced by the key's tonic chord (the key in force at each bar). s1: every other section; s2: every
                    section. The parts are not changed.
  k9b_chords_shuf   each section's chords shuffled among its bars. s1: one pair of different bars swapped in each section; s2: a
                    derangement. The parts are not changed.
  The four below are the paper's own damages (Window 90's overrides; Module 27.22; Window 108), added at the maintainer's 15:25:
  k10_keyword_passing the line's key word treated as a passing note (fixes 109, 119, 134). Key word: the last stressed syllable of a
                    content word in the line. Its note made to start an eighth (or a sixteenth) late, off the beat, and to end
                    before the next beat, shorter than the line's median note: no longer on a beat, pushed and held, or long.
                    s1: that rhythm only; s2: also moved a scale step onto a pitch outside the bar's chord. Every line with words.
  k11_refrain_under the last refrain lowered under the first (110, 117, 133: each refrain peaks at or above the one before). s1: by
                    the fewest scale degrees that put its top under the first refrain's top; s2: two degrees more.
  k12_line_flat     a refrain or title line flattened to two pitches, its first and the scale step above, the contour's ups kept as
                    the upper (111, 120; song 32's G G G A G A). s1: the title line, every statement (without words: the
                    highest clip's first line); s2: every line of every refrain.
  k13_return_removed  a returning 8-bar unit given a new contour (181; Window 108). Spans of 8 bars from each section's start; a later
                    span returns an earlier one when their onsets overlap 0.6 or more and their contours correlate 0.6 or more
                    (27.31). The return's pitches walked in the scale, rhythm kept, until it no longer passes. s1: the first return;
                    s2: every return.
  As in k3, k4, k6 and k7, a pitch change moves the lead only (harmony voices are left as written); k10's rhythm change moves the
  harmony's note of the same syllable with it, as k5 does.

A random choice is seeded from md5(name|kind|strength), so a copy is reproduced exactly. Every copy is checked against the original:
only the fields its kind names may differ (check_only()). Fields that are derived from the chords (an engine record's roman,
chord_tones, chord_pick; a production bar's roman) are left as they were in k9 and named in the manifest."""
import json, os, re, sys, copy, random, hashlib, argparse, collections, statistics

PCS = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
SHARPS = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
FLATS = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"]
MAJOR, MINOR = [0, 2, 4, 5, 7, 9, 11], [0, 2, 3, 5, 7, 8, 10]
KIND_NAMES = ["k1_lines", "k2_sections", "k3_refrain_low", "k4_top_unstressed", "k5_even_rhythm", "k6_random_pitch",
              "k7_title_returns", "k8a_held_chord", "k8b_same_figure", "k9a_tonic", "k9b_chords_shuf",
              "k10_keyword_passing", "k11_refrain_under", "k12_line_flat", "k13_return_removed"]


def _pc(name):
    m = re.match(r"\s*([A-G])([#b]?)", name)
    return (PCS[m.group(1)] + {"#": 1, "b": -1, "": 0}[m.group(2)]) % 12


def kind_of(name, given=""):
    n = (given or "").lower() + " " + name.lower()
    for w, k in (("pre", "pre"), ("chorus", "chorus"), ("refrain", "chorus"), ("verse", "verse"), ("bridge", "bridge"), ("intro", "intro"),
                 ("outro", "outro"), ("ending", "outro"), ("coda", "outro"), ("tag", "outro"), ("interlude", "instrumental"),
                 ("instrumental", "instrumental"), ("break", "instrumental"), ("solo", "instrumental")):
        if w in n.split() or n.strip().startswith(w) or f" {w}" in n: return k
    return "section"


def parse_key(s):
    """'Dm', 'D minor', 'D' or 'D major' -> (tonic pc, 'major'|'minor')"""
    s = s.strip(); minor = s.endswith("m") and not s.endswith("aj") or "minor" in s.lower()
    return _pc(s), "minor" if minor else "major"


def chord_root(name):
    m = re.match(r"\s*([A-G][#b]?)", name or "")
    return _pc(m.group(1)) if m else None


def chord_tones(name):
    """root pc and the triad's intervals from a chord name ('N.C.' -> None)"""
    nm = (name or "").split()[0] if name and name.split() else ""
    r = chord_root(nm)
    if r is None: return None
    q = nm[len(re.match(r"\s*[A-G][#b]?", nm).group(0)):].split("/")[0]
    if q.startswith("dim") or q.startswith("o") or q.startswith("m7b5") or q.startswith("ø"): iv = [0, 3, 6]   # half-diminished: a dim triad
    elif q.startswith("aug") or q.startswith("+"): iv = [0, 4, 8]
    elif q.startswith("sus2"): iv = [0, 2, 7]
    elif q.startswith("sus"): iv = [0, 5, 7]
    elif q.startswith("m") and not q.startswith("maj"): iv = [0, 3, 7]
    else: iv = [0, 4, 7]
    return r, iv


class Rec:
    """One view of either record form: the voice's notes, harmony voices, sections, bars, chords a bar, keys and the accompaniment."""
    def __init__(self, R, key=None, turns=None):
        self.R = R; self.prod = "lead" in R
        if self.prod:
            self.notes = R["lead"]
            self.harm_keys = [k for k in R if k.startswith("harm") and isinstance(R[k], list)]
            self.bar = R["bars"][0]["len"]
            self.secs = []
            for p in R["plan"]:
                name, nb, start = p[0], p[1], p[2]
                kd = next((b.get("kind", "") for b in R["bars"] if b["sec"] == name), "")
                self.secs.append(dict(name=name, kind=kind_of(name, kd), start=start, nbars=nb, end=start + nb * self.bar,
                                      b0=start // self.bar))
            self.end = R["bars"][-1]["start"] + R["bars"][-1]["len"]
        else:
            self.notes = R["melody"]["notes"]; self.harm_keys = []; self.bar = R.get("bar", 36)
            self.secs, t = [], 0
            for f in R["form"]:
                name, kd, nb = (f[0], f[1], f[2]) if len(f) == 3 else (f[0], "", f[1])
                self.secs.append(dict(name=name, kind=kind_of(name, kd), start=t, nbars=nb, end=t + nb * self.bar, b0=t // self.bar)); t += nb * self.bar
            self.end = t
        self.key_arg = parse_key(key) if key else None; self.turns = {int(b): parse_key(k) for b, k in (turns or {}).items()}

    def harm(self):
        return [n for k in self.harm_keys for n in self.R[k]]

    def sec_of_bar(self, b):
        return next(s for s in self.secs if s["b0"] <= b < s["b0"] + s["nbars"])

    def sec_at(self, tick):
        for s in self.secs:
            if s["start"] <= tick < s["end"]: return s
        return self.secs[-1] if tick >= self.end else self.secs[0]

    def nbars(self):
        return sum(s["nbars"] for s in self.secs)

    def chord(self, b):
        """the bar's (first) chord. A production record keeps two a bar: bars[b].chord and .chord2 (its halves), mirrored in
        chords2[2b] and chords2[2b + 1]."""
        if self.prod: return self.R["bars"][b]["chord"]
        s = self.sec_of_bar(b); return self.R["chords"][s["name"]][b - s["b0"]]

    def bar_harmony(self, b):
        """everything that names a bar's harmony, as one value (moved whole by k9b)"""
        if self.prod:
            x = self.R["bars"][b]; return (x["chord"], x.get("chord2"), x.get("roman"), self.R["chords2"][2 * b], self.R["chords2"][2 * b + 1])
        return self.chord(b)

    def set_bar_harmony(self, b, h):
        if self.prod:
            x = self.R["bars"][b]; x["chord"] = h[0]
            if "chord2" in x: x["chord2"] = h[1]
            if "roman" in x and h[2] is not None: x["roman"] = h[2]
            self.R["chords2"][2 * b], self.R["chords2"][2 * b + 1] = h[3], h[4]
        else:
            s = self.sec_of_bar(b); self.R["chords"][s["name"]][b - s["b0"]] = h

    def set_chord(self, b, name):
        """the whole bar to one chord (both halves)"""
        if self.prod:
            x = self.R["bars"][b]; x["chord"] = name
            if "chord2" in x: x["chord2"] = name
            self.R["chords2"][2 * b] = self.R["chords2"][2 * b + 1] = name
        else:
            s = self.sec_of_bar(b); self.R["chords"][s["name"]][b - s["b0"]] = name

    def key_at(self, b):
        """(tonic pc, mode) in force at bar b (0-based)"""
        if self.prod:
            return parse_key(self.R["bars"][b].get("key", "C major"))
        if "keys" in self.R:                                     # Hooktheory: a key per clip, scale given by its intervals
            s = self.sec_of_bar(b); k = next(x for x in self.R["keys"] if x["section"] == s["name"])
            return k["tonic_pc"], ("minor" if k["intervals"][:2] == [2, 1] else "major")
        k = self.key_arg
        if k is None:
            kk = (self.R.get("key") or {}).get("key")
            if not kk: raise ValueError("the record names no key: give --key (and --turn BAR=KEY for a change)")
            k = parse_key(kk)
        for tb, tk in sorted(self.turns.items()):
            if b + 1 >= tb: k = tk
        return k

    def scale(self, b):
        t, m = self.key_at(b); return [(t + i) % 12 for i in (MINOR if m == "minor" else MAJOR)]

    def lines(self, sec):
        d = collections.OrderedDict()
        for n in sorted([n for n in self.notes if n["sec"] == sec], key=lambda n: n["on"]): d.setdefault(n["line"], []).append(n)
        return d

    def acc_streams(self):
        """the accompaniment: (name, events, pitch key); harmony voices (parts that sing words) are not accompaniment"""
        out = []
        for k, ev in (self.R.get("parts") or {}).items():
            if not ev or "harm" in k.lower() or any("text" in e for e in ev): continue
            out.append((k, ev, "p"))
        if not self.prod and isinstance(self.R.get("bass"), list) and self.R["bass"] and "midi" in self.R["bass"][0]:
            out.append(("bass (record's bass line)", self.R["bass"], "midi"))
        return out


def is_drums(name, ev):
    return "drum" in name.lower() or "kit" in name.lower() or "perc" in name.lower()


def rng_for(name, kind, s):
    return random.Random(int(hashlib.md5(f"{name}|{kind}|{s}".encode()).hexdigest()[:12], 16))


def derange(items, rng, tries=200):
    """a shuffle that moves every item (falls back to a rotation)"""
    if len(items) < 2: return list(items)
    for _ in range(tries):
        p = list(items); rng.shuffle(p)
        if all(a != b for a, b in zip(p, items)): return p
    return items[1:] + items[:1]


def scale_step(p, k, scale):
    """move pitch p by k degrees of the scale (chromatic notes keep their offset from the degree below)"""
    pc = p % 12; below = max([d for d in scale if d <= pc] or [max(scale) - 12], key=lambda d: d)
    off = pc - below if below <= pc else pc - (below - 12)
    base = p - off; idx = sorted(scale).index(below % 12) if below % 12 in scale else 0
    sc = sorted(scale); oc = base - sc[idx]
    j = idx + k; oc += 12 * (j // 7); j %= 7
    return oc + sc[j] + off


def walk(start, n, scale, lo, hi, rng):
    out, p = [start], start
    for _ in range(n - 1):
        k = rng.choice([-2, -1, -1, 1, 1, 2]); q = scale_step(p, k, scale)
        if q < lo or q > hi: q = scale_step(p, -k, scale)
        p = q; out.append(p)
    return out


def tonic_name(t, m, flats):
    return (FLATS if flats else SHARPS)[t] + ("m" if m == "minor" else "")


# ---------------------------------------------------------------------------------------------------------------- the kinds
def k1_lines(V, s, rng):
    done, skipped = 0, []
    for S in V.secs:
        L = V.lines(S["name"]); ids = list(L)
        if len(ids) < 2: continue
        starts = [L[i][0]["on"] for i in ids]
        slots = [(starts[j], starts[j + 1] if j + 1 < len(ids) else max(S["end"], max(n["on"] + n["dur"] for n in L[ids[j]]))) for j in range(len(ids))]
        span = [max(n["on"] + n["dur"] for n in L[i]) - L[i][0]["on"] for i in ids]
        fits = lambda i, j: span[i] <= slots[j][1] - slots[j][0]
        if s == 1:                                      # one swap of two different lines that fit each other's slots
            pairs = [(a, b) for a in range(len(ids)) for b in range(a + 1, len(ids))
                     if [n["midi"] for n in L[ids[a]]] != [n["midi"] for n in L[ids[b]]] and fits(a, b) and fits(b, a)]
            if not pairs: skipped.append(f"LEFT: {S['name']}: no two different lines fit each other's slots"); continue
            a, b = rng.choice(pairs); perm = list(range(len(ids))); perm[a], perm[b] = b, a
        else:                                           # a derangement in which every line fits its new slot (searched)
            perm = None
            for _ in range(2000):
                q = derange(list(range(len(ids))), rng)
                if all(fits(i, q[i]) for i in range(len(ids))): perm = q; break
            if perm is None: skipped.append(f"LEFT: {S['name']}: no arrangement moves every line into a slot it fits"); continue
        hl = collections.defaultdict(list)
        for h in V.harm():
            if h["sec"] == S["name"]: hl[h["line"]].append(h)
        for i, li in enumerate(ids):
            j = perm[i]; sh = slots[j][0] - slots[i][0]
            for n in L[li] + hl.get(li, []): n["on"] += sh; n["line"] = ids[j]
        done += 1
    return done, skipped


def k2_sections(V, s, rng):
    secs = V.secs; fixed = set()
    if secs[0]["kind"] in ("intro", "instrumental"): fixed.add(0)
    if secs[-1]["kind"] in ("outro", "instrumental") and len(secs) > 2: fixed.add(len(secs) - 1)
    mov = [i for i in range(len(secs)) if i not in fixed]
    if len(mov) < 2: return 0, ["fewer than two sections that can move"]
    if s == 1:
        pairs = [(a, b) for a in mov for b in mov if a < b and secs[a]["kind"] != secs[b]["kind"]] or [(a, b) for a in mov for b in mov if a < b]
        a, b = rng.choice(pairs); order = list(range(len(secs))); order[a], order[b] = b, a
    else:
        new = derange(mov, rng); order = list(range(len(secs)))
        for slot, src in zip(mov, new): order[slot] = src
    t, newstart = 0, {}
    for i in order: newstart[i] = t; t += secs[i]["nbars"] * V.bar
    delta = {secs[i]["name"]: newstart[i] - secs[i]["start"] for i in range(len(secs))}
    for n in V.notes + V.harm(): n["on"] += delta[n["sec"]]
    for name, ev, pk in V.acc_streams() + [(k, v, "p") for k, v in (V.R.get("parts") or {}).items() if v and ("harm" in k.lower() or any("text" in e for e in v))]:
        for e in ev:
            sec = e.get("sec") or V.sec_at(e["on"])["name"]; e["on"] += delta[sec]
    if V.prod:
        R = V.R; bars = R["bars"]; ch2 = R["chords2"]; nb, nc, t = [], [], 0
        for i in order:
            S = secs[i]
            for k in range(S["nbars"]):
                b = dict(bars[S["b0"] + k]); b["b"] = len(nb); b["start"] = t; t += b["len"]; nb.append(b); nc += ch2[2 * (S["b0"] + k): 2 * (S["b0"] + k) + 2]
        R["bars"], R["chords2"] = nb, nc
        plan = {p[0]: p for p in R["plan"]}; R["plan"] = [[secs[i]["name"], plan[secs[i]["name"]][1], newstart[i]] + list(plan[secs[i]["name"]][3:]) for i in order]
    else:
        form = V.R["form"]; V.R["form"] = [form[i] for i in order]
        if isinstance(V.R.get("line_starts"), dict):
            V.R["line_starts"] = {k: [x + delta.get(k, 0) for x in v] for k, v in V.R["line_starts"].items()}
    if V.prod: V.R["lead"].sort(key=lambda n: n["on"])
    else: V.R["melody"]["notes"].sort(key=lambda n: n["on"])
    for name, ev, pk in V.acc_streams(): ev.sort(key=lambda e: e["on"])
    return 1, []


def _refrains_and_verses(V):
    ref = [S for S in V.secs if S["kind"] == "chorus"]; ver = [S for S in V.secs if S["kind"] == "verse"]
    note = ""
    if not ref and all(S["kind"] in ("section",) for S in V.secs):
        med = {S["name"]: statistics.median([n["midi"] for n in V.notes if n["sec"] == S["name"]] or [0]) for S in V.secs}
        top = max(V.secs, key=lambda S: med[S["name"]]); ref = [top]; ver = [S for S in V.secs if S is not top and med[S["name"]] > 0]
        note = f"no section marked as refrain: {top['name']} (highest median) taken as the refrain"
    return ref, ver, note


def k3_refrain_low(V, s, rng):
    ref, ver, note = _refrains_and_verses(V)
    if not ref or not ver: return 0, ["no refrain and verse to compare"]
    rv = [n["midi"] for n in V.notes if n["sec"] in {S["name"] for S in ref}]; vv = [n["midi"] for n in V.notes if n["sec"] in {S["name"] for S in ver}]
    d = statistics.median(rv) - statistics.median(vv)
    if d < 2: return 0, [f"the refrain sits no higher than the verse (median lift {d:+.1f} semitones): no lift to remove"]
    full = max(1, round(d * 7 / 12)); k = max(1, round(d * 7 / 12 / 2)) if s == 1 else full; which = ref; extra = []
    if s == 1 and k == full:                         # half the lift rounds to all of it: lower every other refrain instead
        which = ref[::2]; extra = [f"FALLBACK: the lift is {full} scale degree{'s' if full != 1 else ''}, so half of it cannot be made; every other refrain lowered by all of it"]
    for n in V.notes:
        if n["sec"] in {S["name"] for S in which}:
            n["midi"] = scale_step(n["midi"], -k, V.scale(n["on"] // V.bar))
    return len(which), ([note] if note else []) + extra + [f"median lift {d:+.1f} semitones; {len(which)} refrain(s) lowered {k} scale degree{'s' if k != 1 else ''}"]


def k4_top_unstressed(V, s, rng):
    if not any("stress" in n for n in V.notes): return 0, ["no syllable stresses in the record"]
    verses = [S for S in V.secs if S["kind"] == "verse"]
    if not verses: return 0, ["no verse"]
    done, notes_ = 0, []
    for S in (verses[:1] if s == 1 else verses):
        ns = [n for n in V.notes if n["sec"] == S["name"]]
        if not ns: continue
        hi = max(n["midi"] for n in ns); tops = [n for n in ns if n["midi"] == hi and n.get("stress") is True]
        if not tops: notes_.append(f"LEFT: {S['name']}: the top note is already only on unstressed syllables"); continue
        moved = 0
        for top in tops:                           # every stressed statement of the top pitch moves to the nearest unstressed syllable
            cand = [n for n in ns if n["line"] == top["line"] and n.get("stress") is False and n["midi"] < hi] or \
                   [n for n in ns if n.get("stress") is False and n["midi"] < hi]
            if not cand: continue
            c = min(cand, key=lambda n: abs(n["on"] - top["on"])); top["midi"], c["midi"] = c["midi"], top["midi"]; moved += 1
        if moved < len(tops): notes_.append(f"LEFT: {S['name']}: {len(tops) - moved} stressed top note(s) with no unstressed syllable below to take it")
        if moved: done += 1; notes_.append(f"{S['name']}: {moved} stressed statement(s) of the top note moved onto unstressed syllables")
    return done, notes_


def _lines_all(V):
    return [(S["name"], li, ns) for S in V.secs for li, ns in V.lines(S["name"]).items()]


def k5_even_rhythm(V, s, rng):
    done, skipped = 0, 0
    hmap = collections.defaultdict(list)
    for h in V.harm(): hmap[(h["sec"], h["line"], h.get("syl"))].append(h)
    for idx, (sec, li, ns) in enumerate(_lines_all(V)):
        if s == 1 and idx % 2: continue
        if len(ns) < 2: continue
        a = ns[0]["on"]; z = ns[-1]["on"] + ns[-1]["dur"]; span = z - a; g = 3
        ons = [a + int(round(span * i / len(ns) / g)) * g for i in range(len(ns))]
        if len(set(ons)) < len(ons) or ons[-1] >= z: skipped += 1; continue
        for i, n in enumerate(ns):
            old = (n["on"], n["dur"]); n["on"] = ons[i]; n["dur"] = (ons[i + 1] if i + 1 < len(ns) else z) - ons[i]
            for h in hmap.get((sec, li, n.get("syl")), []) if n.get("syl") is not None else []:
                if h["on"] == old[0]: h["on"], h["dur"] = n["on"], n["dur"]
        done += 1
    return done, ([f"LEFT: {skipped} line(s) too dense to even on the grid"] if skipped else [])


def k6_random_pitch(V, s, rng):
    lo = min(n["midi"] for n in V.notes); hi = max(n["midi"] for n in V.notes); done = 0
    for idx, (sec, li, ns) in enumerate(_lines_all(V)):
        if s == 1 and idx % 2: continue
        if len(ns) < 2: continue
        new = walk(ns[0]["midi"], len(ns), V.scale(ns[0]["on"] // V.bar), lo, hi, rng)
        for n, p in zip(ns, new): n["midi"] = p
        done += 1
    return done, []


def _letters(ns):
    return re.sub(r"[^a-z]", "", "".join(str(n.get("text") or "") for n in ns).lower())


def k7_title_returns(V, s, rng):
    if not any(n.get("text") for n in V.notes): return 0, ["no words in the record"]
    title = re.sub(r"[^a-z]", "", re.sub(r"\(.*?\)|\[.*?\]", "", str(V.R.get("title", ""))).lower())
    title = re.sub(r"v\d+$", "", title)
    L = _lines_all(V); keys = [(_letters(ns), sec, li, ns) for sec, li, ns in L]
    hits = [x for x in keys if title and title in x[0]]; note = []
    if len(hits) < 2:
        cnt = collections.Counter(k for k, *_ in keys if len(k) > 6); top = cnt.most_common(1)
        if not top or top[0][1] < 2: return 0, ["the title line does not return (and no line returns)"]
        hits = [x for x in keys if x[0] == top[0][0]]; note.append("FALLBACK: the title is not sung as a line: its most repeated line is used")
    hits.sort(key=lambda x: x[3][0]["on"]); first = [n["midi"] for n in hits[0][3]]
    lo = min(n["midi"] for n in V.notes); hi = max(n["midi"] for n in V.notes); done = 0
    for _, sec, li, ns in hits[1:]:
        keep = 2 if s == 1 else 1
        if len(ns) <= keep: continue
        for _ in range(30):
            new = [n["midi"] for n in ns[:keep]] + walk(ns[keep - 1]["midi"], len(ns) - keep + 1, V.scale(ns[0]["on"] // V.bar), lo, hi, rng)[1:]
            if new != first: break
        for n, p in zip(ns, new): n["midi"] = p
        done += 1
    return done, note + [f"{len(hits)} statements of the line; {done} return(s) changed"]


def _chosen_secs(V, s):
    return [S for i, S in enumerate(V.secs) if s == 2 or i % 2 == 1]


def k8a_held_chord(V, s, rng):
    st = V.acc_streams()
    if not st: return 0, ["no accompaniment parts in the record"]
    chosen = _chosen_secs(V, s); win = [(S["start"], S["end"]) for S in chosen]
    inwin = lambda t: any(a <= t < b for a, b in win)
    vels = [e.get("vel", 64) for _, ev, _ in st for e in ev if inwin(e["on"])] or [64]
    has_sec = any("sec" in e for _, ev, _ in st for e in ev)
    for name, ev, pk in st: ev[:] = [e for e in ev if not inwin(e["on"])]
    held = []
    for S in chosen:
        for k in range(S["nbars"]):
            b = S["b0"] + k; ct = chord_tones(V.chord(b))
            if ct is None: continue
            r, iv = ct; root = 36 + r; tri = sorted(52 + ((r + i - 52) % 12) for i in iv)
            e = dict(on=b * V.bar if not V.prod else V.R["bars"][b]["start"], dur=V.bar, p=[root] + tri, vel=int(statistics.median(vels)))
            if V.prod: e["art"] = ""
            if has_sec: e["sec"] = S["name"]
            held.append(e)
    parts = V.R.setdefault("parts", {})
    if s == 2:
        for name, ev, pk in st:
            if name in parts: del parts[name]
        if isinstance(V.R.get("bass"), list) and not V.prod: V.R["bass"] = []
    parts["held chords (degraded)"] = held
    return len(chosen), [f"{len(st)} accompaniment stream(s) {'replaced' if s == 2 else 'cut in the chosen sections'}; voices kept"]


def k8b_same_figure(V, s, rng):
    st = V.acc_streams()
    if not st: return 0, ["no accompaniment parts in the record"]
    sung = next((S for S in V.secs if any(n["sec"] == S["name"] for n in V.notes)), V.secs[0])
    chosen = _chosen_secs(V, s); done, notes_ = 0, []
    for name, ev, pk in st:
        src = None
        for b in range(sung["b0"], sung["b0"] + sung["nbars"]):
            fig = [e for e in ev if b * V.bar <= e["on"] < (b + 1) * V.bar]
            if fig: src = b; break
        if src is None:
            fig = None
            for b in range(V.nbars()):
                f = [e for e in ev if b * V.bar <= e["on"] < (b + 1) * V.bar]
                if f: src, fig = b, f; break
            if src is None: continue
        figure = [dict(e, on=e["on"] - src * V.bar) for e in ev if src * V.bar <= e["on"] < (src + 1) * V.bar]
        r0 = chord_root(V.chord(src)); drums = is_drums(name, ev)
        keep = [e for e in ev if not any(S["start"] <= e["on"] < S["end"] for S in chosen)]
        add = []
        for S in chosen:
            for k in range(S["nbars"]):
                b = S["b0"] + k; rt = chord_root(V.chord(b))
                sh = 0 if (drums or rt is None or r0 is None) else ((rt - r0 + 6) % 12) - 6
                for e in figure:
                    x = dict(e, on=b * V.bar + e["on"])
                    if pk == "p": x["p"] = [p + sh for p in e["p"]]
                    else: x["midi"] = e["midi"] + sh
                    if "sec" in e: x["sec"] = S["name"]
                    add.append(x)
        ev[:] = sorted(keep + add, key=lambda e: e["on"]); done += 1
    return done, [f"{done} stream(s): each one's first bar with notes repeated in every bar of {len(chosen)} section(s)"]


def k9a_tonic(V, s, rng):
    chosen = _chosen_secs(V, s); n = 0
    for S in chosen:
        for k in range(S["nbars"]):
            b = S["b0"] + k; t, m = V.key_at(b)
            flats = t in ((5, 10, 3, 8, 1) if m == "major" else (2, 7, 0, 5, 10))
            V.set_chord(b, tonic_name(t, m, flats)); n += 1
    return len(chosen), [f"{n} bars set to the tonic chord; the parts still play the old harmony"]


def k9b_chords_shuf(V, s, rng):
    done, skipped = 0, []
    for S in V.secs:
        bs = list(range(S["b0"], S["b0"] + S["nbars"])); ch = [V.bar_harmony(b) for b in bs]
        if len(set(ch)) < 2: continue
        if s == 1:
            pairs = [(a, b) for a in range(len(bs)) for b in range(a + 1, len(bs)) if ch[a] != ch[b]]
            a, b = rng.choice(pairs); new = list(ch); new[a], new[b] = ch[b], ch[a]
        else:
            new = derange(ch, rng)
            if new == ch: skipped.append(S["name"]); continue
        for i, b in enumerate(bs): V.set_bar_harmony(b, new[i])
        done += 1
    return done, ([f"LEFT: unshuffled: {', '.join(skipped)}"] if skipped else []) + ["the parts still play the old harmony"]



# ------------------------------------------------------------------------- the paper's own damages (k10 to k13)
FUNCTION = set("""a an the and but or nor of to in on at for with by from up down out off over into onto as is was were be been being am are
i you he she it we they me him her us them my your his its our their mine yours that this these those so if then than there here not no
do did does have has had will would can could shall should may might must just oh ah la na yeah ooh o who what when where why how all
some any each own very too""".split())


def words_of(ns):
    """the line's notes grouped into words: [[note, ...], ...] (melisma notes with no text stay with their syllable)"""
    out, cur = [], []
    for i, n in enumerate(ns):
        t = str(n.get("text") or "")
        if not t:
            if cur: cur.append(n)
            continue
        new = True
        if cur:
            p = cur[-1] if cur[-1].get("text") else next((x for x in reversed(cur) if x.get("text")), cur[-1])
            if "word_start" in n: new = bool(n["word_start"])
            elif "hyph" in p: new = not p["hyph"]
            elif str(p.get("text") or "").endswith("-") or t.startswith("-"): new = False
        if new and cur: out.append(cur); cur = []
        cur.append(n)
    if cur: out.append(cur)
    return out


def key_note(ns):
    """the line's key word's syllable note: the last stressed syllable of a content word (27.22, fix 109)"""
    for w in reversed(words_of(ns)):
        word = re.sub(r"[^a-z']", "", "".join(str(x.get("text") or "") for x in w).lower())
        if not word or word in FUNCTION: continue
        st = [x for x in w if x.get("text") and x.get("stress") is True]
        if st: return st[-1]
        if len([x for x in w if x.get("text")]) == 1: return w[0]
    return None


def beat_of(V):
    m = V.R.get("metre") or (V.R["bars"][0].get("meter") if V.prod else "4/4")
    return 18 if m in ("6/8", "9/8", "12/8") else 12


def k10_keyword_passing(V, s, rng):
    if not any(n.get("text") for n in V.notes) or not any("stress" in n for n in V.notes): return 0, ["no words or stresses in the record"]
    beat = beat_of(V); done, left = 0, 0
    hmap = collections.defaultdict(list)
    for h in V.harm(): hmap[(h["sec"], h["line"], h.get("syl"))].append(h)
    for sec, li, ns in _lines_all(V):
        if not any(n.get("text") for n in ns): continue
        k = key_note(ns)
        if k is None: left += 1; continue
        S = next(x for x in V.secs if x["name"] == sec); rel = lambda t: (t - S["start"]) % beat
        med = statistics.median([n["dur"] for n in ns])
        held = rel(k["on"]) != 0 and k["on"] + k["dur"] > k["on"] - rel(k["on"]) + beat
        if rel(k["on"]) != 0 and not held and k["dur"] < med: left += 1; continue      # already a passing note
        off = 6 if k["dur"] > 6 else 3 if k["dur"] > 3 else 0
        if not off: left += 1; continue
        nb = k["on"] + off; nb += 3 if rel(nb) == 0 else 0
        nxt = nb - rel(nb) + beat
        nd = min(6 if med > 6 else 3, k["dur"] - (nb - k["on"]), nxt - nb)
        if nd <= 0 or nd >= med and med > 3: nd = min(3, nxt - nb, k["dur"] - (nb - k["on"]))
        if nd <= 0: left += 1; continue
        for h in hmap.get((sec, li, k.get("syl")), []) if k.get("syl") is not None else []:
            if h["on"] == k["on"]: h["on"], h["dur"] = nb, nd                    # the harmony's note of that syllable follows (as k5)
        k["on"], k["dur"] = nb, nd
        if s == 2:
            ct = chord_tones(V.chord(nb // V.bar))
            if ct:
                r, iv = ct; tones = {(r + i) % 12 for i in iv}; sc = V.scale(nb // V.bar)
                for st in (1, -1, 2, -2):
                    q = scale_step(k["midi"], st, sc)
                    if q % 12 not in tones: k["midi"] = q; break
        done += 1
    return done, ([f"LEFT: {left} line(s) whose key word was already a passing note, or too short to move"] if left else []) + [f"{done} key words made passing notes"]


def k11_refrain_under(V, s, rng):
    ref = [S for S in V.secs if S["kind"] == "chorus"]
    if len(ref) < 2: return 0, ["fewer than two refrains"]
    first, last = ref[0], ref[-1]
    top1 = max(n["midi"] for n in V.notes if n["sec"] == first["name"]); ln = [n for n in V.notes if n["sec"] == last["name"]]
    if not ln: return 0, ["the last refrain has no sung notes"]
    k = 0
    while k < 14 and max(scale_step(n["midi"], -k, V.scale(n["on"] // V.bar)) for n in ln) >= top1: k += 1
    if k == 0: return 0, ["the last refrain already peaks under the first"]
    k += 0 if s == 1 else 2
    for n in ln: n["midi"] = scale_step(n["midi"], -k, V.scale(n["on"] // V.bar))
    return 1, [f"{last['name']} lowered {k} scale degrees, under {first['name']}'s top"]


def _flatten(ns, sc):
    p0 = ns[0]["midi"]; hi = scale_step(p0, 1, sc); out = [p0]
    for a, b in zip(ns, ns[1:]): out.append(hi if b["midi"] > a["midi"] else (p0 if b["midi"] < a["midi"] else out[-1]))
    return out


def k12_line_flat(V, s, rng):
    ref, ver, note = _refrains_and_verses(V)
    if not ref: return 0, ["no refrain"]
    L = _lines_all(V); targets, notes_ = [], ([note] if note else [])
    if s == 1:
        title = re.sub(r"[^a-z]", "", re.sub(r"\(.*?\)|\[.*?\]", "", str(V.R.get("title", ""))).lower()); title = re.sub(r"v\d+$", "", title)
        if title and any(n.get("text") for n in V.notes):
            targets = [ns for sec, li, ns in L if title in _letters(ns)]
        if not targets:
            first = next(((sec, li, ns) for sec, li, ns in L if sec == ref[0]["name"] and len(ns) >= 3), None)
            if first: targets = [first[2]]; notes_.append("FALLBACK: no title line sung: the first refrain's first line used")
    else:
        targets = [ns for sec, li, ns in L if sec in {S["name"] for S in ref}]
    done = 0
    for ns in targets:
        if len({n["midi"] for n in ns}) <= 2: continue
        for n, p in zip(ns, _flatten(ns, V.scale(ns[0]["on"] // V.bar))): n["midi"] = p
        done += 1
    return done, notes_ + [f"{done} line(s) flattened to two pitches"]


def _spans(V):
    out = []
    for S in V.secs:
        t = S["start"]
        while t + 8 * V.bar <= S["end"]:
            ns = sorted([n for n in V.notes if t <= n["on"] < t + 8 * V.bar], key=lambda n: n["on"])
            if len(ns) >= 4: out.append((t, ns))
            t += 8 * V.bar
    return out


def _related(a, b, t_a, t_b):
    A = {n["on"] - t_a for n in a}; B = {n["on"] - t_b for n in b}
    if len(A | B) == 0 or len(A & B) / len(A | B) < 0.6: return False
    U = sorted(A | B)
    def samp(ns, t0):
        out, j, cur = [], 0, ns[0]["midi"]
        for u in U:
            while j < len(ns) and ns[j]["on"] - t0 <= u: cur = ns[j]["midi"]; j += 1
            out.append(cur)
        return out
    x, y = samp(a, t_a), samp(b, t_b)
    if statistics.pstdev(x) == 0 or statistics.pstdev(y) == 0: return statistics.pstdev(x) == statistics.pstdev(y)
    mx, my = statistics.mean(x), statistics.mean(y)
    r = sum((p - mx) * (q - my) for p, q in zip(x, y)) / (len(x) * statistics.pstdev(x) * statistics.pstdev(y))
    return r >= 0.6


def k13_return_removed(V, s, rng):
    sp = _spans(V); orig = {t: [dict(n) for n in ns] for t, ns in sp}
    rets = [(tb, nb, ta) for i, (tb, nb) in enumerate(sp) for (ta, na) in sp[:i] if _related(orig[ta], orig[tb], ta, tb)]
    seen, R = set(), []
    for tb, nb, ta in rets:
        if tb not in seen: seen.add(tb); R.append((tb, nb))
    if not R: return 0, ["no 8-bar return in the song (fix 181's finding for the engine's songs)"]
    lo = min(n["midi"] for n in V.notes); hi = max(n["midi"] for n in V.notes); done = 0
    for tb, nb in (R[:1] if s == 1 else R):
        sources = [ta for t2, _, ta in rets if t2 == tb]
        for _ in range(60):
            new = walk(nb[0]["midi"], len(nb), V.scale(tb // V.bar), lo, hi, rng)
            trial = [dict(n, midi=p) for n, p in zip(nb, new)]
            if not any(_related(orig[ta], trial, ta, tb) for ta in sources): break
        for n, p in zip(nb, new): n["midi"] = p
        done += 1
    remain = len(R) - done
    return done, [f"{len(R)} 8-bar return(s) found; {done} given a new contour; {remain} left"]

KINDS = dict(k1_lines=k1_lines, k2_sections=k2_sections, k3_refrain_low=k3_refrain_low, k4_top_unstressed=k4_top_unstressed,
             k5_even_rhythm=k5_even_rhythm, k6_random_pitch=k6_random_pitch, k7_title_returns=k7_title_returns,
             k8a_held_chord=k8a_held_chord, k8b_same_figure=k8b_same_figure, k9a_tonic=k9a_tonic, k9b_chords_shuf=k9b_chords_shuf,
             k10_keyword_passing=k10_keyword_passing, k11_refrain_under=k11_refrain_under, k12_line_flat=k12_line_flat,
             k13_return_removed=k13_return_removed)
VOICE_KINDS = {"k1_lines", "k3_refrain_low", "k4_top_unstressed", "k5_even_rhythm", "k6_random_pitch", "k7_title_returns",
               "k10_keyword_passing", "k11_refrain_under", "k12_line_flat", "k13_return_removed"}


# ---------------------------------------------------------------------------------------------------------------- the check
def check_only(orig, dam, kind):
    """only what the kind names may differ; returns a list of fields that changed and should not have"""
    prod = "lead" in orig
    allowed = set()
    if kind in VOICE_KINDS: allowed = {"lead", "harm", "harm_hi", "harm_lo"} if prod else {"melody"}
    if kind in ("k8a_held_chord", "k8b_same_figure"): allowed = {"parts"} | ({"bass"} if not prod else set())
    if kind in ("k9a_tonic", "k9b_chords_shuf"): allowed = {"chords2", "bars"} if prod else {"chords"}
    if kind == "k2_sections": allowed = {"lead", "harm", "harm_hi", "harm_lo", "bars", "chords2", "plan", "parts", "melody", "form", "bass", "line_starts"}
    bad = [k for k in set(orig) | set(dam) if k not in allowed and orig.get(k) != dam.get(k)]
    if prod and kind in ("k9a_tonic", "k9b_chords_shuf"):              # in a bar, only the chord fields (and k9b's roman) may change
        for a, b in zip(orig["bars"], dam["bars"]):
            extra = {k for k in set(a) | set(b) if a.get(k) != b.get(k)} - {"chord", "chord2", "roman"}
            if extra: bad.append(f"bars[{a['b']}]:{sorted(extra)}"); break
    if kind in VOICE_KINDS:                                                   # the voice keeps its notes' count, sections and words
        on_, dn = (orig["lead"], dam["lead"]) if prod else (orig["melody"]["notes"], dam["melody"]["notes"])
        if len(on_) != len(dn): bad.append("note count")
        if collections.Counter(n.get("text") for n in on_) != collections.Counter(n.get("text") for n in dn): bad.append("words")
        if prod is False and {k: v for k, v in orig["melody"].items() if k != "notes"} != {k: v for k, v in dam["melody"].items() if k != "notes"}: bad.append("melody fields")
    if kind == "k2_sections":
        a = collections.Counter((n["midi"], n["dur"], n["sec"]) for n in (orig["lead"] if prod else orig["melody"]["notes"]))
        b = collections.Counter((n["midi"], n["dur"], n["sec"]) for n in (dam["lead"] if prod else dam["melody"]["notes"]))
        if a != b: bad.append("the voice's notes (pitch, length, section) not kept")
    return bad


def degrade(R, name, kind, s, key=None, turns=None):
    D = copy.deepcopy(R); V = Rec(D, key, turns); rng = rng_for(name, kind, s)
    done, notes_ = KINDS[kind](V, s, rng)
    return D, done, notes_


def changed(orig, dam):
    return json.dumps(orig, sort_keys=True) != json.dumps(dam, sort_keys=True)


def run(path, outdir, name=None, key=None, turns=None, kinds=None, strengths=(1, 2), write=True):
    R = json.load(open(path)); name = name or os.path.basename(path).split(".")[0]; out = []
    if write: os.makedirs(outdir, exist_ok=True)
    for kind in (kinds or KIND_NAMES):
        for s in strengths:
            try:
                D, done, notes_ = degrade(R, name, kind, s, key, turns)
            except Exception as e:
                out.append(dict(song=name, kind=kind, strength=s, file=None, clean="no", done=0, notes=[f"error: {e}"])); continue
            bad = check_only(R, D, kind) if changed(R, D) else []
            if not done or not changed(R, D):
                out.append(dict(song=name, kind=kind, strength=s, file=None, clean="no", done=done, notes=notes_ or ["nothing to change"])); continue
            clean = "no" if bad else ("partly" if any(x.startswith(("LEFT:", "FALLBACK:")) for x in notes_) else "yes")
            f = os.path.join(outdir, f"{name}__{kind}_s{s}.json")
            if write and not bad: json.dump(D, open(f, "w"))
            out.append(dict(song=name, kind=kind, strength=s, file=f if not bad else None, clean=clean, done=done,
                            notes=notes_ + ([f"CHECK FAILED, not written: changed {bad}"] if bad else [])))
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("record"); ap.add_argument("outdir"); ap.add_argument("--name"); ap.add_argument("--key")
    ap.add_argument("--turn", action="append", default=[], help="BAR=KEY, a key change from that bar (1-based), e.g. 55=D")
    ap.add_argument("--kinds", help="comma-separated kind names or numbers (e.g. 1,2,8a)")
    ap.add_argument("--strengths", default="1,2")
    A = ap.parse_args()
    ks = None
    if A.kinds:
        ks = [k for x in A.kinds.split(",") for k in KIND_NAMES if k == x or k.split("_")[0] == "k" + x]
    turns = dict(t.split("=") for t in A.turn)
    for m in run(A.record, A.outdir, A.name, A.key, turns, ks, tuple(int(x) for x in A.strengths.split(","))):
        print(f"{m['song']:28} {m['kind']:18} s{m['strength']} {m['clean']:6} {'; '.join(m['notes'])[:150]}")
