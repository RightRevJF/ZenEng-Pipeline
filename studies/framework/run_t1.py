"""run_t1.py: T1's degradation set, written whole: every kind at both strengths on our seven songs and judging research's 20 real songs,
with the manifest (studies/framework/degraded/MANIFEST.json and MANIFEST.md).

    python3 run_t1.py <worktree of luthier-v8-stage1> <dir of the 20 Hooktheory records> <outdir for their damage, outside the repo>

Our songs' damaged records are written here, compact and gzipped (studies/framework/degraded/<song>/<song>__<kind>_s<n>.json.gz; read
with json.load(gzip.open(f))). The corpus ones are written outside the repository (Hooktheory is CC BY-NC-SA 3.0): make the 20 records
with judging research's hooktheory_to_record.py, then run this. Every copy is seeded from md5(song|kind|strength), so a rerun writes the
same bytes."""
import sys, os, json, gzip, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import degrade as D

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(HERE, "degraded")


def ours(lv8):
    """our seven: the six rated records and the Gardener original (name, path, key, turns, mark)"""
    return [("song52", os.path.join(REPO, "studies/production/rated_records/song52_the_room_next_door.record.json"), None, None, "nines (exact figure not on record)"),
            ("song54", os.path.join(REPO, "studies/production/rated_records/song54_the_man_mama_prayed_id_be.record.json"), None, None, "nines (exact figure not on record)"),
            ("song55", os.path.join(REPO, "studies/production/rated_records/song55_your_yard_man.record.json"), None, None, "nines (exact figure not on record)"),
            ("song70", os.path.join(REPO, "songs/p80/lyric70.run.song.json"), None, None, "6.6"),
            ("song76", os.path.join(REPO, "songs/p86/lyric76.run.song.json"), None, None, "6.4"),
            ("gardener_V3", os.path.join(lv8, "studies/production/song32/fourteenth_reading.song.json"), "Dm", {55: "D"}, "5.5"),
            ("gardener_original", os.path.join(lv8, "studies/framework/gardener_original.song.json"), "Dm", {55: "D"}, "no outside mark (ranked by construction)")]


KNOWN_KINDS = ("k3_refrain_low", "k4_top_unstressed", "k11_refrain_under")
DESIGNS = {"song70": "songs/p80/design.json", "song76": "songs/p86/design.json",
           "gardener_V3": "songs/p32/design.json", "gardener_original": "songs/p32/design.json"}


def _notes(R):
    return R["lead"] if "lead" in R else R["melody"]["notes"]


def known(song, kind, orig, dam):
    """the maintainer's column (15:25): a k3 or k4 pair is "known" only where the song's design declares what the copy damages.
    k3: the design gives a refrain a higher cap than the verse before it (the lift), and the copy lowers that refrain.
    k4: the design's summit is in a verse, and the copy moves the summit's note.
    k11 (the maintainer, 15:55): the refrain the copy lowers holds the design's summit. Returns (mark, why)."""
    if kind not in KNOWN_KINDS: return None, ""
    if song not in DESIGNS: return "no", "no design on record"
    if dam is None: return "no", "no copy"
    G = json.load(open(os.path.join(REPO, DESIGNS[song]))); A, B = _notes(orig), _notes(dam)
    moved = {A[i]["sec"] for i in range(len(A)) if A[i]["midi"] != B[i]["midi"]}
    if kind == "k3_refrain_low":
        lifted, verse = [], None
        for f in G["form"]:
            cap = (f.get("range") or {}).get("cap", {}).get("midi")
            if f["kind"] == "verse": verse = (f["section"], cap)
            elif f["kind"] in ("refrain", "chorus") and verse and cap and verse[1] and cap > verse[1]: lifted.append(f["section"])
        hit = [x for x in lifted if x in moved]
        if hit: return "yes", f"the design lifts {', '.join(hit)} above the verse before (cap over cap), and the copy lowers it"
        return "no", ("the design declares no lift" if not lifted else f"the design lifts {', '.join(lifted)}, which the copy does not lower")
    sm = G.get("summit") or {}; sec = sm.get("section", ""); pitch = (sm.get("pitch") or {}).get("midi")
    kind_of = {f["section"]: f["kind"] for f in G["form"]}
    if not sm: return "no", "the design declares no summit"
    if kind == "k11_refrain_under":                       # the maintainer, 15:55: known where the lowered refrain holds the summit
        if sec in moved: return "yes", f"the lowered refrain, {sec}, holds the design's summit ({sm.get('word')})"
        return "no", f"the design's summit is in {sec}, which the copy does not lower"
    if kind_of.get(sec) != "verse": return "no", f"the design's summit is in {sec}, which k4 (verses only) does not touch"
    hit = [i for i in range(len(A)) if A[i]["sec"] == sec and A[i]["midi"] == pitch and B[i]["midi"] != pitch]
    if hit: return "yes", f"the design's summit ({sm.get('word')}, {sec}) is moved off its syllable"
    return "no", f"the design's summit ({sm.get('word')}, {sec}) is not moved by this strength"


def write_gz(entries, srcdir, dstdir):
    os.makedirs(dstdir, exist_ok=True)
    for m in entries:
        if not m["file"]: continue
        d = json.load(open(m["file"])); g = os.path.join(dstdir, os.path.basename(m["file"]) + ".gz")
        with gzip.GzipFile(g, "wb", mtime=0) as f: f.write(json.dumps(d, separators=(",", ":"), sort_keys=True).encode())
        os.remove(m["file"]); m["file"] = os.path.relpath(g, REPO)


