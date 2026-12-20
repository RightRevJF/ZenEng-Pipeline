"""Statement B's exam, first batch (judging research, 19 Dec 2026). The rule is PREDICTION.md in this folder.

    python3 run_b.py --dry    # the module on three songs that are NOT on the bench (single-song artists): does it run, how long
    python3 run_b.py          # the first batch, once; refuses unless PREDICTION.md, run_b.py and exam_record.py are committed,
                              # clean and pushed, and the pair file's sha256 matches count_out.json

Needs, outside the repo: Hooktheory.json.gz; the pair file from count_b.py ($BOUT); the module's code folder at be156c00
($MODULE_DIR, default /home/claude/dl/module_be156c00/reports/formulas/code), checked blob by blob against the commit.
The module sees only the anonymous record (no title, artist or id), one song at a time; it never sees the partner or the label.
The second, sealed set is never converted or scored here.
Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Discogs-VI 20240701 (CC BY-SA 4.0)."""
import os, sys, json, gzip, hashlib, subprocess, collections, math, time
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "studies/judging_research/run05/experiments"))
sys.path.insert(0, HERE)
import common as C
import exam_record as X
MODULE_COMMIT = "be156c004fc83343a284dfac14141b006fc676a5"
MODULE_DIR = os.environ.get("MODULE_DIR", "/home/claude/dl/module_be156c00/reports/formulas/code")
BOUT = os.environ.get("BOUT", "/home/claude/dl/b_exam/pairs.json")
md5 = lambda s: hashlib.md5(s.encode()).hexdigest()
FORM = "wide_all"


def git(*a):
    return subprocess.run(["git", "-C", HERE, *a], capture_output=True, text=True).stdout.strip()


def guard():
    for f in ("PREDICTION.md", "run_b.py", "exam_record.py"):
        log = git("log", "--format=%H", "-1", "--", f)
        if not log or git("status", "--porcelain", "--", f) or "origin/judging-research" not in git("branch", "-r", "--contains", log):
            sys.exit(f"{f} not committed, clean and pushed: NOT run")


def module():
    """the module's whole code folder, each file checked against the named commit."""
    for root, _, files in os.walk(MODULE_DIR):
        for f in files:
            if not f.endswith(".py"):
                continue
            p = os.path.join(root, f); rel = os.path.relpath(p, os.path.join(MODULE_DIR, "..", "..", ".."))
            want = git("rev-parse", f"{MODULE_COMMIT}:{rel}")
            have = subprocess.run(["git", "hash-object", p], capture_output=True, text=True).stdout.strip()
            if want != have:
                sys.exit(f"module file {rel} differs from {MODULE_COMMIT[:8]}: NOT run")
    sys.path.insert(0, MODULE_DIR)
    import equations_join_nobar as M
    return M


def first_batch(P):
    """rule 3: whole artists in md5(artist|B1batch) order until the batch holds half the pairs, rounded up."""
    by = collections.defaultdict(list)
    for p in P:
        by[p["artist"]].append(p)
    first = []
    for a in sorted(by, key=lambda a: md5(a + "|B1batch")):
        if len(first) >= math.ceil(len(P) / 2):
            break
        first += by[a]
    return first


def score(M, rec):
    t = time.time()
    try:
        q = float(M.Q(rec))
        if not math.isfinite(q):
            return None, "not finite", time.time() - t
        return q, None, time.time() - t
    except Exception as e:                      # rule 6: a record the module cannot read is reported, not filled
        return None, f"{type(e).__name__}: {e}", time.time() - t


def share(pairs, Q, pick=None):
    """share right: 1 if the covered member reads higher, 0.5 a tie (within 1e-9), 0 lower; pick(p) -> +1/-1/0 overrides Q."""
    v = []
    for p in pairs:
        if pick is None:
            a, b = Q.get(p["covered"]), Q.get(p["never"])
            if a is None or b is None:
                continue
            d = a - b
        else:
            d = pick(p)
        v.append(1.0 if d > 1e-9 else (0.5 if abs(d) <= 1e-9 else 0.0))
    return (round(sum(v) / len(v), 4), len(v)) if v else (None, 0)


