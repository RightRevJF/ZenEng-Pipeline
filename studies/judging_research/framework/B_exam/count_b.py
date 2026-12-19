"""Statement B's exam, step 1: what the songs carry, and the pairs (judging research, 19 Dec 2026).
Run once after COUNT_RULE.md, exam_record.py and this file are committed and pushed. Reads NO measure: the exam's module is not
imported. It joins the outcome only to song membership (which songs can stand as the covered or the never member of a pair).

Needs, outside the repo: Hooktheory.json.gz (sha256 917b7cd5...e0c) at $HOOKTHEORY_RAW or /home/claude/dl/hooktheory/;
formulas' exam_check.py at 63c9573c in $EXAM_CHECK_DIR (default /home/claude/dl/formulas_63c9573c/reports/formulas/code).
Writes count_out.json here (counts only) and the pair lists to $BOUT (default /home/claude/dl/b_exam/pairs.json), outside the repo.
Credit: Hooktheory TheoryTab annotations via Sheet Sage (CC BY-NC-SA 3.0); Discogs-VI 20240701 (CC BY-SA 4.0)."""
import os, sys, json, gzip, hashlib, subprocess, collections, re
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "studies/judging_research/run05/experiments"))
sys.path.insert(0, os.environ.get("EXAM_CHECK_DIR", "/home/claude/dl/formulas_63c9573c/reports/formulas/code"))
sys.path.insert(0, HERE)
import common as C                     # run 05's rows (9,588 within-artist songs); its measures are not read here
from exam_check import told            # formulas' check of what a record does not tell; NOT the module
import exam_record as X
BOUT = os.environ.get("BOUT", "/home/claude/dl/b_exam/pairs.json")
TAG = "B1"
md5 = lambda s: hashlib.md5(s.encode()).hexdigest()


def guard():
    for f in ("COUNT_RULE.md", "exam_record.py", "count_b.py"):
        log = subprocess.run(["git", "-C", HERE, "log", "--format=%H", "-1", "--", f], capture_output=True, text=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", HERE, "status", "--porcelain", "--", f], capture_output=True, text=True).stdout.strip()
        pushed = subprocess.run(["git", "-C", HERE, "branch", "-r", "--contains", log or "HEAD"], capture_output=True, text=True).stdout
        if not log or dirty or "origin/judging-research" not in pushed:
            sys.exit(f"{f} not committed, clean and pushed: count NOT run")


def outcomes(rows):
    """run 05's load_outcomes rule, unchanged, with the number of foreign performer sets kept (rule 4.1)."""
    a_ = subprocess.run(["git", "-C", HERE, "show", "origin/main:studies/judging_data/hooktheory_covers_discogs.json"], capture_output=True, check=True).stdout
    b_ = subprocess.run(["git", "-C", HERE, "show", "origin/main:studies/judging_data/discogs_versions_matched.json"], capture_output=True, check=True).stdout
    CV = json.loads(a_); VC = json.loads(b_)["cliques"]
    nrm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace("&", "and"))
    for r in rows:
        r.update(side=None, nf=0, first_year=None)
        if r["vid"] not in CV:
            r["side"] = "N"; continue
        cv = CV[r["vid"]]; r["first_year"] = cv.get("first_year"); cq = cv.get("clique")
        if cq not in VC:
            r["side"] = "drop"; continue
        sets = [e[0] for e in VC[cq]["versions"]]; a = nrm(r["artist"])
        own = [s for s in sets if any(nrm(nm) == a for nm in s)]
        if not own:
            r["side"] = "drop"; continue
        O = {nrm(nm) for s in own for nm in s}
        r["nf"] = len([s for s in sets if len(s) > 0 and not any(nrm(nm) in O for nm in s)])
        r["side"] = "C" if r["nf"] > 0 else "own"
    return dict(md5=[hashlib.md5(a_).hexdigest(), hashlib.md5(b_).hexdigest()])


def pairs(rows, min_nf, one_per_artist):
    """rule 4.2: within each artist, covered (nf >= min_nf) against never, both examinable; songs in md5(vid|B1) order,
    artists in md5(artist|B1) order; disjoint; at most one pair an artist if one_per_artist."""
    by = collections.defaultdict(list)
    for r in rows:
        if r["exam"]:
            by[r["artist"]].append(r)
    out = []
    for art in sorted(by, key=lambda a: md5(a + "|" + TAG)):
        rs = sorted(by[art], key=lambda r: md5(r["vid"] + "|" + TAG))
        cv = [r for r in rs if r["side"] == "C" and r["nf"] >= min_nf]; nv = [r for r in rs if r["side"] == "N"]
        k = min(len(cv), len(nv)) if not one_per_artist else min(1, len(cv), len(nv))
        for c, n in zip(cv[:k], nv[:k]):
            out.append(dict(artist=art, covered=c["vid"], never=n["vid"], nf=c["nf"], cy=c["first_year"]))
    return out


