"""The honest count for the Sacred Harp edition-retention bed (RULES.md, this folder).

Reads the extracted CPDL tables (kept outside the repo; CPDL states no terms for its wiki
text) and prints the count in RULES.md section 3's order. Reads no notes and judges no
measure. Refuses to run unless this file and RULES.md are committed, unmodified and pushed.

usage: python3 count.py <dir holding table1.txt table2.txt cpdl_works.txt>
"""
import hashlib, json, math, os, subprocess, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SHA = {  # the extraction of 23 Dec 2026, as fetched; any other file is refused
    "table1.txt": "7391d704e6f6a39541070f73cd0e9a1b38da2ee9d0dabb52576eb291e738beca",
    "table2.txt": "c23099bf918965ea33eb1c365a04d6a5a36be87a70d75fb07a4be41781b2b51e",
    "cpdl_works.txt": "f48c2b3ab2d8d223a419d4a578a87e054d9d9be1c2e7002392e5122377e48f34",
}
EDS = ["Ed2_1850", "Ed3_1859", "Ed4_1869", "1911"]


def guard():
    files = ["count.py", "RULES.md"]
    st = subprocess.run(["git", "status", "--porcelain", "--"] + files, cwd=HERE,
                        capture_output=True, text=True).stdout.strip()
    if st:
        sys.exit("refused: uncommitted changes in " + st)
    subprocess.run(["git", "fetch", "-q", "origin", "judging-research"], cwd=HERE)
    for f in files:
        a = subprocess.run(["git", "log", "-1", "--format=%H", "HEAD", "--", f], cwd=HERE,
                           capture_output=True, text=True).stdout.strip()
        ok = subprocess.run(["git", "merge-base", "--is-ancestor", a, "origin/judging-research"],
                            cwd=HERE).returncode == 0
        if not a or not ok:
            sys.exit("refused: %s not pushed" % f)


def read(d, name):
    p = os.path.join(d, name)
    if hashlib.sha256(open(p, "rb").read()).hexdigest() != SHA[name]:
        sys.exit("refused: %s is not the extraction of record" % name)
    return [l.rstrip("\n").split(";") for l in open(p, encoding="utf-8") if l.strip()]


def pnum(cell):
    return None if cell == "-" else cell


def norm(t):
    return "".join(ch for ch in t.lower() if ch.isalnum())


def power(n, d=0.3, alpha=0.05):
    if n <= 0:
        return 0.0
    se = 0.011 * math.sqrt(9588.0 / n)
    z = d / se - 1.6448536269514722  # one-sided alpha .05 (K = 1)
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def n_for(p, d=0.3):
    n = 1
    while power(n, d) < p:
        n += 1
    return n


