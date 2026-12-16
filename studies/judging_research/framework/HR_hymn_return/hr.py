"""hr.py: the formulas window's HYMN_RETURN_RULE (reports/formulas/rules/HYMN_RETURN_RULE.md on branch formulas at d841579f, the
version the maintainer named at 15:06 as 'formulas de8d254d'), as HR_hymn_return/PREDICTION.md maps it, clause by clause, on the
Open Hymnal Project's public-domain tunes.

    python3 hr.py --selftest   made-up ABC hymns only
    python3 hr.py --dry        tunes, lines, drops at each clause, returning lines by position and power from the realised n;
                               no leap share, move size or other boldness reading is computed
    python3 hr.py --run        the reading; refuses unless this file and PREDICTION.md are committed, unmodified and pushed

Inputs outside the repository, read-only: /home/claude/corp/openhymnal (github.com/mzealey/openhymnal at d35811b2; public domain by
each score's own header, as range_law recorded); tables/metre_atlas/hymn_parse.py at main 9e83dfe4 (worktree /home/claude/lvp), the
ABC note reader Pe used. Nothing from the hymnal is written here beyond file names, counts and shares."""
import os, sys, re, json, subprocess, importlib.util, collections
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); JR = os.path.dirname(FW)
sys.path[:0] = [os.path.join(JR, "run12", "experiments"), os.path.join(JR, "run10", "experiments"), os.path.join(FW, "FW_predictions")]
ROOTS = dict(MAIN=("/home/claude/lvp", "9e83dfe4"), OH=("/home/claude/corp/openhymnal", "d35811b2"))
for k, (d, c) in ROOTS.items():
    h = subprocess.run(["git", "-C", d, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if not h.startswith(c): raise SystemExit(f"REFUSED: {d} is at {h[:8]}, not {c}")


def _mod(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); sys.modules[name] = m; s.loader.exec_module(m); return m


HP = _mod("hymn_parse", "/home/claude/lvp/tables/metre_atlas/hymn_parse.py")
RL = _mod("range_law", os.path.join(FW, "range_law", "range_law.py"))
LEAP = 5; BIG = 7; MIN_LINES = 4; READ = 4; MIN_LINE_NOTES = 4; MIN_GROUP = 20; MIN_POS = 2; ZCRIT = -1.645; METRE_MIN = 30
SEED = 20261216; NBOOT = 4000
_HEIGHT = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)


def _top_first(chord):
    """a chord's notes reordered so its highest note is written last (hymn_parse reads the last-written note as the top);
    height by letter and octave marks, accidentals kept with their note. Returns the new bracket text and whether order changed."""
    inner = re.match(r"\[([^\]]+)\]", chord).group(1); toks = re.findall(r"[_^=]*[A-Ga-g][,']*[\d/]*-?", inner)
    if len(toks) < 2: return chord, False
    def h(t):
        m = re.match(r"[_^=]*([A-Ga-g])([,']*)", t); L, o = m.groups()
        acc = re.match(r"([_^=]*)", t).group(1)
        return _HEIGHT[L.upper()] + (12 if L.islower() else 0) + 12 * o.count("'") - 12 * o.count(",") + 0.1 * (acc.count("^") - acc.count("_"))
    srt = sorted(toks, key=h)
    return "[" + "".join(srt) + "]" + chord[len(inner) + 2:], srt != toks


def parse_lines(path):
    """hymn_parse.parse's own loop (as Pe read it), keeping each line of the top voice apart: S1V1, or S1 where the book writes the
    treble staff as one voice (range_law's choice). Each chord's highest note is taken (range_law's top line). Returns dict(metre,
    stated metre, systems=[dict(notes, w=[...])], chords_reordered)"""
    txt = open(path, errors="ignore").read()
    head = lambda f: (re.search(rf"\n{f}:\s*([^\n%]*)", "\n" + txt) or [None, ""])[1].strip()
    stated = (re.search(r"\n%OHMETRICAL\s*([^\n]*)", "\n" + txt) or [None, ""])[1].strip()
    unitf = head("L") or "1/8"; a, b = unitf.split("/"); unit = 48 * int(a) / int(b); ks = HP.keysig(head("K"))
    ids = re.findall(r"\[V:\s*(\S+?)\]", txt); top = "S1V1" if "S1V1" in ids else ("S1" if "S1" in ids else None)
    states = collections.defaultdict(lambda: dict(t=0, acc={}, tied=False)); cur = None; sop = []; reord = 0
    body = txt.split("\nK:", 1)[1].split("\n", 1)[1] if "\nK:" in txt else ""
    for line in body.split("\n"):
        line = line.split("%")[0].rstrip() if not line.startswith("w:") else line
        if not line.strip(): continue
        mv = re.match(r"\[V:\s*(\S+?)\]\s*(.*)", line)
        if mv:
            cur, rest = mv.group(1), mv.group(2)
            if cur == top:
                def fix(m):
                    nonlocal reord
                    s, ch = _top_first(m.group(0)); reord += ch; return s
                rest = re.sub(r"\[(?![A-Za-z]:)[^\]]*[A-Ga-g][^\]]*\]", fix, rest)
            ns = HP.parse_voice(rest, unit, ks, states[cur])
            if cur == top: sop.append(dict(notes=ns, w=[], repeat=bool(re.search(r"\|:|:\||::|\[\d|\|\d", rest))))
            continue
        if line.startswith("w:") and cur == top and sop: sop[-1]["w"].append(line[2:])
    return dict(metre=head("M"), stated=stated, top=top, systems=sop, chords_reordered=reord)


def sung(h):
    """the top voice's sung notes in order, a tied group as one note (its lengths summed), each with its stanza-1 syllable or None,
    hymn_parse's alignment (one syllable a note; '_' and '*' take a note and give no syllable; tied notes take none). Notes of a
    system that carries no w: line are not sung (instrumental) and are left out."""
    out = []
    for si, s in enumerate(h["systems"]):
        toks = HP.lyric_tokens(s["w"][0]) if s["w"] else None; ti = 0
        for n in s["notes"]:
            if n["p"] is None: continue
            if n["tied"]:
                if out and out[-1]["sys"] == si: out[-1]["dur"] += n["dur"]
                continue
            syl = None
            if toks is not None and ti < len(toks):
                tk = toks[ti]
                if tk in ("_", "*"): ti += 1
                else:
                    syl = tk.rstrip("-"); ti += 1
                    while ti < len(toks) and toks[ti] == "-": ti += 1
            out.append(dict(p=n["p"], dur=n["dur"], syl=syl, sys=si, worded=toks is not None))
    return out


def metre_counts(stated):
    t = stated.split()
    if not t or not all(x.isdigit() for x in t): return None
    return [int(x) for x in t]


def lines_of(h):
    """the rule's lines: the notes sung to each line of the first stanza's text, the stanza's syllables counted off by the hymn's
    stated metre (%OHMETRICAL: the record marks no line ends inside a w: line); with no text, the sung notes counted off by the
    metre, a note or tied group to a syllable. Returns (lines, why-dropped)."""
    m = metre_counts(h["stated"])
    if m is None: return None, "stated metre not a list of syllable counts"
    ns = sung(h); worded = [n for n in ns if n["worded"]]
    nsyl = sum(1 for n in worded if n["syl"] is not None)
    if nsyl == 0:
        if not ns: return None, "no sung notes"
        if sum(m) != len(ns): return None, "no text, and the notes do not count off by the metre"
        L = []; i = 0
        for k in m: L.append(ns[i:i + k]); i += k
        return L, None
    if nsyl != sum(m): return None, "stanza 1's syllables do not count off by the stated metre"
    starts = list(np.cumsum([0] + m[:-1])); L = [[] for _ in m]; k = -1; c = 0
    for n in worded:
        if n["syl"] is not None:
            if k + 1 < len(m) and c == starts[k + 1]: k += 1
            c += 1
        if k >= 0: L[k].append(n)
    return L, None


def ltype(line):
    ps = [n["p"] for n in line]
    return (tuple(b - a for a, b in zip(ps, ps[1:])), tuple(n["dur"] for n in line))


def near(t1, t2):
    """the rule's near count: one move differing by 2 semitones or less (lengths the same), or one note's length differing (moves the same)"""
    (i1, d1), (i2, d2) = t1, t2
    if len(d1) != len(d2): return False
    if d1 == d2:
        diff = [(a, b) for a, b in zip(i1, i2) if a != b]
        return len(diff) == 1 and abs(diff[0][0] - diff[0][1]) <= 2
    if i1 == i2: return sum(a != b for a, b in zip(d1, d2)) == 1
    return False


def hcounts(L):
    T = [ltype(l) for l in L]
    exact = [sum(t == u for u in T) for t in T]
    nr = [sum(t == u or near(t, u) for u in T) for t in T]
    return exact, nr


def bold(line):
    ps = [n["p"] for n in line]; mv = [abs(b - a) for a, b in zip(ps, ps[1:])]
    return dict(leap=sum(x >= LEAP for x in mv) / len(mv), mean_move=float(np.mean(mv)), big=sum(x >= BIG for x in mv) / len(mv))


def bench():
    """each tune once (the first public-domain file by path for a tune name, then the first of any identical sung notes), its lines,
    the drops at each clause"""
    drops = collections.Counter(); tunes = []; seen_notes = set(); repeat_files = 0
    for e in RL.classes():
        if e["why"] != "in": continue
        if not e["first_of_tune"]: drops["a later printing of a tune name already read"] += 1; continue
        h = parse_lines(os.path.join(RL.OH, e["file"]))
        if h["top"] is None: drops["no S1V1 or S1 voice"] += 1; continue
        key = tuple((n["p"], n["dur"]) for n in sung(h))
        if key in seen_notes: drops["identical notes to a tune already read"] += 1; continue
        seen_notes.add(key)
        L, why = lines_of(h)
        if L is None: drops[why] += 1; continue
        if len(L) < MIN_LINES: drops["fewer than 4 lines"] += 1; continue
        if any(len(l) < MIN_LINE_NOTES for l in L[:READ]): drops["a line of the first four has fewer than 4 notes"] += 1; continue
        repeat_files += any(s["repeat"] for s in h["systems"])
        ex, nr = hcounts(L)
        tunes.append(dict(file=e["file"], stated=h["stated"], lines=L, h=ex, hn=nr, chords_reordered=h["chords_reordered"],
                          repeat=any(s["repeat"] for s in h["systems"])))
    return tunes, drops


def mwz(x, y):
    """Mann-Whitney z of x against y, normal approximation with the tie correction, no continuity correction; > 0 when x is larger"""
    x, y = np.asarray(x, float), np.asarray(y, float); n1, n2 = len(x), len(y); N = n1 + n2
    r = stats.rankdata(np.concatenate([x, y])); U = r[:n1].sum() - n1 * (n1 + 1) / 2
    _, t = np.unique(np.concatenate([x, y]), return_counts=True)
    var = n1 * n2 / 12 * ((N + 1) - (t ** 3 - t).sum() / (N * (N - 1)))
    return 0.0 if var <= 0 else float((U - n1 * n2 / 2) / np.sqrt(var))


def groups(tunes, hk, need_return=True):
    """per position p (0..3): RETURNED and ONCE lines, (tune index, line) pairs; only tunes with a returning line if need_return"""
    G = {}
    for p in range(READ):
        R, O = [], []
        for ti, t in enumerate(tunes):
            if need_return and max(t[hk]) < 2: continue
            (R if t[hk][p] >= 2 else O).append((ti, t["lines"][p]))
        G[p] = (R, O)
    return G


def reading(tunes, hk, measure="leap", need_return=True, min_group=MIN_GROUP):
    G = groups(tunes, hk, need_return); pos = {}; num = den = 0.0; kept = []
    for p, (R, O) in G.items():
        xr = [bold(l)[measure] for _, l in R]; xo = [bold(l)[measure] for _, l in O]
        d = dict(n_R=len(R), n_O=len(O), mean_R=float(np.mean(xr)) if xr else None, mean_O=float(np.mean(xo)) if xo else None)
        if len(R) >= min_group and len(O) >= min_group:
            z = mwz(xr, xo); w = np.sqrt(len(R) * len(O) / (len(R) + len(O))); d.update(z=z, w=float(w), kept=True)
            num += w * z; den += w * w; kept.append(p)
        else: d.update(kept=False)
        pos[p + 1] = d
    out = dict(positions=pos, kept=[p + 1 for p in kept])
    if len(kept) < MIN_POS: out.update(Z=None, verdict="under power (fewer than 2 positions kept): no verdict"); return out
    Z = num / np.sqrt(den); out["Z"] = float(Z)
    out["verdict"] = "KILL" if Z <= ZCRIT else ("not killed (a rise: Z >= +1.645)" if Z >= -ZCRIT else "not killed")
    R = [(ti, bold(l)[measure]) for p in kept for ti, l in G[p][0]]; O = [(ti, bold(l)[measure]) for p in kept for ti, l in G[p][1]]
    out["diff_mean"] = float(np.mean([v for _, v in R]) - np.mean([v for _, v in O]))
    out["diff_90"] = boot(R, O)
    return out


def boot(R, O):
    """90% interval of mean(RETURNED) - mean(ONCE), pooled over kept positions, by resampling tunes (a tune's lines go together)"""
    ids = sorted({t for t, _ in R} | {t for t, _ in O}); byR = collections.defaultdict(list); byO = collections.defaultdict(list)
    for t, v in R: byR[t].append(v)
    for t, v in O: byO[t].append(v)
    rng = np.random.default_rng(SEED); ds = []
    for _ in range(NBOOT):
        s = rng.choice(ids, len(ids)); r = [v for t in s for v in byR[t]]; o = [v for t in s for v in byO[t]]
        if r and o: ds.append(np.mean(r) - np.mean(o))
    return [float(np.percentile(ds, 5)), float(np.percentile(ds, 95))]


def kind_check(tunes, hk, measure="leap"):
    """at each position, ONCE lines of tunes with a returning line elsewhere against ONCE lines of through-composed tunes;
    z > 0 when the former are bolder; combined as the verdict is, with the same floor"""
    pos = {}; num = den = 0.0; kept = []; A_all = []; B_all = []
    for p in range(READ):
        A = [bold(t["lines"][p])[measure] for t in tunes if max(t[hk]) >= 2 and t[hk][p] == 1]
        B = [bold(t["lines"][p])[measure] for t in tunes if max(t[hk]) < 2]
        d = dict(n_once_in_returning_tunes=len(A), n_through_composed=len(B))
        if len(A) >= MIN_GROUP and len(B) >= MIN_GROUP:
            z = mwz(A, B); w = np.sqrt(len(A) * len(B) / (len(A) + len(B))); d.update(z=z, kept=True); num += w * z; den += w * w
            kept.append(p); A_all += A; B_all += B
        else: d.update(kept=False)
        pos[p + 1] = d
    out = dict(positions=pos)
    if len(kept) >= MIN_POS:
        out.update(Z=float(num / np.sqrt(den)), diff_mean=float(np.mean(A_all) - np.mean(B_all)))
    return out


def within(tunes, hk):
    up = down = zero = 0; ds = []
    for t in tunes:
        R = [bold(t["lines"][p])["leap"] for p in range(READ) if t[hk][p] >= 2]; O = [bold(t["lines"][p])["leap"] for p in range(READ) if t[hk][p] == 1]
        if R and O:
            d = np.mean(R) - np.mean(O); ds.append(d); up += d > 0; down += d < 0; zero += d == 0
    return dict(tunes=len(ds), returned_bolder=int(up), returned_plainer=int(down), equal=int(zero), mean_diff=float(np.mean(ds)) if ds else None)


def power(tunes, hk):
    """from the realised n alone: the one-sided 0.05 power of Z against a fall of d standard deviations (normal leap shares; the
    Mann-Whitney test's efficiency 3/pi): E[Z] = -d sqrt(3/pi) sqrt(sum w_p^2) over the positions the floor keeps"""
    G = groups(tunes, hk); S = sum(len(R) * len(O) / (len(R) + len(O)) for R, O in G.values() if len(R) >= MIN_GROUP and len(O) >= MIN_GROUP)
    kept = sum(1 for R, O in G.values() if len(R) >= MIN_GROUP and len(O) >= MIN_GROUP)
    return dict(positions_kept=kept, **{f"d{d}": float(stats.norm.cdf(d * np.sqrt(3 / np.pi) * np.sqrt(S) - 1.645)) for d in (0.2, 0.3, 0.5)})


def structure(tunes, drops):
    G = groups(tunes, "h"); Gn = groups(tunes, "hn")
    return dict(tunes_read=len(tunes), drops=dict(drops),
                tunes_with_a_returning_line=sum(max(t["h"]) >= 2 for t in tunes),
                tunes_with_a_returning_line_near=sum(max(t["hn"]) >= 2 for t in tunes),
                through_composed=sum(max(t["h"]) < 2 for t in tunes),
                lines_per_tune=sorted(collections.Counter(len(t["lines"]) for t in tunes).items()),
                by_position_exact={p + 1: dict(n_R=len(R), n_O=len(O)) for p, (R, O) in G.items()},
                by_position_near={p + 1: dict(n_R=len(R), n_O=len(O)) for p, (R, O) in Gn.items()},
                stated_metres_30_or_more=sorted([m, c] for m, c in collections.Counter(t["stated"] for t in tunes).items() if c >= METRE_MIN),
                tunes_with_a_repeat_sign_in_the_top_voice=sum(t["repeat"] for t in tunes),
                chords_reordered_to_take_the_top=sum(t["chords_reordered"] for t in tunes),
                power_exact=power(tunes, "h"), power_near=power(tunes, "hn"))


def selftest():
    import tempfile
    f = 0
    abc = """X:1
T:Made up
M:4/4
L:1/4
K:C
%OHMETRICAL 4 4 4 4 3
[V: S1V1] C E G c | B2 G2 | C E G c | B2 G2 |
w: 1.~a b c d e f g h i j k l
w: 2.~a b c d e f g h i j k l
[V: S1V1] [Ec] A F D | C2- C2 | B,2 D2 |
w: m n o p q r s
w: m n o p q r s
"""
    d = tempfile.mkdtemp(); p = os.path.join(d, "t.abc"); open(p, "w").write(abc)
    h = parse_lines(p); L, why = lines_of(h)
    if L is None: print("selftest: no lines,", why); return 1
    # 19 syllables by 4 4 4 4 3: line1 C E G c; line2 B G C E (system 1 runs on); line3 G c B G; line4 c A F D; line5 C(tied, one note) B, D
    f += int([len(l) for l in L] != [4, 4, 4, 4, 3])
    f += int([n["p"] for n in L[3]] != [72, 69, 65, 62])                       # the chord's top note, c
    f += int(L[4][0]["dur"] != 48)                                              # the tied C is one note of two halves
    ex, nr = hcounts(L)
    f += int(ex != [1, 1, 1, 1, 1])
    f += int(abs(bold(L[0])["leap"] - 1 / 3) > 1e-12 or abs(bold(L[3])["leap"] - 0) > 1e-12)
    f += int(not near(((2, 3), (12, 12, 12)), ((2, 1), (12, 12, 12))) or near(((2, 3), (12, 12, 12)), ((2, 0), (12, 12, 12))))
    f += int(not near(((2, 3), (12, 12, 12)), ((2, 3), (12, 12, 24))) or near(((2, 3), (12, 12, 12)), ((2, 3), (24, 12, 24))))
    f += int(abs(mwz([3, 4, 5], [0, 1, 2]) - 1.963961012) > 1e-6 or mwz([1, 1], [1, 1]) != 0.0)
    h2 = dict(h, stated="8 8 8 8"); f += int(lines_of(h2)[0] is not None)
    print(f"selftest: 9 checks, {f} failures"); return f


def main():
    a = sys.argv[1:]
    if "--selftest" in a: sys.exit(selftest())
    DRY = "--dry" in a
    if not DRY:
        import common12 as C12
        for p in (os.path.abspath(__file__), os.path.join(HERE, "PREDICTION.md")):
            if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed")
    tunes, drops = bench(); cov = structure(tunes, drops)
    if DRY:
        json.dump(cov, open(os.path.join(HERE, "dry.json"), "w"), indent=1); print(json.dumps(cov, indent=1)); return
    rec = reading(tunes, "h")
    nearr = reading(tunes, "hn")
    res = dict(coverage=cov, of_record=rec,
               near_count=nearr,
               near_unsettles=bool(nearr.get("verdict") == "KILL" and rec.get("verdict") != "KILL"),
               kind_check=kind_check(tunes, "h"),
               all_tunes=reading(tunes, "h", need_return=False),
               mean_move=reading(tunes, "h", "mean_move"), share_7_or_more=reading(tunes, "h", "big"),
               within_tunes=within(tunes, "h"),
               by_metre={m: reading([t for t in tunes if t["stated"] == m], "h") for m, c in collections.Counter(t["stated"] for t in tunes).items() if c >= METRE_MIN},
               files_read=[t["file"] for t in tunes])
    k = res["kind_check"]
    res["kind_unsettles"] = bool(rec.get("verdict") == "KILL" and k.get("diff_mean") is not None and abs(k["diff_mean"]) >= abs(rec["diff_mean"]))
    v = rec["verdict"]
    if v == "KILL" and res["kind_unsettles"]: v = "unsettled (a kill, but the kind check is as large)"
    elif v != "KILL" and not v.startswith("under") and res["near_unsettles"]: v = "unsettled (the near count kills, the exact count does not)"
    res["verdict_of_record"] = v
    json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=str)
    print(json.dumps({k: v for k, v in res.items() if k != "files_read"}, indent=1, default=str))


if __name__ == "__main__":
    main()
