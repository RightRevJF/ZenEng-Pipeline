"""The original "I Took Him for the Gardener" as a record in the print chain's form, so the whole-song readings can read it.
The voice: the fifteen designed lines are taken exactly from songs/p32/song32_notes.json; the eighteen searched lines are transcribed by the
maintainer from the original's printed lead sheet (soprano edition), bar by bar, and checked where the two overlap. The words, form and chords
are the song's (taken from V4's record). No parts: the original's parts are not in the repository as notes.
Writes studies/framework/gardener_original.song.json."""
import json, collections
D4,E4,F4,Fs4,G4,A4,Bb4,B4,C5,Cs5,D5,E5,Fs5,G5,A5 = 62,64,65,66,67,69,70,71,72,73,74,76,78,79,81
R = None
# bar -> [(pitch or None for a rest, length in eighths)]; a tie is written as one note
BARS = {
 4: [(R,4),(D4,1),(E4,1)],
 5: [(F4,3),(A4,1),(R,1),(G4,1)], 6: [(Bb4,2),(A4,1),(F4,1),(F4,1),(R,1)], 7: [(G4,2),(R,1),(G4,1),(G4,1),(E4,1)], 8: [(A4,1),(A4,2),(A4,1),(R,1),(A4,1)],
 9: [(F4,1),(G4,1),(A4,1),(D4,1),(F4,1),(G4,1)], 10: [(A4,3),(R,1),(G4,1),(F4,1)], 11: [(G4,1),(F4,2),(G4,2),(G4,1)], 12: [(A4,4),(R,1),(F4,1)],
 13: [(A4,2),(G4,1),(A4,2),(C5,1)], 14: [(D5,1),(D5,1),(D5,1),(R,1),(C5,2)], 15: [(Bb4,2),(A4,1),(D5,2),(C5,1)], 16: [(A4,2),(R,1),(A4,2),(R,1)],
 17: [(G4,1),(R,1),(F4,1),(R,1),(G4,1),(A4,1)], 18: [(C5,1),(C5,1),(A4,2),(R,1),(G4,1)], 19: [(A4,2),(C5,1),(D5,2),(A4,1)], 20: [(A4,4),(R,1),(F4,1)],
 21: [(A4,2),(G4,1),(A4,2),(G4,1)], 22: [(Bb4,2),(A4,1),(F4,1),(R,1),(F4,1)], 23: [(F4,2),(F4,1),(G4,2),(G4,1)], 24: [(E4,2),(R,1),(E4,1),(E4,1),(E4,1)],
 25: [(D4,2),(R,1),(F4,1),(F4,1),(F4,1)], 26: [(E4,3),(R,1),(D4,1),(D4,1)], 27: [(D4,3),(A4,2),(G4,1)], 28: [(E4,4),(R,1),(F4,1)],
 29: [(A4,2),(G4,1),(A4,2),(C5,1)], 30: [(D5,1),(D5,1),(D5,1),(R,1),(C5,2)], 31: [(Bb4,2),(A4,1),(D5,2),(C5,1)], 32: [(A4,2),(R,1),(A4,2),(R,1)],
 33: [(G4,1),(R,1),(F4,1),(R,1),(G4,1),(A4,1)], 34: [(C5,1),(C5,1),(A4,2),(R,1),(G4,1)], 35: [(A4,2),(C5,1),(D5,2),(A4,1)], 36: [(A4,5),(R,1)],
 40: [(R,5),(F4,1)],
 41: [(A4,2),(G4,1),(A4,2),(G4,1)], 42: [(Bb4,2),(A4,1),(F4,1),(R,1),(F4,1)], 43: [(G4,2),(G4,1),(G4,1),(F4,2)], 44: [(E4,3),(R,1),(E4,2)],
 45: [(F4,1),(F4,2),(D4,2),(F4,1)], 46: [(F4,1),(R,1),(F4,1),(A4,1),(R,1),(G4,1)], 47: [(G4,2),(G4,1),(F4,1),(G4,2)], 48: [(A4,1),(G4,2),(A4,1),(R,1),(F4,1)],
 49: [(F4,1),(F4,2),(A4,1),(A4,2)], 50: [(G4,2),(F4,1),(G4,1),(R,1),(A4,1)], 51: [(A4,1),(R,1),(A4,1),(D5,2),(C5,1)], 52: [(C5,1),(A4,2),(A4,1),(A4,1),(R,1)],
 53: [(G4,1),(G4,1),(G4,1),(Bb4,1),(A4,2)], 54: [(C5,1),(C5,2),(A4,2),(R,1)],
 67: [(A4,2),(G4,1),(A4,2),(Cs5,1)], 68: [(D5,1),(D5,1),(D5,1),(R,1),(Cs5,2)], 69: [(B4,2),(A4,1),(D5,2),(Cs5,1)], 70: [(A4,2),(R,3),(A4,1)],
 71: [(D5,3),(E5,1),(R,1),(Fs5,1)], 72: [(A5,2),(G5,1),(Fs5,2),(R,1)], 73: [(E5,1),(D5,1),(D5,1),(D5,2),(E5,1)], 74: [(Cs5,4),(R,1),(Fs4,1)],
}
def page_notes():
    out = []
    for b in sorted(BARS):
        t = 0
        for p, d in BARS[b]:
            if p is not None: out.append(((b - 1) * 6 + t, d, p))
            t += d
        assert t == 6, (b, t)
    return out
if __name__ == "__main__":
    v4 = json.load(open("songs/p32/v4/i_took_him_for_the_gardener_v4.song.json")); ex = json.load(open("songs/p32/song32_notes.json"))
    lines = collections.OrderedDict()
    for n in v4["melody"]["notes"]: lines.setdefault((n["sec"], n["line"]), []).append(n)
    exact = {(l["section"], l["line"] - 1): l["notes"] for l in ex["lines"] if l.get("notes")}
    page = page_notes(); used = 0; notes = []; checked = agree = 0
    for key, v in lines.items():
        if key in exact:
            src = [(n["on"], n["dur"] or 5, n["midi"]) for n in exact[key]]; assert len(src) == len(v), (key, len(src), len(v))
            # where the page also carries this line (bars 4 to 54, 67 to 74), compare the two readings
            first = src[0][0]
            if page and used < len(page) and page[used][0] == first:
                seg = page[used:used + len(src)]; checked += len(src); agree += sum(1 for a, b in zip(seg, src) if a == b); used += len(src)
        else:
            src = page[used:used + len(v)]; used += len(v); assert len(src) == len(v), key
        for n, (on, d, p) in zip(v, src): notes.append(dict(n, on=on * 6, dur=d * 6, midi=p))
    print("lines", len(lines), "notes", len(notes), "page notes used", used, "of", len(page), "| checked against the exact lines:", agree, "of", checked)
    rec = {k: v4[k] for k in ("metre", "bar", "beats", "tempo", "dynamics", "form", "chords", "line_starts") if k in v4}
    rec["title"] = "I Took Him for the Gardener (the original; voice only)"; rec["melody"] = dict(notes=notes); rec["parts"] = {}
    rec["source"] = "designed lines from songs/p32/song32_notes.json; searched lines transcribed from the original's printed lead sheet by the maintainer, 9 Dec 2026"
    json.dump(rec, open("studies/framework/gardener_original.song.json", "w"), indent=0)
