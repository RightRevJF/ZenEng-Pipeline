"""T1(a) runner (judging research, 13 Dec 2026). Rule file: PREDICTION.md in this folder, committed and pushed before this runs.
    python3 t1_run.py extract   # stream Zenodo 3258042's chunks (fetched by byte range to CHUNKS), keep the named fields of matched lowlevel JSONs
    python3 t1_run.py run       # the 2,000 rows: LPD npz -> MIDI -> research vectors' code (pinned blob), primary and --flat
    python3 t1_run.py analyse   # CONC within store on both sides, the counted Spearman(s), the side readings; writes results.json here
Every stage passes guard(): PREDICTION.md and this file committed, unmodified and pushed to origin/judging-research, and the T1 code on
origin/research-vectors equal to the pinned blob. Data and outputs stay outside the repository (OUT) except results.json."""
import hashlib, json, math, os, subprocess, sys, tarfile, time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "../../../.."))
OUT = "/home/claude/dl/t1"
CHUNKS = OUT + "/chunks"
LPD = OUT + "/lpd/lpd_cleansed"
T1_BLOB = "cab7ff62777db201c860fced861b0b2656d9f1d6"
T1_PATH = "reports/research_vectors/code/t1_arrangement_spectrum.py"
COLS = ['melbands_flatness_db', 'barkbands_kurtosis', 'barkbands_skewness', 'melbands_crest', 'melbands_spread', 'spectral_centroid']
N_TARGET, PREVIEW_MAX_S, MIN_LONG, SEED = 2000, 60.0, 200, 20261213


def git(*a):
    return subprocess.run(["git", "-C", REPO] + list(a), capture_output=True, text=True).stdout.strip()


def pushed_clean(path):
    rel = os.path.relpath(path, REPO)
    if git("status", "--porcelain", "--", rel):
        return False
    head = git("rev-parse", "HEAD:" + rel)
    return bool(head) and head == git("rev-parse", "origin/judging-research:" + rel)


def guard():
    git("fetch", "origin", "judging-research", "research-vectors")
    for p in ("PREDICTION.md", "t1_run.py"):
        if not pushed_clean(os.path.join(HERE, p)):
            raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: nothing read")
    if git("rev-parse", "origin/research-vectors:" + T1_PATH) != T1_BLOB:
        raise SystemExit("REFUSED: the T1 code on research-vectors is not the pinned blob")


def t1_module():
    fp = OUT + "/t1_code/t1_arrangement_spectrum.py"
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(subprocess.run(["git", "-C", REPO, "cat-file", "blob", T1_BLOB], capture_output=True, text=True).stdout)
    if subprocess.run(["git", "hash-object", fp], capture_output=True, text=True).stdout.strip() != T1_BLOB:
        raise SystemExit("REFUSED: extracted T1 code does not hash to the pin")
    sys.path.insert(0, os.path.dirname(fp))
    import t1_arrangement_spectrum as T
    return T


def lpd_index():
    idx = {}
    for d, _, ff in os.walk(LPD):
        for f in sorted(ff):
            if f.endswith(".npz"):
                idx.setdefault(os.path.basename(d), []).append(os.path.join(d, f))
    return idx


class ChunkStream:
    """Reads the numbered byte-range chunks in order as one stream, waiting for each, deleting each after use."""
    def __init__(self):
        self.i, self.f = 0, None

    def _open(self):
        p = f"{CHUNKS}/{self.i:04d}.bin"
        while not os.path.exists(p):
            if os.path.exists(CHUNKS + "/ALLFETCHED") and not os.path.exists(p):
                return False
            if any(n.startswith("FAILED_") for n in os.listdir(CHUNKS)):
                raise SystemExit("a chunk failed to fetch")
            time.sleep(3)
        self.f = open(p, "rb")
        return True

    def read(self, n=-1):
        out = b""
        while n < 0 or len(out) < n:
            if self.f is None and not self._open():
                break
            b = self.f.read(-1 if n < 0 else n - len(out))
            if b:
                out += b
                continue
            self.f.close(); os.remove(f"{CHUNKS}/{self.i:04d}.bin"); self.i += 1; self.f = None
            open(CHUNKS + "/consumed", "w").write(str(self.i))
        return out