def main():
    guard()
    d = sys.argv[1]
    t1, t2, works = read(d, "table1.txt"), read(d, "table2.txt"), read(d, "cpdl_works.txt")
    comp = {r[0]: (r[2], r[3]) for r in t2}
    rows = []
    for r in t1:
        page, title, metre, parts = r[0], r[1], r[2], int(r[3])
        cells = [pnum(c) for c in r[4:9]]
        kind = "anthem/set piece" if metre in ("Anthem", "SetPiece") else "plain tune"
        rows.append(dict(page=page, title=title, metre=metre, parts=parts, kind=kind,
                         eds=dict(zip(EDS, cells[:4])), y1991=cells[4],
                         composer=comp.get(page, ("-", "-"))[0]))
    out = {"n": len(rows)}
    out["by_kind"] = Counter(r["kind"] for r in rows)
    out["by_parts"] = Counter(r["parts"] for r in rows)

    # 2. each revision
    prev = {r["page"]: True for r in rows}  # all present in 1844
    rev = {}
    for e in EDS:
        pres_before = [r for r in rows if prev[r["page"]]]
        kept = [r for r in pres_before if r["eds"][e]]
        moved = [r for r in kept if r["eds"][e] != r["page"]]
        dropped = [r for r in pres_before if not r["eds"][e]]
        returned = [r for r in rows if not prev[r["page"]] and r["eds"][e]]
        rev[e] = dict(present_before=len(pres_before), kept=len(kept), moved=len(moved),
                      dropped=len(dropped), returned=len(returned),
                      dropped_titles=["%s %s" % (r["page"], r["title"]) for r in dropped],
                      moved_titles=["%s %s -> %s" % (r["page"], r["title"], r["eds"][e]) for r in moved],
                      returned_titles=["%s %s" % (r["page"], r["title"]) for r in returned])
        prev = {r["page"]: bool(r["eds"][e]) for r in rows}
    out["revisions"] = rev

    # 3. lasted / did not / returned
    def status(r):
        seq = [bool(r["eds"][e]) for e in EDS]
        if all(seq):
            return "lasted"
        first_gap = seq.index(False)
        if any(seq[first_gap:]):
            return "returned"
        return "did not last"
    for r in rows:
        r["status"] = status(r)
    st = Counter(r["status"] for r in rows)
    out["status"] = st
    out["status_by_kind"] = {k: Counter(r["status"] for r in rows if r["kind"] == k) for k in out["by_kind"]}
    out["status_by_parts"] = {p: Counter(r["status"] for r in rows if r["parts"] == p) for p in out["by_parts"]}
    out["in1991_by_status"] = {s: sum(1 for r in rows if r["status"] == s and r["y1991"]) for s in st}
    out["did_not_last"] = ["%s %s (%s; %s parts; %s; dropped at %s)" % (
        r["page"], r["title"], r["metre"], r["parts"], r["composer"],
        next(e for e in EDS if not r["eds"][e])) for r in rows if r["status"] == "did not last"]
    out["returned_list"] = ["%s %s" % (r["page"], r["title"]) for r in rows if r["status"] == "returned"]

    # 4. internal check: Ed2, Ed3 on the 1844 page
    out["check_ed2_ed3_departures"] = ["%s %s: %s / %s" % (r["page"], r["title"], r["eds"]["Ed2_1850"], r["eds"]["Ed3_1859"])
                                       for r in rows if r["eds"]["Ed2_1850"] != r["page"] or r["eds"]["Ed3_1859"] != r["page"]]

    # 5. notes: CPDL transcriptions by title (exact after normalising; and first word, loose)
    wn = {norm(w[0]): w for w in works}
    wfirst = defaultdict(list)
    for w in works:
        wfirst[norm(w[0].split()[0])].append(w[0])
    notes = {}
    for s in st:
        grp = [r for r in rows if r["status"] == s]
        exact = [r["title"] for r in grp if norm(r["title"]) in wn]
        loose = [r["title"] for r in grp if norm(r["title"]) not in wn and norm(r["title"].split()[0]) in wfirst
                 and r["title"].split()[0].lower() not in ("the",)]
        notes[s] = dict(n=len(grp), cpdl_exact=exact, cpdl_loose_unconfirmed=loose)
    out["notes_cpdl"] = notes

    # 5 (caution). composers with 3 or more pieces; kind; parts; page band
    byc = defaultdict(Counter)
    for r in rows:
        byc[r["composer"]][r["status"]] += 1
    out["by_composer_3plus"] = {c: dict(v) for c, v in sorted(byc.items(), key=lambda x: -sum(x[1].values()))
                                if sum(v.values()) >= 3}
    def band(p):
        n = int("".join(ch for ch in p if ch.isdigit()))
        return "27-99" if n < 100 else "100-162" if n < 163 else "163-224" if n < 225 else "225-262"
    out["by_page_band"] = {b: dict(Counter(r["status"] for r in rows if band(r["page"]) == b))
                           for b in ("27-99", "100-162", "163-224", "225-262")}

    # 6. pairs and power
    dn = [r for r in rows if r["status"] == "did not last"]
    ka = [r for r in rows if r["status"] == "lasted"]
    pair = {}
    for r in dn:
        c_kind = [k for k in ka if k["kind"] == r["kind"] and k["parts"] == r["parts"]]
        c_metre = [k for k in c_kind if k["metre"] == r["metre"]]
        c_comp = [k for k in c_metre if r["composer"] not in ("-", "Anonymous") and k["composer"] == r["composer"]]
        pair[r["page"] + " " + r["title"]] = dict(kind_parts=len(c_kind), metre=len(c_metre), composer=len(c_comp))
    out["pair_candidates"] = pair
    n_pairs = sum(1 for v in pair.values() if v["kind_parts"] > 0)
    out["pairs_possible"] = n_pairs
    out["pairs_with_metre_match"] = sum(1 for v in pair.values() if v["metre"] > 0)
    out["power_at_0.3sd"] = {"N=pairs": n_pairs, "power": round(power(n_pairs), 3),
                             "N_for_0.2": n_for(0.2), "N_for_0.5": n_for(0.5), "N_for_0.8": n_for(0.8)}
    json.dump(out, open(os.path.join(HERE, "count_out.json"), "w"), indent=1, default=dict)
    print(json.dumps(out, indent=1, default=dict))


if __name__ == "__main__":
    main()
