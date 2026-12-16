"""range_law.py: FORMULAS' range law (reports/formulas/rules/RANGE_RULE.md on branch formulas at 3d08040d) as the rule file
range_law/PREDICTION.md maps it, clause by clause.

    python3 range_law.py --selftest           the ABC top-line reader on hand-made cases
    python3 range_law.py --classes            CROWD membership from the hymnal's own headers only (licence, folder); no note is read
    python3 range_law.py --dry                note COUNTS per tune and class (no pitch is read, no span computed)
    python3 range_law.py --run                the reading; refuses unless this file and PREDICTION.md are committed, unmodified, pushed

Inputs outside the repository, read-only: /home/claude/corp/openhymnal (github.com/mzealey/openhymnal at d35811b2, the Open Hymnal
Project's files; each score's own header: "copyright: public domain"), /home/claude/corp/CoCoPops (0958afa6; CC BY-NC 4.0).
Nothing from either is written here beyond counts, file names and spans."""
import os, sys, re, glob, json, random, collections
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); JR = os.path.dirname(FW)
sys.path[:0] = [os.path.join(JR, "run10", "experiments"), os.path.join(FW, "FW_predictions"), os.path.join(JR, "run12", "experiments")]
OH = "/home/claude/corp/openhymnal"; OH_COMMIT = "d35811b2"
SEED = 20261216; NPERM = 10000; NWIN = 200; MIN_NOTES = 12

# ------------------------------------------------------------------ CROWD membership, from headers only
EXCLUDE_LICENCE = {   # the score's own header says the tune is under copyright (freely reproducible for worship, not public domain)
    "Complete/My_Song_Shall_Be_Of_Jesus/My_Song_Shall_Be_Of_Jesus-Sondance.abc": "Music and Setting copyright: Copyright 1998 Kenneth W. Paxton",
    "Complete/Christ_My_King_On_High/Christ_My_King_On_High-Christ_My_King_On_High.abc": "Music and Setting: Jay C. Wingard, 2011; may be freely reproduced",
}
PD_TUNE = re.compile(r"copyright: public domain|music (and|&) (setting|lyrics) (copyright: )?public domain|music and setting: public domain|"
                     r"music copyright: public domain|music: public domain|tune public domain|melody, public domain|"
                     r"words and music, public domain|copyright: music and setting public domain|music & lyrics public domain", re.I)


def header(path):
    return [l for l in open(path, errors="ignore").read().splitlines() if l.startswith("C:")]


def tune_name(rel):
    stem = os.path.basename(rel)[:-4]; d = os.path.basename(os.path.dirname(rel))
    return stem[len(d) + 1:] if stem.startswith(d + "-") else stem


def classes():
    out = []
    for p in sorted(glob.glob(os.path.join(OH, "*", "*", "*.abc"))):
        rel = os.path.relpath(p, OH); c = " ".join(header(p))
        if rel.startswith("Choir/"): why = "out: the book's own label (Choir folder: for choir)"
        elif rel in EXCLUDE_LICENCE: why = "out: tune not public domain by its own header (" + EXCLUDE_LICENCE[rel] + ")"
        elif PD_TUNE.search(c): why = "in"
        else: why = "out: no public-domain statement for the tune in its header"
        out.append(dict(file=rel, tune=tune_name(rel).lower(), why=why))
    seen = set()
    for e in out:                                    # each tune once: the first file (by path) carrying that tune name
        if e["why"] == "in":
            e["first_of_tune"] = e["tune"] not in seen; seen.add(e["tune"])
    return out


# ------------------------------------------------------------------ the top line of an ABC setting
import abcparse as A
NOTE = re.compile(r"(\^\^|\^|__|_|=)?([A-Ga-g])([,']*)(\d*/*\d*)(-?)")


