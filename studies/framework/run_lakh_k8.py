"""run_lakh_k8.py: k8a and k8b copies of a sample of Lakh MIDI files, for the test of PART_MOTION away from home (maintainer,
9 Dec 19:32). Everything is written outside the repository (Lakh is CC BY 4.0; raw corpora stay out); only a count goes in.

    python3 run_lakh_k8.py <dir of Lakh .mid files, searched recursively> <outdir outside the repo> [--n 100]

The sample: every .mid under the directory, sorted by path, ordered by md5(relative path) and taken in that order until n files
convert (midi_to_record.py refuses metres other than 4/4, 3/4, 6/8, a metre change, or no track that could be the voice; each
refusal is listed). Each converted file gets k8a and k8b at T1's two strengths, seeded as T1 (md5 of song|kind|strength).
Writes <outdir>/records/*.song.json, <outdir>/damaged/<song>/*.json, <outdir>/MANIFEST.json (every copy and every refusal)
and, in the repo, studies/framework/degraded/LAKH_K8_COUNT.md (counts only)."""
import sys, os, json, hashlib, argparse, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import degrade as D, midi_to_record as M
HERE = os.path.dirname(os.path.abspath(__file__))

def main(src, out, n):
    fs = sorted(os.path.relpath(os.path.join(d, f), src) for d, _, ff in os.walk(src) for f in ff if f.lower().endswith((".mid", ".midi")))
    fs.sort(key=lambda r: hashlib.md5(r.encode()).hexdigest())
    os.makedirs(os.path.join(out, "records"), exist_ok=True); man, refused, done = [], [], 0
    for r in fs:
        if done >= n: break
        name = "lakh_" + hashlib.md5(r.encode()).hexdigest()[:10]
        try: R = M.convert(os.path.join(src, r), name)
        except Exception as e: refused.append(dict(file=r, why=str(e)[:120])); continue
        p = os.path.join(out, "records", name + ".song.json"); json.dump(R, open(p, "w"))
        es = D.run(p, os.path.join(out, "damaged", name), name, kinds=["k8a_held_chord", "k8b_same_figure"])
        for e in es: e.update(source=r, voice=R["source"]["voice"], sections=R["source"]["sections"])
        man += es; done += 1
    json.dump(dict(copies=man, refused=refused, files_seen=len(refused) + done), open(os.path.join(out, "MANIFEST.json"), "w"), indent=1)
    c = collections.Counter((m["kind"], m["clean"]) for m in man)
    L = ["# Lakh k8 copies (counts only; the files stay outside the repository)", "",
         f"{done} files converted of {done + len(refused)} read ({len(refused)} refused). Copies:", "",
         "| kind | clean | partly | not made |", "|---|---|---|---|"]
    for k in ("k8a_held_chord", "k8b_same_figure"): L.append(f"| {k} | {c[(k, 'yes')]} | {c[(k, 'partly')]} | {c[(k, 'no')]} |")
    L += ["", "Refusals by reason: " + "; ".join(f"{w} ({k})" for w, k in collections.Counter(x["why"].split(":")[0] for x in refused).most_common())]
    open(os.path.join(HERE, "degraded", "LAKH_K8_COUNT.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("--n", type=int, default=100)
    a = ap.parse_args(); main(a.src, a.out, a.n)
