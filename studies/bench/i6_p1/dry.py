"""I6 on P1, the dry pass: structure only. For each place, both sides are read in file-name order (which side is kept is
never used), and only the pair's class from measure.pair_filter (the seam filter) is printed, with its reason, how the
sides differ away from the place, and whether the lines found by the place's bars are the lines PLACES.json names. ALIGN
is never computed here. Output: dry_output.txt beside this file."""
import json
import os
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REF = "/home/claude/lv8"; PIN = "803a4bb6"; P1 = os.path.join(REF, "studies", "ears_to_notes", "P1")
sys.path[:0] = [HERE, os.path.join(REF, "studies", "framework", "order_harmony")]
import oh_measures as O  # noqa: E402
import measure as M      # noqa: E402


def ref_path(p):                                     # as p1h.read
    if os.path.isabs(p):
        p = p.replace("/home/claude/zeneng-pipeline/", "")
    for d in (P1, REF):
        f = os.path.join(d, p)
        if os.path.exists(f):
            return f


def sides(p):
    """both sides, in file-name order, each as (Rec, bars0, file, named lines), built as p1h.read builds them"""
    out = []
    for s, bk in (("set_aside", "bars_set_aside"), ("kept", "bars_kept")):
        f = ref_path(p[s]); r = json.load(open(f))
        R = O.Rec(r, None, None) if ("lead" in r or "key" in r) else O.Rec(r, "C", None)
        bars0 = set()
        for ln in p["lines"]:
            b = ln.get(bk)
            if b:
                bars0 |= set(range(b[0] - 1, b[1]))
        out.append((R, bars0, f))
    return sorted(out, key=lambda x: os.path.basename(x[2]))


def main():
    h = subprocess.run(["git", "-C", REF, "rev-parse", "HEAD"], capture_output=True, text=True).stdout
    if not h.startswith(PIN):
        raise SystemExit(f"REFUSED: {REF} at {h[:8]}, not {PIN}")
    PL = json.load(open(os.path.join(P1, "PLACES.json")))
    tally = {}; alt_n = [0]
    print(f"I6 dry pass (structure only; lv8 at {PIN}; i6_align blob {M.BLOBS['i6_align.py'][:12]})")
    for pid, p in PL.items():
        ss = sides(p)
        infos = [M.side_info(R, b, f) for R, b, f in ss]
        named = sorted((ln["section"], ln["line"] - 1) for ln in p["lines"])
        match = all(i is not None and sorted(l["key"] for l in i["lines"]) == named for i in infos)
        cls, why, outside = M.pair_filter(*infos)
        tally[cls] = tally.get(cls, 0) + 1
        alt = M.pair_filter(*infos, song_wide=False)[0]; alt_n[0] += alt == "counted"
        print(f"pair {pid:>3}: {cls:<10} | {why} | {outside} | place lines = PLACES' named lines on both sides: "
              f"{'yes' if match else 'no'} ({len(named)} named)")
    print("counts:", ", ".join(f"{k} {v}" for k, v in sorted(tally.items())))
    print(f"counted (seam pairs, before the 0.005 tie at the run): {tally.get('counted', 0)} of {len(PL)}")
    print(f"(the place-only filter, not the rule's: {alt_n[0]} of {len(PL)} counted)")


if __name__ == "__main__":
    main()
