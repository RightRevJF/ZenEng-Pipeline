"""wf.py: the formulas window's WHOLE_FLOOR_READING (reports/formulas/rules/WHOLE_FLOOR_READING.md on branch formulas at deb3d46c,
unchanged at the branch head 27667f16), as WF_whole_floor/PREDICTION.md maps it, clause by clause, on T1's bench less song 70.

    python3 wf.py --selftest   made-up songs only (the formulas window's own generators)
    python3 wf.py --dry        the bench, its lines and line types, outs, which k6 copies are present, D's power from the
                               realised n; no I, EXCESS, floor or belonging is computed
    python3 wf.py --run        the reading; refuses unless this file and PREDICTION.md are committed, unmodified and pushed

Inputs, read-only:
  - the formulas window's code, taken byte for byte from git objects at deb3d46c (identity_own_bound.py blob d1864f3b,
    whole_floor_dry.py blob 237ba64f) into FWCODE; the blobs are checked before import.
  - origin/main (worktree MAINRO): our records (studies/production/rated_records, songs/p86), T1's k6 copies of our songs
    (studies/framework/degraded), degrade.py (to remake the real songs' copies), common_fw.py on this branch (the record reader).
  - origin/luthier-v8-stage1 (worktree LV8): the two Gardener records.
  - outside the repository: the 20 Hooktheory records (hooktheory_to_record.py on Hooktheory.json.gz, sha256 917b7cd5...e0c)
    and their k6 copies (degrade.run, seeds md5(song|kind|strength), checked against T1's MANIFEST.json). CC BY-NC-SA 3.0,
    credit Hooktheory. Nothing from them is written here beyond names, counts and readings."""
import os, sys, json, gzip, random, subprocess, importlib.util, math, collections

HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
MAINRO, LV8 = "/home/claude/mainro", "/home/claude/lv8"
REAL, REALDMG = "/home/claude/data/real", "/home/claude/data/realdmg"
FWCODE = "/home/claude/fwcode"
FORMULAS_COMMIT = "deb3d46c"
BLOBS = {"identity_own_bound.py": "d1864f3b", "whole_floor_dry.py": "237ba64f"}
N_SHUF = 60                       # the floor of record for a real record: 60 scrambles a stream (whole_any)
STREAMS = ("both", "pitch", "rhythm")
ALPHA_D = 0.05 / 3


def _mod(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); sys.modules[name] = m
    s.loader.exec_module(m); return m


def load_formulas():
    os.makedirs(FWCODE, exist_ok=True)
    for f, blob in BLOBS.items():
        b = subprocess.run(["git", "-C", REPO, "rev-parse", f"{FORMULAS_COMMIT}:reports/formulas/code/{f}"], capture_output=True, text=True).stdout.strip()
        if not b.startswith(blob): raise SystemExit(f"REFUSED: {f} at {FORMULAS_COMMIT} is blob {b[:8]}, not {blob}")
        src = subprocess.run(["git", "-C", REPO, "show", f"{FORMULAS_COMMIT}:reports/formulas/code/{f}"], capture_output=True).stdout
        open(os.path.join(FWCODE, f), "wb").write(src)
    sys.path.insert(0, FWCODE)
    OB = _mod("identity_own_bound", os.path.join(FWCODE, "identity_own_bound.py"))
    DRY = _mod("whole_floor_dry", os.path.join(FWCODE, "whole_floor_dry.py"))
    return OB, DRY


CF = _mod("common_fw", os.path.join(FW, "common_fw.py"))

# ------------------------------------------------------------------ the bench: T1's songs less song 70
OURS = [("song52", os.path.join(MAINRO, "studies/production/rated_records/song52_the_room_next_door.record.json")),
        ("song54", os.path.join(MAINRO, "studies/production/rated_records/song54_the_man_mama_prayed_id_be.record.json")),
        ("song55", os.path.join(MAINRO, "studies/production/rated_records/song55_your_yard_man.record.json")),
        ("song76", os.path.join(MAINRO, "songs/p86/lyric76.run.song.json")),
        ("gardener_V3", os.path.join(LV8, "studies/production/song32/fourteenth_reading.song.json")),
        ("gardener_original", os.path.join(LV8, "studies/framework/gardener_original.song.json"))]
REALS = [(f"real{i:02d}", os.path.join(REAL, f"real{i:02d}.song.json")) for i in range(1, 21)]