def main(dry):
    R = C.load_rows(verbose=False); D = json.load(gzip.open(C.RAW))
    if dry:
        M = module()
        nart = collections.Counter(r["artist"] for r in R["allsongs"])
        cand = sorted((r for r in R["allsongs"] if nart[r["artist"]] == 1 and r["nclips"] >= 2), key=lambda r: md5(r["vid"] + "|dry"))
        n = 0
        for r in cand:
            rec, why = X.record([D[c["k"]] for c in r["clips"]])
            if why:
                continue
            q, err, dt = score(M, rec)
            print("dry (not a bench song):", X.stats(rec), "Q", q, err, f"{dt:.1f}s"); n += 1
            if n == 3:
                break
        return
    guard()
    cnt = json.load(open(os.path.join(HERE, "count_out.json")))
    blob = open(BOUT).read()
    if hashlib.sha256(blob.encode()).hexdigest() != cnt["pairs_file_sha256"]:
        sys.exit("pair file differs from the count's: NOT run")
    P = json.loads(blob)[FORM]
    first = first_batch(P)
    assert len(first) == 70, len(first)
    M = module()
    # the two prints asked (research vectors 19 Dec 10:41; the maintainer 11:07), added before the run; neither changes a count:
    # told() per row (formulas' exam_check at 63c9573c, not the module), and what the listener holds in each song, recorded by
    # passing the module's own listener through unchanged (its output is returned as it is; Q is not altered).
    sys.path.append(os.environ.get("EXAM_CHECK_DIR", "/home/claude/dl/formulas_63c9573c/reports/formulas/code"))
    from exam_check import told
    _phi, PH = M.E.LISTENER, []
    def _seen(song, ladders):
        ph = _phi(song, ladders); PH.append([float(x) for x in ph]); return ph
    M.E.LISTENER = _seen
    rows = {r["vid"]: r for r in R["rows"]}
    Q, ST, ERR, secs, TOLD, HELD = {}, {}, {}, 0.0, {}, {}
    for v in sorted({p[s] for p in first for s in ("covered", "never")}, key=lambda v: md5(v + "|order")):
        rec, why = X.record([D[c["k"]] for c in rows[v]["clips"]])
        assert not why, (v, why)
        ST[v] = X.stats(rec); TOLD[v] = told(rec)
        PH.clear()
        q, err, dt = score(M, rec); secs += dt
        allph = [x for ph in PH for x in ph]
        HELD[v] = dict(calls=len(PH), holds_any=any(x > 0 for x in allph), mean=round(sum(allph) / len(allph), 4) if allph else None)
        if err:
            ERR[v] = err
        else:
            Q[v] = q
    read = [p for p in first if p["covered"] in Q and p["never"] in Q]
    s, n = share(read, Q)
    from scipy.stats import binom
    k = sum(1 for p in read if Q[p["covered"]] - Q[p["never"]] > 1e-9) + 0.5 * sum(1 for p in read if abs(Q[p["covered"]] - Q[p["never"]]) <= 1e-9)
    p_one = float(1 - binom.cdf(math.ceil(k) - 1, n, 0.5)) if n else None
    if len(read) < 0.9 * len(first):
        verdict = "NOT EXAMINED (the module could not read more than a tenth of the batch's pairs)"
    elif s >= 0.65 and p_one < 0.05:
        verdict = "PASS on the first batch (the sealed set decides statement B)"
    else:
        verdict = "FAIL (under 65 in 100 on the first batch)"
    # prints (rule 5), none of which changes the verdict
    out = dict(form=FORM, batch=len(first), read=len(read), errors=ERR, right=k, share=s, p_one_sided=p_one, verdict=verdict,
               module_seconds=round(secs, 1))
    vs = sorted(HELD)
    out["listener"] = dict(songs=len(vs), share_holding_anything=round(sum(HELD[v]["holds_any"] for v in vs) / len(vs), 4) if vs else None,
                           mean_phi=round(sum(HELD[v]["mean"] or 0 for v in vs) / len(vs), 4) if vs else None)
    out["told_nonempty"] = sum(1 for v in TOLD if TOLD[v])
    out["without_flagged"] = share([p for p in read if not p["flag"]], Q)
    seen = set(); one = []
    for p in read:
        if p["artist"] not in seen:
            seen.add(p["artist"]); one.append(p)
    out["one_pair_an_artist"] = share(one, Q)
    out["covered_before_2000"] = share([p for p in read if p["cy"] < 2000], Q)
    out["covered_2000_on"] = share([p for p in read if p["cy"] >= 2000], Q)
    out["same_number_of_sections"] = share([p for p in read if ST[p["covered"]]["sections"] == ST[p["never"]]["sections"]], Q)
    leaks = {}
    for f in ("beats", "sounding", "seconds", "bpm", "sections", "lines"):
        lp = lambda p, f=f: (ST[p["covered"]][f] or 0) - (ST[p["never"]][f] or 0)
        alone = share(read, Q, pick=lp)
        agree = [1.0 if (lp(p) > 0) == (Q[p["covered"]] > Q[p["never"]]) else 0.0 for p in read if abs(lp(p)) > 1e-9]
        leaks[f] = dict(alone_picks_covered=alone, module_agrees_with_it=(round(sum(agree) / len(agree), 4) if agree else None, len(agree)))
    out["leaks"] = leaks
    flag_leak = s is not None and s >= 0.65 and any(
        (L["alone_picks_covered"][0] or 0) >= s or (L["module_agrees_with_it"][0] or 0) >= 0.80 for L in leaks.values())
    out["leak_flag"] = flag_leak
    rel = []
    for i in range(1000):
        v = []
        for p in read:
            d = Q[p["covered"]] - Q[p["never"]]
            if int(md5(f"{p['covered']}|{p['never']}|{i}"), 16) % 2:
                d = -d
            v.append(1.0 if d > 1e-9 else (0.5 if abs(d) <= 1e-9 else 0.0))
        rel.append(sum(v) / len(v))
    rel.sort()
    out["relabelled_control"] = dict(mean=round(sum(rel) / len(rel), 4), lo=round(rel[25], 4), hi=round(rel[974], 4))
    out["pairs"] = [dict(i=i, artist_md5=md5(p["artist"])[:8], covered_Q=Q.get(p["covered"]), never_Q=Q.get(p["never"]), nf=p["nf"], cy=p["cy"],
                         flag=p["flag"], covered=ST.get(p["covered"]), never=ST.get(p["never"]),
                         told_covered=TOLD.get(p["covered"]), told_never=TOLD.get(p["never"]),
                         held_covered=HELD.get(p["covered"]), held_never=HELD.get(p["never"])) for i, p in enumerate(first)]
    json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "pairs"}, indent=1))


if __name__ == "__main__":
    main("--dry" in sys.argv)
