"""J4 (PREDICTION.md, 3904aa47): every measure held, read on each song and each of its damaged copies (T1), scored by the rule file.
The guard runs first and refuses, before any record is read, unless PREDICTION.md, this file and the measure files are committed, unmodified
and pushed. --dry pairs each song with itself (reads no damaged copy) to test the code.
Usage: python3 run.py [--dry]   (expects /home/claude/lv8 = origin/luthier-v8-stage1, the 20 records in /home/claude/dl/real20 and their
copies in /home/claude/dl/real20_damage, both made by hooktheory_to_record.py and run_t1.py)."""
import os, sys, json, gzip, math, collections, io, contextlib
import numpy as np
from scipy.stats import binom
HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); JR = os.path.dirname(FW)
sys.path[:0] = [HERE, FW, os.path.join(FW, "J1_known_answers"), os.path.join(FW, "J2_whole_song"), os.path.join(FW, "J3_parts"),
                os.path.join(JR, "run12", "experiments")]
import common12 as C12
LV8 = "/home/claude/lv8"; REAL = "/home/claude/dl/real20"; REALD = "/home/claude/dl/real20_damage"
DRY = "--dry" in sys.argv
GUARDED = [os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "run.py"), os.path.join(FW, "common_fw.py"),
           os.path.join(FW, "J1_known_answers", "run.py"), os.path.join(FW, "J2_whole_song", "measures_j2.py"),
           os.path.join(FW, "J3_parts", "measures_j3.py"), os.path.join(FW, "J3_parts", "run.py")]
if not DRY:
    for p in GUARDED:
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: no record read")

import common_fw as R
import importlib.util
def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
J1 = _load("j1run", os.path.join(FW, "J1_known_answers", "run.py"))
import measures_j2 as M2, measures_j3 as M3
J3 = _load("j3run", os.path.join(FW, "J3_parts", "run.py"))
sys.path.insert(0, os.path.join(LV8, "lib", "luthier")); import whole_song as WS

ALPHA = 0.05 / 45; K = 45
VOICE = {"k1_lines", "k2_sections", "k5_even_rhythm", "k6_random_pitch", "k7_title_returns", "k10_keyword_passing", "k12_line_flat", "k13_return_removed"}
KNOWN_ONLY = {"k3_refrain_low", "k4_top_unstressed", "k11_refrain_under"}
J1COLS = [c for c in J1.COLS]                                                                  # 30 (name, sign)
J2COLS = [("J2_CONTRAST_REG", +1), ("J2_CONTRAST_DEN", +1), ("J2_RETURN", +1), ("J2_SAME_BAR", -1), ("J2_SPECTRAL_native", +1), ("J2_SPECTRAL_whole", +1),
          ("J2_MEMORY_native", +1), ("J2_MEMORY_whole", +1)]
VCOLS = J1COLS + J2COLS + [("J3_VOICE_REGISTER_CHANGE", +1), ("WS_composite_pairs", +1), ("WS_cells_heard_before", +1), ("WS_distinct_shape_share", -1)]
PCOLS = [("J3_OFF_VOICE", +1), ("J3_TEXTURE_CHANGE", +1), ("J3_ACC_REGISTER_CHANGE", +1)]
ALL = VCOLS + PCOLS
assert len(ALL) == K, len(ALL)
LIKENESS = {c for c, _ in ALL if c.startswith(("composite", "spectral", "CMP", "realness", "band", "bands", "sections_inside", "gap_", "J2_SPECTRAL", "WS_composite"))}
SCOPE = {c: VOICE for c, _ in VCOLS}
SCOPE["J3_OFF_VOICE"] = {"k8a_held_chord", "k8b_same_figure", "k1_lines", "k5_even_rhythm", "k10_keyword_passing"}
SCOPE["J3_TEXTURE_CHANGE"] = SCOPE["J3_ACC_REGISTER_CHANGE"] = {"k8a_held_chord", "k8b_same_figure"}
VOICE_SCOPED = {c for c, _ in VCOLS}


def nan(x):
    return x is None or (isinstance(x, float) and not math.isfinite(x))


def ws_record(S):
    """the record's voice in the print-chain form whole_song.read takes (every record read the same way)."""
    kind = {"chorus": "chorus", "verse": "verse", "bridge": "bridge"}
    return dict(bar=S.bar, melody=dict(notes=[dict(on=n["on"], dur=n["dur"], midi=n["midi"], sec=n["sec"], line=n["line"]) for n in S.notes]),
                form=[[s, kind.get(k, "other"), 1] for s, k in S.sections], parts={})