def keep(js):
    ll = js.get("lowlevel", {})
    row = {c: (ll.get(c) or {}).get("mean") for c in COLS}
    bb = (ll.get("barkbands") or {}).get("mean")
    row["bark_low_share"] = (sum(bb[:3]) / sum(bb)) if bb and sum(bb) > 0 else None
    row["onset_rate"] = (js.get("rhythm") or {}).get("onset_rate")
    row["length"] = ((js.get("metadata") or {}).get("audio_properties") or {}).get("length")
    return row


def extract():
    guard()
    ids = set(lpd_index())
    print(len(ids), "MSD IDs in LPD cleansed", flush=True)
    out, seen, n = {}, 0, 0
    with tarfile.open(fileobj=ChunkStream(), mode="r|gz") as tf:
        for m in tf:
            if not m.isfile():
                continue
            seen += 1
            name = os.path.basename(m.name)
            if not name.endswith(".lowlevel.json"):
                continue
            tid = name.split(".")[0]
            if tid in ids:
                try:
                    out[tid] = keep(json.load(tf.extractfile(m)))
                except Exception as e:
                    out[tid] = {"error": str(e)[:200]}
            if seen % 100000 == 0:
                print(seen, "members;", len(out), "kept", flush=True)
    json.dump(out, open(OUT + "/measured.json", "w"))
    print("members", seen, "matched lowlevel kept", len(out))


def finite_row(r):
    return r and "error" not in r and all(isinstance(r.get(c), (int, float)) and math.isfinite(r[c]) for c in COLS)


def one(args):
    tid, npz, preview = args
    import pypianoroll, pretty_midi
    import t1_arrangement_spectrum as T  # written and hash-checked once by run() before the pool forks
    mid = f"{OUT}/mid/{tid}.mid"
    try:
        if not os.path.exists(mid):
            mt = pypianoroll.load(npz)
            pm = mt.to_pretty_midi(default_tempo=float(mt.tempo[0]))
            pm.time_signature_changes = [pretty_midi.TimeSignature(4, 4, 0.0)]
            pm.write(mid)
        a = T.analyse(mid, preview=preview, flat=False)
        b = T.analyse(mid, preview=preview, flat=True)
        if a is None or b is None:
            return tid, None, "t1 returned no row"
        return tid, {"primary": a, "flat": b}, None
    except Exception as e:
        return tid, None, ("error: " + str(e))[:200]


def run():
    guard()
    from multiprocessing import Pool
    os.makedirs(OUT + "/mid", exist_ok=True)
    t1_module()
    meas = json.load(open(OUT + "/measured.json"))
    idx = lpd_index()
    import pypianoroll
    first = pypianoroll.load(next(iter(idx.values()))[0])
    vel_bool = all(tr.pianoroll.dtype == bool for tr in first.tracks)
    matched = sorted(set(idx) & set(meas), key=lambda t: hashlib.md5(("T1:" + t).encode()).hexdigest())
    multi = sum(len(idx[t]) > 1 for t in matched)
    refused = {"measured_not_finite": 0, "t1": {}}
    todo = []
    for t in matched:
        if not finite_row(meas[t]):
            refused["measured_not_finite"] += 1
            continue
        L = meas[t].get("length")
        todo.append((t, idx[t][0], not (isinstance(L, (int, float)) and L > PREVIEW_MAX_S)))
    rows = {}
    with Pool(2) as pool:
        for tid, res, err in pool.imap(one, todo, chunksize=4):
            if res is None:
                refused["t1"][tid] = err
            else:
                rows[tid] = res
            if len(rows) >= N_TARGET:
                pool.terminate()
                break
            if (len(rows) + len(refused["t1"])) % 200 == 0:
                print(len(rows), "rows,", len(refused["t1"]), "refused", flush=True)
    # keep the first N_TARGET good rows in the fixed order (imap is ordered, so they are)
    json.dump({"velocities_boolean": vel_bool, "matched": len(matched), "multi_npz_ids": multi, "refused": refused, "rows": rows},
              open(OUT + "/computed.json", "w"))
    print("matched", len(matched), "rows", len(rows), "measured refused", refused["measured_not_finite"], "t1 refused", len(refused["t1"]))