def _load(p):
    return json.load(gzip.open(p)) if p.endswith(".gz") else json.load(open(p))


def k6_path(name, s):
    if name.startswith("real"): return os.path.join(REALDMG, name, f"{name}__k6_random_pitch_s{s}.json")
    return os.path.join(MAINRO, "studies/framework/degraded", name, f"{name}__k6_random_pitch_s{s}.json.gz")


def to_lines(rec):
    """the sung line only: one line per (section, line) the record marks, in song order; (onset, length) in quarter beats
    (the records' 12 ticks a quarter), MIDI pitch. Every record on this bench marks its lines (checked in --dry); the rule's
    fallback (a line ends at a rest of a beat or more) is in cut_at_rests and is used only where a record marks none."""
    S = CF.read(rec, tonic=0)
    ls = [[(n["on"] / 12.0, n["dur"] / 12.0, n["midi"]) for n in ns] for _, ns in S.lines()]
    return ls, S


def cut_at_rests(notes):
    out, cur, end = [], [], None
    for (o, d, m) in notes:
        if cur and o - end >= 1.0: out.append(cur); cur = []
        cur.append((o, d, m)); end = o + d
    if cur: out.append(cur)
    return out


def marks_lines(S):
    return len({(n["sec"], n["line"]) for n in S.notes}) > len({n["sec"] for n in S.notes})


def bench():
    B, outs = [], []
    for name, p in OURS + REALS:
        r = _load(p); ls, S = to_lines(r)
        if not marks_lines(S): ls = cut_at_rests([(n["on"] / 12.0, n["dur"] / 12.0, n["midi"]) for n in S.notes])
        ls = [l for l in ls if l]
        entry = dict(name=name, lines=ls, real=name.startswith("real"), bar=S.bar / 12.0, marked=marks_lines(S), notes=sum(map(len, ls)))
        entry["k6"] = {}
        for s in (1, 2):
            q = k6_path(name, s)
            if os.path.exists(q): entry["k6"][s] = to_lines(_load(q))[0]
        (B if len(ls) >= 4 else outs).append(entry)
    return B, outs


# ------------------------------------------------------------------ the sign test and D's power
def binom_tail(k, n, p=0.5):
    return sum(math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(k, n + 1))


def need(n, alpha=ALPHA_D):
    for k in range(n + 1):
        if binom_tail(k, n) <= alpha: return k
    return None


def spearman(x, y):
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and v[o[j + 1]] == v[o[i]]: j += 1
            for t in range(i, j + 1): r[o[t]] = (i + j) / 2.0
            i = j + 1
        return r
    a, b = rk(x), rk(y); ma, mb = sum(a) / len(a), sum(b) / len(b)
    num = sum((p - ma) * (q - mb) for p, q in zip(a, b)); den = math.sqrt(sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b))
    return num / den if den else float("nan")


