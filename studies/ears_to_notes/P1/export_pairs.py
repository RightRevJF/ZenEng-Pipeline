"""export_pairs.py: P1 records from an old melody search's replay (PLAN_ears_to_notes.md). General form of export29.py.

    cd /home/claude/pNN && python3 export_pairs.py <script copy.py> <result.pkl> <song label> <metre> <tonic midi> <side:fp:why> [...]

The script copy is imported (not run) for its BARS and SINGS; the pickle holds every living build of the replay. Each named fp is written
as a print-chain record (12 ticks to a quarter, the run's chords bar by bar) beside this file as <label>_<side>_<fp>.song.json.
A replay that does not reproduce the named fp stops here, naming it."""
import sys, os, pickle, json, importlib.util, collections

def main(a):
    script, pkl, label, metre, tonic = a[0], a[1], a[2], a[3], int(a[4]); want = [x.split(":", 2) for x in a[5:]]
    spec = importlib.util.spec_from_file_location("replay_mod", script); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
    R = pickle.load(open(pkl, "rb")); by = {c["fp"]: c for c in R["alive"]}
    T = 6; bar_ticks = M.BARS[0]["len"] * T
    form, chords = [], collections.OrderedDict()
    for b in M.BARS:
        if not form or form[-1][0] != b["sec"]:
            s = b["sec"]; k = "chorus" if ("Refrain" in s or "Chorus" in s) else ("verse" if "Verse" in s else ("bridge" if "Bridge" in s else ("tag" if "Tag" in s else "instrumental")))
            form.append([s, k, 0])
        form[-1][2] += 1; chords.setdefault(b["sec"], []).append(b["chord"])
    out = os.path.dirname(os.path.abspath(__file__))
    for side, fp, why in want:
        if fp not in by: raise SystemExit(f"the replay did not reproduce {fp} ({len(by)} living, order {R.get('order_fp')})")
        c = by[fp]; notes = []
        for s in M.SINGS:
            for n in c[s]:
                on, d, p, syl, li = n[:5]
                notes.append(dict(on=on * T, dur=d * T, midi=p, sec=s, line=li, text=syl[0], stress=bool(syl[2])))
        rec = dict(title=label, side=side, why=why, fp=fp, composite=c["meas"]["composite"], metre=metre, bar=bar_ticks, key={"tonic_midi": tonic},
                   form=form, chords=dict(chords), melody=dict(notes=sorted(notes, key=lambda n: n["on"])),
                   source=dict(script=os.path.basename(script), living=R["survivors"], made=R["made"], tries=R["tries"], order=R["order_fp"]))
        f = os.path.join(out, f"{label}_{side}_{fp}.song.json"); json.dump(rec, open(f, "w"), indent=0); print("wrote", f)

if __name__ == "__main__":
    main(sys.argv[1:])