def top_line(path):
    """the hymn tune: voice S1V1 (or S1 where the book writes the treble staff as one voice); the top note of any chord;
    tied notes are one note. Returns a list of MIDI numbers in order (repeats as written, not expanded)."""
    txt = open(path, errors="ignore").read().splitlines()
    sig = None; voice = None; ids = []
    for l in txt:
        m = re.match(r"^V:\s*(\S+)", l)
        if m and m.group(1) not in ids: ids.append(m.group(1))
    top = "S1V1" if "S1V1" in ids else ("S1" if "S1" in ids else None)
    if top is None: raise ValueError("no S1V1 or S1 voice")
    body = []; in_body = False
    for l in txt:
        if l.startswith("K:"):
            k = A.parse_key(l[2:]); sig = k[0]; in_body = True; continue
        if not in_body or l.startswith("%") or re.match(r"^[A-Za-z]:", l): continue
        m = re.match(r"^\[V:\s*([^\]\s]+)[^\]]*\]", l)
        if m: voice = m.group(1); l = l[m.end():]
        if voice == top: body.append(l)
    if sig is None: raise ValueError("no key")
    notes = []; tie_open = False
    for l in body:
        l = l.split("%")[0]
        l = re.sub(r'"[^"]*"', " ", l); l = re.sub(r"![^!]*!", " ", l); l = re.sub(r"\{[^}]*\}", " ", l)
        l = re.sub(r"\[[A-Za-z]:[^\]]*\]", " ", l)
        bar_acc = {}
        i = 0
        while i < len(l):
            ch = l[i]
            if ch == "|": bar_acc = {}; i += 1; continue
            if ch == "[" and i + 1 < len(l) and (l[i + 1] in "^_=" or l[i + 1].upper() in "ABCDEFG") and "]" in l[i:]:
                j = l.index("]", i); chord = [mm for mm in NOTE.finditer(l[i + 1:j])]
                ps = [_pitch(mm, sig, bar_acc) for mm in chord]
                tie = any(mm.group(5) for mm in chord) or (j + 1 < len(l) and l[j + 1] == "-")
                if ps: tie_open = _add(notes, max(ps), tie_open, tie)
                i = j + 1; continue
            if ch in "zxZ": tie_open = False; i += 1; continue
            mm = NOTE.match(l, i)
            if mm and (mm.group(2)):
                p = _pitch(mm, sig, bar_acc); tie_open = _add(notes, p, tie_open, bool(mm.group(5))); i = mm.end(); continue
            i += 1
    return notes


def _pitch(mm, sig, bar_acc):
    acc, letter, octs = mm.group(1), mm.group(2), mm.group(3)
    L = letter.upper(); base = 60 + A.NOTE_BASE[L] + (12 if letter.islower() else 0)
    base += 12 * octs.count("'") - 12 * octs.count(",")
    if acc: bar_acc[(L, octs, letter.islower())] = A.ACC_VAL[acc]
    alt = bar_acc.get((L, octs, letter.islower()), sig[L])
    return base + alt


def _add(notes, p, tie_open, tie):
    if not (tie_open and notes and notes[-1] == p): notes.append(p)
    return tie


def selftest():
    import tempfile
    def run(body, key="G"):
        f = tempfile.NamedTemporaryFile("w", suffix=".abc", delete=False)
        f.write(f"X: 1\nT: t\nC: copyright: public domain.\nL: 1/4\nV: S1V1 clef=treble\nV: S1V2\nK: {key} % k\n"
                f"[V: S1V1] {body}\nw: la la\n[V: S1V2] C, C, C, |\n"); f.close()
        return top_line(f.name)
    fails = 0
    cases = [("G2 A B | c4 |", "G", [67, 69, 71, 72]),
             ("F G ^F F | F4 |", "C", [65, 67, 66, 66, 65]),          # bar accidental holds in its bar, ends at the bar line
             ("F2 c' B, |", "G", [66, 84, 59]),                         # key F#; octave marks
             ("G2- G2 A |", "C", [67, 69]),                            # a tie is one note
             ("[GB] [Ac] z d |", "C", [71, 72, 74]),                   # top of a chord; a rest
             ('"Am" !fermata! G {a}B |', "C", [67, 71]),                # annotations, decorations, grace notes dropped
             ("B _B B | B |", "F", [70, 70, 70, 70]),                  # key Bb; explicit flat
             ("B =B B | B |", "F", [70, 71, 71, 70]),
             ('G2 :|["2" A2 |', "C", [67, 69])]                         # an ending marked with a quoted label
    for body, key, want in cases:
        got = run(body, key)
        if got != want: fails += 1; print("FAIL", body, key, got, want)
    print(f"selftest: {len(cases)} cases, {fails} failures"); return fails


# ------------------------------------------------------------------ SOLO: the bench's 77 CoCoPops records
def solo_tunes():
    import pab
    songs, skipped = pab.load_corpus(); o = dict(sung="lead", graces="keep")
    out = []
    for S in songs:
        if not S["bench"]: continue
        sung = sorted((n for n in S["notes"] if pab.is_sung(n, o)), key=lambda n: n["on"])
        out.append((os.path.basename(S["path"]).replace(".varms.hum", ""), [n["midi"] for n in sung]))
    return out, skipped


def crowd_tunes(dedupe=True):
    out, fails = [], {}
    for e in classes():
        if e["why"] != "in" or (dedupe and not e["first_of_tune"]): continue
        try: out.append((e["file"], top_line(os.path.join(OH, e["file"]))))
        except Exception as ex: fails[e["file"]] = f"{type(ex).__name__}: {ex}"
    return out, fails


# ------------------------------------------------------------------ the reading
def span(ps): return max(ps) - min(ps)


def matched(ps, lengths, rng):
    v = []
    for _ in range(NWIN):
        L = rng.choice(lengths)
        if L >= len(ps): v.append(span(ps)); continue
        s = rng.randrange(0, len(ps) - L + 1); v.append(span(ps[s:s + L]))
    return float(np.mean(v))