def named(r, text):
    """rule 5.2 (flag): the song is named in the repository's tracked text (its title, words joined by spaces or hyphens,
    beside its artist's name), or it is one of J4's 20 real songs."""
    t = [w for w in r["tokens"] if w]
    if len(" ".join(t)) < 4:
        return False
    arts = {r["artist"].lower(), r["artist"].replace("-", " ").lower()}
    for p in {" ".join(t), "-".join(t)}:
        i = text.find(p)
        while i >= 0:
            win = text[max(0, i - 300): i + len(p) + 300]
            if any(a in win for a in arts):
                return True
            i = text.find(p, i + 1)
    return False


def main():
    guard()
    R = C.load_rows(); rows = R["rows"]
    D = json.load(gzip.open(C.RAW))
    carry = collections.Counter(); why_c = collections.Counter(); bare_hist = collections.Counter()
    for r in rows:
        clips = [D[c["k"]] for c in r["clips"]]
        rec, why = X.record(clips)
        tl = told(rec) if rec["sections"] else ["no section"]
        bare = 0.0
        for s in tl:
            m = re.match(r"no chord under ([0-9.]+) of the sounding time", s)
            if m:
                bare = float(m.group(1))
        if bare > 0.10:
            why.append("3.2 no chord under more than a tenth of the sounding time")
        if not rec["sections"]:
            why.append("3.5 no tune")
        r["exam"] = not why; r["why"] = why
        for w in why:
            why_c[w] += 1
        bare_hist["0" if bare == 0 else ("<=0.10" if bare <= 0.10 else ">0.10")] += 1
        # what Hooktheory carries of the eight things, as given (before any rule fills a gap)
        modes = [X.mode_of(k["scale_degree_intervals"]) for c in clips for k in X._j(c["annotations"]["keys"])]
        nkeys = len({(k["tonic_pitch_class"], tuple(k["scale_degree_intervals"])) for c in clips for k in X._j(c["annotations"]["keys"])})
        carry["key"] += 1
        carry["mode plain major or minor"] += all(p for _, p in modes)
        carry["one key throughout"] += nkeys == 1
        carry["two or more annotated parts"] += len(clips) >= 2
        carry["one bar length"] += "3.3 more than one bar length" not in why
        carry["chord under every sounding moment"] += bare == 0
        carry["tempo (alignment)"] += "3.6 no tempo" not in why
        carry["parts ordered by the recording"] += all(X.start_time(c) is not None for c in clips)
    oc = outcomes(rows)
    side = collections.Counter(r["side"] for r in rows)
    ex = [r for r in rows if r["exam"]]
    side_ex = collections.Counter(r["side"] for r in ex)
    nf_ex = collections.Counter(min(r["nf"], 10) for r in ex if r["side"] == "C")
    forms = {}
    for name, mnf, one in (("wide_one_per_artist", 3, True), ("wide_all", 3, False), ("any_one_per_artist", 1, True), ("any_all", 1, False)):
        P = pairs(rows, mnf, one)
        forms[name] = dict(pairs=len(P), artists=len({p["artist"] for p in P}))
        forms[name]["list"] = P
    # flags (rule 5.2), on the songs of the wide pairs
    text = subprocess.run(["git", "-C", REPO, "grep", "-h", "-I", "-i", "-e", ".", "origin/main", "--", "*.md"], capture_output=True, text=True).stdout.lower()
    text += subprocess.run(["git", "-C", REPO, "grep", "-h", "-I", "-i", "-e", ".", "origin/luthier-v8-stage1", "--", "*.md"], capture_output=True, text=True).stdout.lower()
    real20 = {(p["artist"], p["song"]) for p in json.load(open(os.path.join(HERE, "..", "J4_degradation", "real20.json")))}
    byvid = {r["vid"]: r for r in rows}
    for name in forms:
        for p in forms[name]["list"]:
            p["flag"] = any(named(byvid[v], text) or (byvid[v]["artist"], byvid[v]["slug"]) in real20 for v in (p["covered"], p["never"]))
        forms[name]["flagged"] = sum(p["flag"] for p in forms[name]["list"])
        forms[name]["covered_year_known"] = sum(p["cy"] is not None for p in forms[name]["list"])
    os.makedirs(os.path.dirname(BOUT), exist_ok=True)
    blob = json.dumps({k: v["list"] for k, v in forms.items()}, sort_keys=True, indent=0)
    open(BOUT, "w").write(blob)
    out = dict(songs=len(rows), artists=len({r["artist"] for r in rows}), carry=dict(carry), unexaminable_reasons=dict(why_c),
               chord_cover=dict(bare_hist), examinable=len(ex), examinable_artists=len({r["artist"] for r in ex}),
               side_all=dict(side), side_examinable=dict(side_ex), covered_nf_examinable={str(k): v for k, v in sorted(nf_ex.items())},
               forms={k: {kk: vv for kk, vv in v.items() if kk != "list"} for k, v in forms.items()},
               pairs_file_sha256=hashlib.sha256(blob.encode()).hexdigest(), outcome_md5=oc["md5"])
    json.dump(out, open(os.path.join(HERE, "count_out.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