def main(lv8, realdir, realout):
    tmp = os.path.join(realout, "_ours_tmp"); manifest = []
    for name, path, key, turns, mark in ours(lv8):
        es = D.run(path, os.path.join(tmp, name), name, key, turns); R0 = json.load(open(path))
        for e in es: e["known"], e["known_why"] = known(name, e["kind"], R0, json.load(open(e["file"])) if e["file"] else None)
        write_gz(es, tmp, os.path.join(OUT, name))
        src = os.path.relpath(path, REPO) if path.startswith(REPO) else "luthier-v8-stage1:" + os.path.relpath(path, lv8)
        for e in es: e.update(source=src, outside_mark=mark, in_repo=True)
        manifest += es
    for i in range(1, 21):
        p = os.path.join(realdir, f"real{i:02d}.song.json"); r = json.load(open(p)); name = f"real{i:02d}"
        es = D.run(p, os.path.join(realout, name), name)
        for e in es:
            e.update(source=f"Hooktheory: {r['title']}", outside_mark=None, in_repo=False)
            e["known"], e["known_why"] = known(name, e["kind"], None, None) if e["kind"] in KNOWN_KINDS else (None, "")
            if e["file"]: e["file"] = "outside the repo: " + os.path.relpath(e["file"], realout)
        manifest += es
    os.makedirs(OUT, exist_ok=True)
    json.dump(manifest, open(os.path.join(OUT, "MANIFEST.json"), "w"), indent=1)
    md(manifest)
    return manifest


def md(M):
    songs = list(dict.fromkeys(m["song"] for m in M)); kinds = D.KIND_NAMES
    sym = {"yes": "✓", "partly": "◐", "no": "✗"}
    L = ["# T1: the degradation set (manifest)", "",
         "Made by `studies/framework/degrade.py` (the kinds and strengths are in its docstring) through `run_t1.py`. Each pair, a song and "
         "its damaged copy, is a known answer: a judge that knows the music works must put the song above its damage. "
         "✓ made cleanly · ◐ made, with something left undone or a stated fallback (see the notes) · ✗ not made (no file). Two marks a cell: strength 1, strength 2.",
         "", "Our songs' copies are in `studies/framework/degraded/<song>/` (gzipped JSON, `json.load(gzip.open(f))`). The 20 real songs' copies stay outside "
         "the repository: rebuild them with judging research's `hooktheory_to_record.py` and `run_t1.py`; the seeds make the same bytes.", "",
         "| song | " + " | ".join(k.split("_", 1)[0] for k in kinds) + " |", "|" + "---|" * (len(kinds) + 1)]
    by = {(m["song"], m["kind"], m["strength"]): m for m in M}
    for s in songs:
        L.append(f"| {s} | " + " | ".join(sym[by[(s, k, 1)]["clean"]] + sym[by[(s, k, 2)]["clean"]] for k in kinds) + " |")
    L += ["", "Kinds: " + "; ".join(f"{k.split('_', 1)[0]} {k.split('_', 1)[1].replace('_', ' ')}" for k in kinds) + ".", ""]
    tot = collections.Counter(m["clean"] for m in M)
    L.append(f"**Copies:** {tot['yes']} clean, {tot['partly']} partly, {tot['no']} not made, of {len(M)}.")
    L += ["", "## Made, by kind: our records and Hooktheory's apart", "",
          "Counted apart because Hooktheory's clips carry no words, stresses or parts, so the kinds that need them cannot be made there "
          "(the maintainer, 15:25, point 5). A judge's pass rate on these pairs should be reported apart the same way.", "",
          "| kind | ours: clean | ours: partly | ours: not made | Hooktheory: clean | Hooktheory: partly | Hooktheory: not made |", "|---|---|---|---|---|---|---|"]
    for k in kinds:
        row = []
        for grp in (True, False):
            c = collections.Counter(m["clean"] for m in M if m["kind"] == k and m["in_repo"] == grp)
            row += [str(c["yes"]), str(c["partly"]), str(c["no"])]
        L.append(f"| {k} | " + " | ".join(row) + " |")
    L += ["", "## Known only by design (k3, k4 and k11)", "",
          "A k3, k4 or k11 pair is marked known only where the song's design declares the lift (a refrain's cap above the verse before it) "
          "or the summit, and the copy damages that very thing (k11: the lowered refrain holds the summit; the maintainer, 15:55). "
          "Elsewhere the pair is still a damage, but not a known answer by design.", "",
          "| song | kind | s | known | why |", "|---|---|---|---|---|"]
    for m in M:
        if m.get("known") and m["in_repo"]: L.append(f"| {m['song']} | {m['kind']} | {m['strength']} | {m['known']} | {m['known_why']} |")
    L.append("")
    L.append("The 20 Hooktheory songs have no design: none of their k3, k4 or k11 pairs is known by design.")
    L += ["", "## Not made, or made partly: why", ""]
    for m in M:
        if m["clean"] != "yes":
            L.append(f"- **{m['song']} {m['kind']} s{m['strength']}** ({m['clean']}): " + "; ".join(m["notes"]))
    L += ["", "## Every copy", "", "| song | kind | s | clean | file | notes |", "|---|---|---|---|---|---|"]
    for m in M:
        L.append(f"| {m['song']} | {m['kind']} | {m['strength']} | {m['clean']} | {m['file'] or '—'} | {'; '.join(m['notes'])} |")
    open(os.path.join(OUT, "MANIFEST.md"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:4])
