"""run_cocopops.py: T1's kinds on CoCoPops songs, a test with words away from home (maintainer, 10 Dec 02:40: k5 and k10 first,
then k6, k7, k13). CoCoPops is CC BY-NC 4.0: the records and copies are written outside the repository; only a count goes in.

    python3 run_cocopops.py <CoCoPops/Billboard/Data> <outdir outside the repo> [--all]

The sample: CoCoPops' 100 rated songs (*.varms.hum, the ones J6 reads), each converted by cocopops_to_record.py; a song is refused
when the metre changes, the metre is one degrade.py does not handle, it has no sung notes or no key (each refusal listed). With --all,
the unrated .hum files too. Each song gets k5, k10, k6, k7 and k13 at T1's two strengths, seeded as T1 (md5 of song|kind|strength),
with the song's key and its key turns. Writes <outdir>/records/*.song.json, <outdir>/damaged/<song>/*.json, <outdir>/MANIFEST.json,
and in the repo studies/framework/degraded/COCOPOPS_COUNT.md (counts only)."""
import sys, os, glob, json, argparse, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import degrade as D, cocopops_to_record as C
HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = ["k5_even_rhythm", "k10_keyword_passing", "k6_random_pitch", "k7_title_returns", "k13_return_removed"]


def main(src, out, every=False):
    fs = sorted(glob.glob(os.path.join(src, "*.varms.hum")))
    if every: fs += sorted(f for f in glob.glob(os.path.join(src, "*.hum")) if not f.endswith(".varms.hum"))
    os.makedirs(os.path.join(out, "records"), exist_ok=True); man, refused, recs = [], [], []
    for f in fs:
        name = "cc_" + os.path.basename(f).split(".")[0]
        try: R = C.convert(f)
        except Exception as e: refused.append(dict(file=os.path.basename(f), why=str(e)[:100])); continue
        p = os.path.join(out, "records", name + ".song.json"); json.dump(R, open(p, "w")); recs.append(name)
        es = D.run(p, os.path.join(out, "damaged", name), name, R["key"]["key"], R["key"]["turns"], kinds=KINDS)
        for e in es: e.update(source=os.path.basename(f), rated=f.endswith(".varms.hum"))
        man += es
    json.dump(dict(copies=man, refused=refused, songs=recs), open(os.path.join(out, "MANIFEST.json"), "w"), indent=1)
    c = collections.Counter((m["kind"], m["strength"], m["clean"]) for m in man)
    L = ["# CoCoPops copies (counts only; the records and copies stay outside the repository, CC BY-NC 4.0)", "",
         f"Made by `run_cocopops.py` from `cocopops_to_record.py`. {len(recs)} songs converted of {len(recs) + len(refused)} read "
         f"({len(refused)} refused).", "", "| kind | s | clean | partly | not made |", "|---|---|---|---|---|"]
    for k in KINDS:
        for s in (1, 2): L.append(f"| {k} | {s} | {c[(k, s, 'yes')]} | {c[(k, s, 'partly')]} | {c[(k, s, 'no')]} |")
    why = collections.Counter(x["why"].split("(")[0].strip() for x in refused)
    L += ["", "Refusals: " + "; ".join(f"{w} ({k})" for w, k in why.most_common()) + ".", "",
          "Why copies were not made, by kind (the most common notes):", ""]
    for k in KINDS:
        nn = collections.Counter("; ".join(m["notes"])[:90] for m in man if m["kind"] == k and m["clean"] == "no")
        if nn: L.append(f"- {k}: " + " · ".join(f"{t} ({n})" for t, n in nn.most_common(3)))
    open(os.path.join(HERE, "degraded", "COCOPOPS_COUNT.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("--all", action="store_true")
    a = ap.parse_args(); main(a.src, a.out, a.all)
