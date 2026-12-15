"""p1_split/split.py: test songs' damaged-or-sound split (WHY_FIT_NO_PITCH.md section 3, prediction 1) on P1's 11 places, fixed
before the count (PREDICTION.md beside this file). Side-blind: each pair's two sides are read in file-name order and only the NUMBER
of damaged sides (0, 1 or 2) is written, never which side. The join with the readings of record is count.py's, after this file,
PREDICTION.md and split.json are pushed.

A side is DAMAGED at the place when, on any line pr03.read_line reads (3 or more syllables, spread in s and m) that has a syllable in
the place's bars, PR03's forbid 1 or forbid 2 fires, exactly as pr03.py (c5d3a653, blob 2ed263c9) codes them:
  forbid 1: the nucleus sits off the beat (metric weight 0) and is the line's shortest syllable;
  forbid 2: the line's last stressed syllable is shorter than the median of its stressed syllables.
Reported beside (not of record): LITERAL, any stressed syllable off the beat and shorter than the line's median syllable."""
import os, sys, json, gzip, subprocess, importlib.util, collections
import numpy as np
sys.dont_write_bytecode = True
REF = "/home/claude/lv8"; NEW = "/home/claude/lv8new"; PIN = "803a4bb6"
P_PATH = os.path.join(NEW, "studies", "bench", "pr03.py"); P_BLOB = "2ed263c9494abaa308b75821b8fb2a905de6b306"
if subprocess.run(["git", "hash-object", P_PATH], capture_output=True, text=True).stdout.strip() != P_BLOB: raise SystemExit("REFUSED: pr03.py blob")
if not subprocess.run(["git", "-C", REF, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.startswith(PIN): raise SystemExit("REFUSED: pin")
_s = importlib.util.spec_from_file_location("pr03_new", P_PATH); P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)
sys.path.insert(0, os.path.join(REF, "studies", "framework", "order_harmony")); import oh_measures as O
P1 = os.path.join(REF, "studies", "ears_to_notes", "P1")


def ref_path(p):
    if os.path.isabs(p): p = p.replace("/home/claude/zeneng-pipeline/", "")
    for d in (P1, REF):
        f = os.path.join(d, p)
        if os.path.exists(f): return f


def side_flags(path, bars0):
    rec = json.load(gzip.open(path)) if path.endswith(".gz") else json.load(open(path))
    key, turns = (None, None)
    if "lead" not in rec and "key" not in rec:
        key, turns = ("Dm", {55: "D"}) if ("gardener" in path or "fourteenth" in path) else ("C", None)   # as bench2.analyse
    R = O.Rec(rec, key, turns); sy = P.syllables(rec, R); lines = collections.OrderedDict()
    for s in sy: lines.setdefault(s["key"], []).append(s)
    f1 = f2 = lit = 0; nread = 0
    for k, L in lines.items():
        P.assign_s(L); r = P.read_line(L, question=any("?" in (x["text"] or "") for x in L))
        if r is None or not (r["bars"] & bars0): continue
        nread += 1
        nuc = next((i for i, x in enumerate(L) if x["s"] == 3), None); st = [i for i, x in enumerate(L) if x["stress"]]
        if nuc is not None and L[nuc]["w"] == 0 and L[nuc]["dur"] == min(x["dur"] for x in L): f1 += 1
        if len(st) >= 2 and L[st[-1]]["dur"] < np.median([L[i]["dur"] for i in st]): f2 += 1
        med = np.median([x["dur"] for x in L])
        if any(x["stress"] and x["w"] == 0 and x["dur"] < med for x in L): lit += 1
    return dict(damaged=(f1 + f2) > 0, literal=lit > 0, lines_read=nread, f1=f1, f2=f2)


def main():
    PL = json.load(open(os.path.join(P1, "PLACES.json"))); out = {}
    for pid, p in PL.items():
        sides = []
        for s, bk in (("set_aside", "bars_set_aside"), ("kept", "bars_kept")):
            bars0 = set()
            for ln in p["lines"]:
                b = ln.get(bk)
                if b: bars0 |= set(range(b[0] - 1, b[1]))
            f = ref_path(p[s]); sides.append((os.path.basename(f), side_flags(f, bars0)))
        sides.sort(key=lambda x: x[0])          # file-name order: nothing below names a side
        out[pid] = dict(n_damaged=sum(x[1]["damaged"] for x in sides), n_literal=sum(x[1]["literal"] for x in sides),
                        lines_read=sorted(x[1]["lines_read"] for x in sides),
                        cls={0: "sound/sound", 1: "damaged/sound", 2: "damaged/damaged"}[sum(x[1]["damaged"] for x in sides)])
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "split.json"), "w"), indent=1)
    for pid, v in out.items(): print(pid, v)
    print(collections.Counter(v["cls"] for v in out.values()))


if __name__ == "__main__":
    main()
