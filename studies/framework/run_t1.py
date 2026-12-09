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
        es = D.run(path, os.path.join(tmp, name), name, key, turns)
        write_gz(es, tmp, os.path.join(OUT, name))
        src = os.path.relpath(path, REPO) if path.startswith(REPO) else "luthier-v8-stage1:" + os.path.relpath(path, lv8)
        for e in es: e.update(source=src, outside_mark=mark, in_repo=True)
        manifest += es
    for i in range(1, 21):
        p = os.path.join(realdir, f"real{i:02d}.song.json"); r = json.load(open(p)); name = f"real{i:02d}"
        es = D.run(p, os.path.join(realout, name), name)
        for e in es:
            e.update(source=f"Hooktheory: {r['title']}", outside_mark=None, in_repo=False)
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