def p90(x): return float(np.percentile(x, 90))


def perm(solo, crowd, rng):
    obs = p90(solo) - p90(crowd); allv = np.array(list(solo) + list(crowd), float); n = len(solo); ge = 0
    nr = np.random.default_rng(SEED)
    for _ in range(NPERM):
        idx = nr.permutation(len(allv)); d = p90(allv[idx[:n]]) - p90(allv[idx[n:]])
        ge += d >= obs - 1e-12
    return obs, (ge + 1) / (NPERM + 1)


def describe(x):
    x = np.array(x, float)
    return dict(n=len(x), median=float(np.median(x)), p75=float(np.percentile(x, 75)), p90=float(np.percentile(x, 90)),
                p95=float(np.percentile(x, 95)), max=float(x.max()), share_over_12=float(np.mean(x > 12)))


def window(tunes, spans):
    hi = [max(p) for _, p in tunes]; lo = [min(p) for _, p in tunes]
    return (float(np.percentile(hi, 99)) - float(np.percentile(lo, 1))) / float(np.percentile(spans, 95))


def main():
    a = sys.argv[1:]
    if "--selftest" in a: sys.exit(selftest())
    head = os.popen(f"git -C {OH} rev-parse HEAD").read().strip()
    if not head.startswith(OH_COMMIT): raise SystemExit(f"REFUSED: {OH} at {head[:8]}, not {OH_COMMIT}")
    if "--classes" in a:
        C = classes(); json.dump(C, open(os.path.join(HERE, "crowd_classes.json"), "w"), indent=1)
        cnt = collections.Counter(e["why"].split(" (")[0] for e in C)
        print(dict(cnt), "in, first of tune:", sum(1 for e in C if e.get("first_of_tune"))); return
    if "--dry" in a:
        crowd, cf = crowd_tunes(); solo, sk = solo_tunes(); crowd_all, _ = crowd_tunes(False)
        r = dict(crowd_parsed=len(crowd), crowd_parse_failures=cf, crowd_ge12=sum(len(p) >= MIN_NOTES for _, p in crowd),
                 crowd_files_all=len(crowd_all), solo_parsed=len(solo), solo_ge12=sum(len(p) >= MIN_NOTES for _, p in solo),
                 cocopops_skipped=sk, crowd_note_counts_median=float(np.median([len(p) for _, p in crowd])),
                 solo_note_counts_median=float(np.median([len(p) for _, p in solo])))
        json.dump(r, open(os.path.join(HERE, "dry.json"), "w"), indent=1); print(json.dumps(r, indent=1)); return
    if "--run" in a:
        import common12 as C12
        for p in (os.path.abspath(__file__), os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "crowd_classes.json")):
            if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed")
        res = {}
        for label, dd in (("of_record_tunes_once", True), ("beside_every_file", False)):
            crowd, _ = crowd_tunes(dd); solo, _ = solo_tunes()
            crowd = [(n, p) for n, p in crowd if len(p) >= MIN_NOTES]; solo = [(n, p) for n, p in solo if len(p) >= MIN_NOTES]
            lengths = [len(p) for _, p in crowd]; rng = random.Random(SEED)
            cf = [span(p) for _, p in crowd]; sf = [span(p) for _, p in solo]; sm = [matched(p, lengths, rng) for _, p in solo]
            d_full, p_full = perm(sf, cf, None); d_m = p90(sm) - p90(cf)
            under = len(cf) < 30 or len(sf) < 30
            if under: v = "under power (no pass)" if d_full > 0 else "kill"
            elif d_full <= 0: v = "kill"
            elif p_full < 0.05 and d_m > 0: v = "pass"
            else: v = "unsettled"
            res[label] = dict(n_crowd=len(cf), n_solo=len(sf), d90_full=d_full, p_full=p_full, d90_matched=d_m, verdict=v,
                              crowd=describe(cf), solo_full=describe(sf), solo_matched=describe(sm),
                              median_diff_full=float(np.median(sf) - np.median(cf)), median_diff_matched=float(np.median(sm) - np.median(cf)),
                              common_window=dict(crowd=window(crowd, cf), solo=window(solo, sf)),
                              crowd_top_iqr=float(np.subtract(*np.percentile([max(p) for _, p in crowd], [75, 25]))),
                              crowd_bottom_iqr=float(np.subtract(*np.percentile([min(p) for _, p in crowd], [75, 25]))),
                              spans_crowd={n: s for (n, _), s in zip(crowd, cf)}, spans_solo={n: [s, round(m, 3)] for (n, _), s, m in zip(solo, sf, sm)})
        json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1)
        print(json.dumps({k: {kk: vv for kk, vv in v.items() if not kk.startswith("spans")} for k, v in res.items()}, indent=1))


if __name__ == "__main__":
    main()