def rn(v):
    from scipy.stats import rankdata, norm
    v = np.asarray(v, float)
    return norm.ppf((rankdata(v) - 0.5) / len(v))


def conc(rows):
    """The arena's _conc (studies/arena/candidates/sound.py) on rows holding the six columns."""
    parts = [rn([r[c] for r in rows]) for c in COLS[:4]] + [-rn([r[c] for r in rows]) for c in COLS[4:]]
    return rn(np.mean(parts, axis=0))


def analyse():
    guard()
    from scipy.stats import spearmanr
    meas = json.load(open(OUT + "/measured.json"))
    comp = json.load(open(OUT + "/computed.json"))
    ids = list(comp["rows"])
    out = {"matched": comp["matched"], "multi_npz_ids": comp["multi_npz_ids"],
           "measured_refused": comp["refused"]["measured_not_finite"], "t1_refused": len(comp["refused"]["t1"]), "stores": {}}
    stores = {"preview": [t for t in ids if comp["rows"][t]["primary"]["preview"]],
              "long": [t for t in ids if not comp["rows"][t]["primary"]["preview"]]}
    rng = np.random.default_rng(SEED)
    for s, ts in stores.items():
        R = {"N": len(ts)}
        if len(ts) < (MIN_LONG if s == "long" else 10):
            R["counted"] = False
            out["stores"][s] = R
            continue
        M = conc([meas[t] for t in ts])
        for var in ("primary", "flat"):
            C = conc([{c: comp["rows"][t][var][c + ".mean"] for c in COLS} for t in ts])
            rho, p2 = spearmanr(C, M)
            boot = []
            for _ in range(1000):
                i = rng.integers(0, len(ts), len(ts))
                boot.append(spearmanr(C[i], M[i])[0])
            R[var] = {"rho_conc": float(rho), "p_one_sided": float(p2 / 2 if rho > 0 else 1 - p2 / 2),
                      "ci95": [float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5))],
                      "columns": {c: float(spearmanr([comp["rows"][t][var][c + ".mean"] for t in ts], [meas[t][c] for t in ts])[0]) for c in COLS}}
            ev = [(comp["rows"][t][var]["events_per_second"], meas[t]["onset_rate"]) for t in ts if isinstance(meas[t].get("onset_rate"), (int, float))]
            lo = [(comp["rows"][t][var]["low_share.mean"], meas[t]["bark_low_share"]) for t in ts if isinstance(meas[t].get("bark_low_share"), (int, float))]
            R[var]["events_vs_onset_rate"] = {"N": len(ev), "rho": float(spearmanr(*zip(*ev))[0]) if len(ev) > 9 else None}
            R[var]["low_share_vs_bark_0_150"] = {"N": len(lo), "rho": float(spearmanr(*zip(*lo))[0]) if len(lo) > 9 else None}
        R["counted"] = True
        R["se_run15"] = 0.011 * math.sqrt(9588 / len(ts))
        rho = R["primary"]["rho_conc"]
        if s == "preview":
            R["verdict"] = ("(a) passes on previews" if rho >= 0.3 else
                            "(a) not met on previews; not killed (the page's kill names whole recordings); (b) does not run"
                            + ("; the page and the preview agree on nothing usable" if rho < 0.1 else ""))
        else:
            R["verdict"] = "(a-whole) passes" if rho >= 0.3 else "(a-whole) killed (under 0.3 on whole recordings)"
        out["stores"][s] = R
    K = sum(1 for s in out["stores"].values() if s.get("counted"))
    out["K"], out["alpha"] = K, (0.05 / K if K else None)
    lens = [meas[t].get("length") for t in ids]
    out["length_s"] = {"min": min((x for x in lens if x), default=None), "median": float(np.median([x for x in lens if x])) if any(lens) else None,
                       "max": max((x for x in lens if x), default=None), "missing": sum(1 for x in lens if not x)}
    out["velocities_boolean"] = comp.get("velocities_boolean")
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    {"extract": extract, "run": run, "analyse": analyse}[sys.argv[1]]()
