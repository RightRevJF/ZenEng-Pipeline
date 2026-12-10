"""run_p2c.py <openhymnal Complete dir> <hymnary.json>: PREDICTION.md's rule (P2 with its three named confounds removed)."""
import sys, os, re, json, glob, statistics, math, collections
import numpy as np
from scipy.stats import rankdata, pearsonr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import style_and_names as S, hymn_parse_f as HP, pronouncing
FUNCTION = set("a an the and but or nor for so yet of to in on at by with from up as is are was were be been am do does did has have had will shall would should may might can could must not no i me my mine we us our ours you your yours thou thee thy thine ye he him his she her hers it its they them their theirs this that these those who whom whose which what o oh if than then there where when while all each".split())


def stresses(sylls):                                                     # as the maintainer's run_p2.py, unchanged
    out = []; word = []
    def flush():
        if not word: return
        w = re.sub(r"[^a-z']", "", "".join(word).lower()).strip("'"); n = len(word); st = None
        if n == 1: st = [0 if w in FUNCTION else 1]
        else:
            for pr in pronouncing.phones_for_word(w):
                s = [int(c) for c in pronouncing.stresses(pr)]
                if len(s) == n: st = [1 if x == 1 else 0 for x in s]; break
        out.extend(st if st else [None] * n); word.clear()
    for x in sylls:
        word.append(x["syl"])
        if not x["joins"]: flush()
    flush(); return out


def read(h):
    s = h["stanzas"].get(1, []); bl = h["barlen"]
    if len(s) < 16 or not bl: return None
    st = stresses(s); lines = [[]]
    for i, (x, t) in enumerate(zip(s, st)):
        if i and re.match(r"[\"'(]*[A-Z]", x["syl"]) and not s[i - 1]["joins"] and len(lines[-1]) >= 4: lines.append([])
        lines[-1].append(dict(x, st=t))
    lines = [L for L in lines if len(L) >= 4]
    if len(lines) < 2: return None
    kd, kdf, khhf = [], [], []
    for L in lines:
        ks = [n for n in L if n["st"] == 1]
        if not ks: continue
        k = ks[-1]; med = statistics.median(n["dur"] for n in L); top = max(n["p"] for n in L)
        held = k["dur"] >= 1.5 * med; heldf = held or bool(k.get("fermata")); high = k["p"] >= top - 2
        kd.append(held); kdf.append(heldf); khhf.append(heldf and high)
    m = lambda v: (sum(v) / len(v)) if v else None
    return dict(KEY_HELD=m(kd), KEY_HELD_F=m(kdf), KEY_HELD_HIGH_F=m(khhf), barlen=bl, lines=len(lines))


def digits(s): return re.sub(r"[^1-7]", "", s or "")


def printings(names, inc, Q):
    """(title printings as run_p2.py took them, incipit printings, how matched)"""
    first = Q.get(f'tuneTitle:"{names[0]}" in:tunes'); title = None
    if isinstance(first, list):
        ex = [r["n"] for r in first if r["title"].strip().upper() == names[0]] or [r["n"] for r in first if re.sub(r"\s*[\[(].*", "", r["title"]).strip().upper() == names[0]]
        title = max(ex) if ex else None
    rows = []
    for q in [f'tuneTitle:"{nm}" in:tunes' for nm in names] + [f"incipit:{inc[:10]} in:tunes"]:
        if isinstance(Q.get(q), list): rows += Q[q]
    m = [r for r in rows if len(inc) >= 10 and digits(r["incipit"]).startswith(inc[:10])]
    if m: return title, max(r["n"] for r in m), "incipit"
    return title, title, "title only"


def partial(x, y, covs):
    C = np.c_[np.ones(len(x)), *covs]; res = lambda u: u - C @ np.linalg.lstsq(C, u, rcond=None)[0]
    r, p = pearsonr(res(rankdata(x)), res(rankdata(y))); return float(r), float(p)


def main(D, QJ):
    Q = json.load(open(QJ)); rows = {}
    for f in sorted(glob.glob(os.path.join(D, "*", "*.abc"))):
        txt = open(f, errors="replace").read(); names, y, _ = S.names_year(txt)
        if not names or not y or names[0] in rows: continue
        try: h = HP.parse(f); d = read(h); inc = S.incipit(h)
        except Exception: continue
        if not d: continue
        t, i, how = printings(names, inc, Q)
        rows[names[0]] = dict(d, year=y, style=S.style(txt, names, y), n_title=t, n_inc=i, how=how)
    R = list(rows.values()); out = {}
    def run(label, reading, nkey, style_held):
        ok = [r for r in R if r[reading] is not None and r[nkey] and r[nkey] >= 1]
        x = [r[reading] for r in ok]; yv = [math.log(r[nkey]) for r in ok]
        covs = [rankdata([r["year"] for r in ok]), rankdata([r["barlen"] for r in ok])]
        if style_held: covs += [np.array([1.0 if r["style"] == s else 0.0 for r in ok]) for s in S.STYLES[:-1]]
        rho, p = partial(np.array(x), np.array(yv), covs); out[label] = dict(n=len(ok), rho=round(rho, 3), p=round(p, 5))
        print(f"| {label} | {len(ok)} | {rho:+.3f} | {p:.3g} |")
    print("| analysis | tunes | rho (year, bar length held; D and E style too) | p |"); print("|---|---|---|---|")
    run("A. reproduction: KEY_HELD, title printings", "KEY_HELD", "n_title", False)
    run("B. fermatas: KEY_HELD_F, title printings", "KEY_HELD_F", "n_title", False)
    run("C. incipit: KEY_HELD, incipit printings", "KEY_HELD", "n_inc", False)
    run("D. style held: KEY_HELD, title printings", "KEY_HELD", "n_title", True)
    run("E. all three: KEY_HELD_F, incipit printings, style held (DECIDES)", "KEY_HELD_F", "n_inc", True)
    run("E2. KEY_HELD_HIGH_F, as E", "KEY_HELD_HIGH_F", "n_inc", True)
    print("\nRead after (deciding nothing): E's reading by style")
    by = collections.defaultdict(list)
    for r in R:
        if r["KEY_HELD_F"] is not None and r["n_inc"]: by[r["style"]].append(r)
    for s, rs in by.items():
        if len(rs) >= 8:
            rho, p = partial(np.array([r["KEY_HELD_F"] for r in rs]), np.array([math.log(r["n_inc"]) for r in rs]), [rankdata([r["year"] for r in rs])])
            out["style " + s] = dict(n=len(rs), rho=round(rho, 3), p=round(p, 4)); print(f"  {s}: {len(rs)} tunes, rho {rho:+.3f} (p {p:.2g})")
        else: print(f"  {s}: {len(rs)} tunes (fewer than 8, not read)")
    hows = collections.Counter(r["how"] for r in R); print("matched:", dict(hows), "| styles:", dict(collections.Counter(r["style"] for r in R)))
    json.dump(dict(tunes=len(R), matched=dict(hows), analyses=out), open(os.path.join(HERE, "result.json"), "w"), indent=1)


if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