def measures(rec, name, tonic):
    out = {}; errs = []
    S = R.read(rec, name=name, tonic=tonic)
    with contextlib.redirect_stdout(io.StringIO()):
        try:
            r1 = J1.read_row(S); out.update({c: r1.get(c) for c, _ in J1COLS})
        except Exception as e:
            errs.append(f"J1: {str(e)[:80]}")
            for c, _ in J1COLS:                                      # read the blocks one at a time so one failure does not hide the rest
                out.setdefault(c, None)
            for f in (lambda: J1.composite_cols(S),):
                try: out.update({c: v for c, v in f().items() if c in dict(J1COLS)})
                except Exception as e2: errs.append(f"J1 composite: {str(e2)[:60]}")
        bpb = S.bar // 12 if S.bar % 12 == 0 else S.bar / 12.0
        ns = [(n["on"] / 12.0, n["dur"] / 12.0, n["midi"]) for n in S.notes]
        try:
            m2 = M2.all_measures(ns, bpb); out.update({"J2_" + k: m2[k] for k in ("CONTRAST_REG", "CONTRAST_DEN", "RETURN", "SAME_BAR", "SPECTRAL_native", "SPECTRAL_whole", "MEMORY_native", "MEMORY_whole")})
        except Exception as e: errs.append(f"J2: {str(e)[:80]}")
        try:
            voice, acc, bpb3 = J3.our_parts(name, rec); m3 = M3.all_measures(voice, acc, bpb3) or {}
            for k in ("VOICE_REGISTER_CHANGE", "OFF_VOICE", "TEXTURE_CHANGE", "ACC_REGISTER_CHANGE"): out["J3_" + k] = m3.get(k)
            if not m3:                                               # no parts (Hooktheory): the voice's register change read with the same windows
                vreg = []; v1 = voice[-1][0] + voice[-1][1] if voice else 0; w = math.floor(voice[0][0] / bpb3) * bpb3 if voice else 0
                while voice and w < v1:
                    vw = [n for n in voice if w <= n[0] < w + 8 * bpb3]
                    if len(vw) >= 12: vreg.append(float(np.median([n[2] for n in vw])))
                    w += 8 * bpb3
                out["J3_VOICE_REGISTER_CHANGE"] = float(np.std(vreg)) if len(vreg) >= 2 else None
        except Exception as e: errs.append(f"J3: {str(e)[:80]}")
        try:
            w = WS.read(ws_record(S), S.tonic)
            pv = [0.0 if p.get("dropped") else p.get("composite") for p in w["pairs"]]
            out["WS_composite_pairs"] = float(np.mean(pv)) if pv and all(x is not None for x in pv) else None
            sm = w["sameness"]; out["WS_cells_heard_before"] = sm["cells_heard_before"]; out["WS_distinct_shape_share"] = sm["distinct_line_shapes"] / max(1, sm["lines"])
        except Exception as e: errs.append(f"WS: {str(e)[:80]}")
    for c, _ in ALL: out.setdefault(c, None)
    out = {c: (None if nan(v) else float(v)) for c, v in out.items()}
    return out, errs


def load(path):
    if path.endswith(".gz"): return json.load(gzip.open(path))
    return json.load(open(path))


