"""export_engine.py: P1 records from the 4/4 engine's runs (songs 39 and 51 and their kind: melody_*.py with a run pickle holding 'all',
'form' and 'chords2'). A build is taken from the run's 'all' by fingerprint, or from a pick file (a hand-edited pick of record).

    python3 export_engine.py <scratch dir> <module name> <run.pkl> <label> <tonic midi> <side:source:why> [...]
      source is a 12-character fingerprint (from run.pkl's 'all') or a path to a pick pickle (its 'pick')

Every path is in a scratch copy of the song's folder; nothing is read from or written to the song's own folder but the copy."""
import sys, os, io, json, pickle, contextlib, importlib

def main(a):
    d, mod, runp, label, tonic = a[0], a[1], a[2], a[3], int(a[4]); want = [x.split(":", 2) for x in a[5:]]
    sys.argv = ["x", "1", "main"]; sys.path[:0] = [d]
    with contextlib.redirect_stdout(io.StringIO()): P = importlib.import_module(mod)
    D = pickle.load(open(runp, "rb")); allb = {b["fp"]: b for b in D["all"]}
    form = D["form"]; B = 48
    per_bar = ([D["chords2"][2 * j] if D["chords2"][2 * j] == D["chords2"][2 * j + 1] else D["chords2"][2 * j] + " " + D["chords2"][2 * j + 1] for j in range(len(D["chords2"]) // 2)]
               if "chords2" in D else list(D["chords"]))      # chords2: two to a bar; chords: one to a bar
    chords = {}; k = 0
    for f in form:
        name, nb = f[0], f[-1] if isinstance(f[-1], int) else f[1]
        chords[name] = per_bar[k:k + nb]; k += nb
    def kind(n):
        n = n.lower(); return "chorus" if "chorus" in n else ("verse" if "verse" in n else ("bridge" if "bridge" in n else "other"))
    out = os.path.dirname(os.path.abspath(__file__))
    for side, src, why in want:
        if len(src) == 12 and src in allb:
            notes = [dict(on=o, dur=du, midi=p, sec=s, line=l, stress=bool(st), syl=sy) for o, du, p, s, l, st, sy in allb[src]["notes"]]; fp = src
        elif os.path.exists(src):
            c = pickle.load(open(src, "rb"))["pick"]; fp = c["fp"] + ("_edited" if c.get("hand_edits") else "")
            notes = [dict(on=n["on"], dur=n["dur"], midi=n["p"], sec=n["sec"], line=n["line"], stress=bool(n["stress"]), syl=n["syl"]) for n in c["notes"]]
        else: raise SystemExit(f"{src}: not in the run's builds and not a pick file")
        for n in notes:
            sec, i = n["line"].rsplit(":", 1); n["line"] = int(i); sy = n.pop("syl")
            n["text"] = P.LINES[sec][int(i)][sy][0] if sy is not None and sy < len(P.LINES[sec][int(i)]) else ""
        rec = dict(title=label, side=side, why=why, fp=fp, metre="4/4", bar=B, key={"tonic_midi": tonic},
                   form=[[f[0], kind(f[0]), f[-1] if isinstance(f[-1], int) else f[1]] for f in form], chords=chords,
                   melody=dict(notes=sorted(notes, key=lambda n: (n["on"], n["midi"]))), source=dict(run=os.path.basename(runp), order=D["order_fp"], survivors=D["survivors"]))
        f = os.path.join(out, f"{label}_{side}_{fp}.song.json"); json.dump(rec, open(f, "w"), indent=0); print("wrote", f, len(notes), "notes")

if __name__ == "__main__":
    main(sys.argv[1:])