# ------------------------------------------------------------------ dry: structure only
def dry():
    B, outs = bench()
    OB, _ = load_formulas()
    rows = []
    for e in B:
        types = OB.types_of(e["lines"])
        rows.append(dict(song=e["name"], real=e["real"], lines_marked=e["marked"], lines=len(e["lines"]), line_types=len(types),
                         notes=e["notes"], bar_beats=e["bar"], k6=sorted(e["k6"]),
                         k6_same_shape=all([len(l) for l in e["k6"][s]] == [len(l) for l in e["lines"]] for s in e["k6"])))
    nD = sum(1 for r in rows if r["real"] and r["line_types"] >= 2)
    power = {f"true share {p}": round(binom_tail(need(nD), nD, p), 3) for p in (0.65, 0.75, 0.85, 0.9)}
    out = dict(bench=rows, outs=[o["name"] for o in outs], n_bench=len(B), n_real_for_D=nD, D_needs=need(nD), D_power=power)
    json.dump(out, open(os.path.join(HERE, "dry.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))


# ------------------------------------------------------------------ the reading
def guard():
    for p in (os.path.abspath(__file__), os.path.join(HERE, "PREDICTION.md")):
        rel = os.path.relpath(p, REPO)
        log = subprocess.run(["git", "-C", REPO, "log", "--format=%H", "origin/judging-research", "--", rel], capture_output=True, text=True).stdout.strip()
        diff = subprocess.run(["git", "-C", REPO, "diff", "--name-only", "origin/judging-research", "--", rel], capture_output=True, text=True).stdout.strip()
        if not log or diff: raise SystemExit(f"REFUSED: {rel} not committed, unmodified and pushed to origin/judging-research")


def run():
    guard()
    OB, DRY = load_formulas()
    B, outs = bench()
    n = len(B)
    others = lambda i: [B[j]["lines"] for j in range(n) if j != i]
    res = dict(formulas_commit=FORMULAS_COMMIT, n_bench=n, outs=[o["name"] for o in outs], songs={})
    # A: the controls, every song, both matched (and each stream, printed)
    A_fail = []
    for i, e in enumerate(B):
        x, W = e["lines"], others(i)
        up = [[(o, d, m + 2) for (o, d, m) in ln] for ln in x]
        pad = [[(o + e["bar"], d, m) for (o, d, m) in ln] for ln in x]
        both = [[(o + e["bar"], d, m + 2) for (o, d, m) in ln] for ln in x]
        a = {}
        for st in STREAMS:
            I0 = OB.in_stream(st, OB.own_and_bound, x, W)["I"]
            a[st] = {k: OB.in_stream(st, OB.own_and_bound, y, W)["I"] == I0 for k, y in (("tone", up), ("bar", pad), ("both", both))}
        res["songs"][e["name"]] = dict(A=a)
        if not all(a["both"].values()): A_fail.append(e["name"])
    res["A"] = dict(failures=A_fail, exact_all_streams=all(all(v.values()) for s in res["songs"].values() for v in s["A"].values()))
    if A_fail:
        res["verdict"] = "A failed: B to D void"; json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1); print(json.dumps(res, indent=1)); return
    # the floor of record, every song: whole_any, 60 scrambles a stream, seed = the song's place on the bench
    for i, e in enumerate(B):
        f = OB.whole_any(e["lines"], others(i), n=N_SHUF, seed=i)
        res["songs"][e["name"]].update(floor=dict(PASS=f["PASS"], **{st: dict(PASS=v["PASS"], I=v["I"], EXCESS=v["EXCESS"]) for st, v in f["streams"].items()}))
        print(e["name"], "floor", f["PASS"], {st: v["PASS"] for st, v in f["streams"].items()}, flush=True)
    # B: k6 at both strengths, stream by stream, on songs that pass that stream's floor
    Bres = {}
    for st in STREAMS:
        rows = []
        for i, e in enumerate(B):
            fs = res["songs"][e["name"]]["floor"][st]
            if not fs["PASS"] or not e["k6"]: continue
            r = dict(song=e["name"], excess=fs["EXCESS"])
            for s, y in sorted(e["k6"].items()):
                g = OB.in_stream(st, OB.whole_floor, y, others(i), n=N_SHUF, seed=i)
                r[f"s{s}"] = dict(EXCESS=g["EXCESS"], PASS=g["PASS"], lower=g["EXCESS"] < fs["EXCESS"])
            r["both_strengths_lower"] = all(r[f"s{s}"]["lower"] for s in e["k6"]) and len(e["k6"]) == 2
            rows.append(r)
        npass = sum(1 for e in B if res["songs"][e["name"]]["floor"][st]["PASS"])
        exc = [r["song"] for r in rows if not r["both_strengths_lower"]]
        judged = st != "rhythm"
        Bres[st] = dict(songs_passing_floor=npass, of=n, read=len(rows), exceptions=exc,
                        copies_passing_floor=sum(r[k]["PASS"] for r in rows for k in ("s1", "s2") if k in r),
                        copies_read=sum(1 for r in rows for k in ("s1", "s2") if k in r),
                        thin=npass < n / 2, judged=judged,
                        verdict=("printed, not judged" if not judged else "no reading" if not rows else
                                 ("KILL" if exc else "holds") + (" (thin)" if npass < n / 2 else "")),
                        rows=rows)
    res["B"] = Bres
    # C: the clone; near copy with its model in the world, both matched, 60 scrambles
    cp = []
    for i, e in enumerate(B):
        y = DRY.near_copy(e["lines"], random.Random(2000 + i))
        g = OB.whole_floor(y, others(i) + [e["lines"]], n=N_SHUF, seed=i)
        cp.append(g["PASS"]); res["songs"][e["name"]]["C"] = dict(PASS=g["PASS"], EXCESS=g["EXCESS"])
    res["C"] = dict(copies_passing=sum(cp), of=n, verdict="KILL" if sum(cp) > n / 10 else "holds")
    # D: the transplant, on the real songs of the bench
    Drows = []
    for i, e in enumerate(B):
        if not e["real"]: continue
        x = e["lines"]
        if len(OB.types_of(x)) < 2: continue
        r = random.Random(1000 + i)
        oth = others(i); idx = list(range(len(oth))); r.shuffle(idx)
        donors = [oth[j] for j in idx[:len(idx) // 2]]; world = [oth[j] for j in idx[len(idx) // 2:]]
        y, gone, came = DRY.transplant(x, donors, r)
        row = dict(song=e["name"], gone=len(gone), came=len(came))
        for st in STREAMS:
            bx, by = OB.in_stream(st, OB.belonging, x, world), OB.in_stream(st, OB.belonging, y, world)
            own = sum(bx[u] for u in gone) / len(gone); foreign = sum(by.get(u, 0.0) for u in came) / len(came)
            row[st] = dict(own=own, foreign=foreign, holds=own > foreign)
        Drows.append(row)
    nD = len(Drows); k_need = need(nD) if nD else None
    Dst = {}
    for st in STREAMS:
        k = sum(r[st]["holds"] for r in Drows)
        p = binom_tail(k, nD) if nD else None
        Dst[st] = dict(holds=k, of=nD, share=k / nD if nD else None, p_one_sided=p, passes=bool(nD and p <= ALPHA_D))
    passed = [st for st in STREAMS if Dst[st]["passes"]]
    res["D"] = dict(streams=Dst, needs=k_need, rows=Drows,
                    verdict=("not killed (carried by " + ", ".join(passed) + ")") if passed else ("not passed, thin" if nD < 20 else "KILL"))
    # beside, not judged
    reals = [e for e in B if e["real"]]; ours = [e for e in B if not e["real"]]
    res["beside"] = dict(
        real_pass_floor=f"{sum(res['songs'][e['name']]['floor']['PASS'] for e in reals)} of {len(reals)}",
        ours_pass_floor=f"{sum(res['songs'][e['name']]['floor']['PASS'] for e in ours)} of {len(ours)}",
        by_stream={st: dict(real=sum(res['songs'][e['name']]['floor'][st]['PASS'] for e in reals), ours=sum(res['songs'][e['name']]['floor'][st]['PASS'] for e in ours)) for st in STREAMS},
        spearman_excess_notes={st: dict(all=spearman([res['songs'][e['name']]['floor'][st]['EXCESS'] for e in B], [e['notes'] for e in B]),
                                        real=spearman([res['songs'][e['name']]['floor'][st]['EXCESS'] for e in reals], [e['notes'] for e in reals])) for st in STREAMS})
    json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k not in ("songs",)}, indent=1, default=str)[:6000])


# ------------------------------------------------------------------ selftest on made-up songs
def selftest():
    OB, DRY = load_formulas(); f = 0
    rng = random.Random(7)
    whole = [OB._organism(rng) for _ in range(8)]
    x = whole[0]; W = whole[1:]
    f += not (OB.own_and_bound([[(o, d, m + 2) for (o, d, m) in l] for l in x], W)["I"] == OB.own_and_bound(x, W)["I"])
    f += not (OB.own_and_bound([[(o + 4, d, m) for (o, d, m) in l] for l in x], W)["I"] == OB.own_and_bound(x, W)["I"])
    f += not (cut_at_rests([(0, 1, 60), (1, 1, 62), (3, 1, 64), (4, 0.5, 65)]) == [[(0, 1, 60), (1, 1, 62)], [(3, 1, 64), (4, 0.5, 65)]])
    f += not (cut_at_rests([(0, 1, 60), (1.5, 1, 62)]) == [[(0, 1, 60), (1.5, 1, 62)]])
    f += not (need(20) == 16 and need(24) == 18 and need(100) == 62)
    f += not (abs(spearman([1, 2, 3, 4], [10, 20, 30, 40]) - 1) < 1e-12 and abs(spearman([1, 2, 3, 4], [4, 3, 2, 1]) + 1) < 1e-12)
    g = OB.whole_any(x, W, n=N_SHUF, seed=0); f += not set(g["streams"]) == set(STREAMS)
    y, gone, came = DRY.transplant(x, W[:3], random.Random(1)); f += not (len(gone) == len(OB.types_of(x)) // 2 and len(y) == len(x))
    print(f"selftest: 8 checks, {f} failures"); return f


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a: sys.exit(selftest())
    elif "--dry" in a: dry()
    elif "--run" in a: run()
    else: print(__doc__)