def main():
    man = json.load(open(os.path.join(LV8, "studies/framework/degraded/MANIFEST.json")))
    songs = collections.OrderedDict()
    for e in man:
        s = e["song"]
        if s not in songs:
            src = os.path.join(REAL, f"{s}.song.json") if s.startswith("real") else os.path.join(LV8, e["source"].replace("luthier-v8-stage1:", ""))
            songs[s] = dict(src=src, tonic=5 if s.startswith("gardener") else None, copies=[])
        if not e["file"]: continue
        f = os.path.join(REALD, e["file"].replace("outside the repo: ", "")) if not e["in_repo"] else os.path.join(LV8, e["file"])
        songs[s]["copies"].append(dict(kind=e["kind"], strength=e["strength"], clean=e["clean"], known=e.get("known") == "yes", file=f))
    res = dict(rule="PREDICTION.md (3904aa47)", dry=DRY, K=K, alpha=ALPHA, songs={}, errors={}, pairs=[])
    for s, d in songs.items():
        orig, er = measures(load(d["src"]), s, d["tonic"]); res["songs"][s] = dict(src=d["src"].replace(LV8 + "/", "luthier-v8-stage1:"), n_copies=len(d["copies"]), original=orig)
        if er: res["errors"][s] = er
        for c in d["copies"]:
            if DRY: cm, er2 = orig, []
            else: cm, er2 = measures(load(c["file"]), s, d["tonic"])
            if er2: res["errors"][f"{s} {c['kind']} s{c['strength']}"] = er2
            res["pairs"].append(dict(song=s, ours=not s.startswith("real"), kind=c["kind"], strength=c["strength"], clean=c["clean"], known=c["known"], copy=cm))
        print(s, len(d["copies"]), "copies", ("errors: " + str(er)) if er else "", flush=True)
    # ---------- scoring by the rule ----------
    def read_right(p, c, sg):
        x0, x1 = res["songs"][p["song"]]["original"][c], p["copy"][c]
        if x0 is None or x1 is None: return None
        return bool(sg * (x0 - x1) > 1e-12)
    def in_scope(p, c):
        if p["kind"] in SCOPE[c]: return True
        return c in VOICE_SCOPED and p["kind"] in KNOWN_ONLY and p["known"]
    V = {}
    for c, sg in ALL:
        per_song = collections.defaultdict(list); left_out = 0
        for p in res["pairs"]:
            if not in_scope(p, c): continue
            r = read_right(p, c, sg)
            if r is None: left_out += 1; continue
            per_song[p["song"]].append(r)
        N = len(per_song); tells = sum(1 for v in per_song.values() if sum(v) > len(v) / 2)
        allr = [x for v in per_song.values() for x in v]; share = float(np.mean(allr)) if allr else None
        if N:
            kcrit = next((k for k in range(N + 1) if binom.sf(k - 1, N, 0.5) <= ALPHA), None)
            power = float(binom.sf(kcrit - 1, N, 0.8)) if kcrit is not None else 0.0
            p_val = float(binom.sf(tells - 1, N, 0.5))
        else: kcrit, power, p_val = None, 0.0, None
        counted = power >= 0.2
        if share is None: verdict = "no pairs"
        elif counted and p_val < ALPHA and share >= 0.75: verdict = "passes the floor"
        elif share < 0.60 or tells <= N / 2: verdict = "out"
        else: verdict = "weak"
        def sub(pred):
            xs = [read_right(p, c, sg) for p in res["pairs"] if in_scope(p, c) and pred(p)]; xs = [x for x in xs if x is not None]
            return (round(float(np.mean(xs)), 3), len(xs)) if xs else (None, 0)
        by_kind = {}
        for kd in sorted({p["kind"] for p in res["pairs"]}, key=lambda k: (int(k.split("_")[0][1:].rstrip("ab")), k)):
            for st in (1, 2):
                xs = [read_right(p, c, sg) for p in res["pairs"] if p["kind"] == kd and p["strength"] == st]; xs = [x for x in xs if x is not None]
                ties = sum(1 for p in res["pairs"] if p["kind"] == kd and p["strength"] == st and res["songs"][p["song"]]["original"][c] is not None and p["copy"][c] is not None
                           and abs(res["songs"][p["song"]]["original"][c] - p["copy"][c]) <= 1e-12)
                if xs: by_kind[f"{kd} s{st}"] = dict(share=round(float(np.mean(xs)), 3), n=len(xs), ties=ties, in_scope=any(in_scope(p, c) for p in res["pairs"] if p["kind"] == kd and p["strength"] == st))
        blind = sorted({k.rsplit(" ", 1)[0] for k, v in by_kind.items() if v["in_scope"] and v["share"] <= 0.5})
        V[c] = dict(direction=sg, likeness=c in LIKENESS, N_songs=N, songs_tell=tells, k_crit=kcrit, power=round(power, 3), counted=counted, p=p_val,
                    pairs=len(allr), left_out=left_out, share=None if share is None else round(share, 3), verdict=verdict,
                    ours=sub(lambda p: p["ours"]), hooktheory=sub(lambda p: not p["ours"]), without_k6=sub(lambda p: p["kind"] != "k6_random_pitch"),
                    k6=sub(lambda p: p["kind"] == "k6_random_pitch"), blind_to=blind, by_kind=by_kind)
    res["verdicts"] = V
    out = os.path.join(HERE, "result_dry.json" if DRY else "result.json")
    json.dump(res, open(out, "w"), indent=1)
    L = ["| measure | kind of reading | N songs | tell | power | pairs | share right | ours | Hooktheory | verdict | blind to |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for c, _ in ALL:
        v = V[c]; L.append(f"| {c} | {'likeness' if v['likeness'] else 'mechanism'} | {v['N_songs']} | {v['songs_tell']} | {v['power']} | {v['pairs']} | {v['share']} | {v['ours'][0]} ({v['ours'][1]}) | {v['hooktheory'][0]} ({v['hooktheory'][1]}) | {v['verdict']} | {', '.join(b.split('_')[0] for b in v['blind_to'])} |")
    kinds = sorted({k for v in V.values() for k in v["by_kind"]}, key=lambda k: (int(k.split("_")[0][1:].rstrip("ab")), k))
    L += ["", "Share of pairs read right, by kind and strength (all made pairs, in scope or not; * = out of the measure's scope, a reading only)", "",
          "| measure | " + " | ".join(k.split("_")[0] + " " + k.split(" ")[1] for k in kinds) + " |", "|---|" + "---|" * len(kinds)]
    for c, _ in ALL:
        bk = V[c]["by_kind"]; L.append(f"| {c} | " + " | ".join((f"{bk[k]['share']:.2f}" + ("" if bk[k]["in_scope"] else "*")) if k in bk else "" for k in kinds) + " |")
    open(os.path.join(HERE, "table_dry.md" if DRY else "table.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L[:K + 2])); print("errors:", len(res["errors"]))


if __name__ == "__main__":
    main()
