"""J4: the 20 real songs for the degradation set (T1), named by a fixed rule and written in the print chain's record form.

The rule (written before any song was looked at): Hooktheory (Sheet Sage's Hooktheory.json.gz, sha256 917b7cd5...e0c), clips tagged MELODY
and HARMONY in 4/4 throughout; songs with 2 or more such clips, by artists with 2 or more such songs; ordered by md5("artist|song|J4");
the first song of each artist until 20 (real20.json). Each clip becomes one section ("Clip 1", "Clip 2", ... in Hooktheory's id order;
Hooktheory gives no section names, words or parts). Lines are cut at rests of a beat or more.

What these records carry: melody (MIDI pitch = 60 + 12 * octave + pitch class, as transcribed), chords a beat
(names), key, 4/4, 12 ticks a quarter. What they do not: words, section names, refrains marked, parts. So of T1's kinds, those that
need words (4: the top note on an unstressed syllable; 7: the title line's returns) or parts (8) cannot be made on them; say so.

Usage: python3 hooktheory_to_record.py <Hooktheory.json.gz> <outdir>   (records stay outside the repository; CC BY-NC-SA 3.0, credit Hooktheory)"""
import sys, os, gzip, json, hashlib, collections

NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]


def _j(x):
    return json.loads(x) if isinstance(x, str) else x


FULL = {(4, 3): "", (3, 4): "m", (3, 3): "dim", (4, 4): "aug", (5, 2): "sus4", (2, 5): "sus2",
        (4, 3, 3): "7", (4, 3, 4): "maj7", (3, 4, 3): "m7", (3, 3, 4): "m7b5", (3, 3, 3): "dim7", (5, 2, 3): "sus47",
        (3, 4, 3, 4): "m7add9", (4, 3, 3, 4): "7add9", (4, 3, 4, 3): "maj7add9", (4, 3, 3, 4, 3): "7add9", (3, 3, 3, 4, 3): "dim7add9",
        (4, 3, 7): "add9", (3, 4, 7): "madd9", (4, 3, 14): "6"}
TRIAD = {(4, 3): "", (3, 4): "m", (3, 3): "dim", (4, 4): "aug", (5, 2): "sus4", (2, 5): "sus2"}


def chord_name(h):
    """the chord's root and its full Hooktheory quality, in names oh_measures.parse_chord and degrade.chord_tones both read right
    (fixed 10 Dec 2026, RUN_OF_RECORD.md in J4_oh_hooktheory: the first version wrote every unlisted set, minor ninths among them, as a
    major triad). A set not listed falls back to its triad (first two intervals), never to a wrong third."""
    root = NAMES[h["root_pitch_class"] % 12]; iv = tuple(h["root_position_intervals"])
    if iv in FULL: return root + FULL[iv]
    return root + TRIAD.get(iv[:2], "")


def pick(d):
    by = collections.defaultdict(list)
    for cid, v in d.items():
        if "MELODY" not in v["tags"] or "HARMONY" not in v["tags"]: continue
        m = _j(v["annotations"]["meters"])
        if len(m) != 1 or m[0]["beats_per_bar"] != 4: continue
        h = v["hooktheory"]; by[(h["artist"], h["song"])].append(cid)
    arts = collections.Counter(a for a, s in by)
    cands = sorted((hashlib.md5(f"{a}|{s}|J4".encode()).hexdigest(), a, s, sorted(c)) for (a, s), c in by.items() if len(c) >= 2 and arts[a] >= 2)
    seen, out = set(), []
    for _, a, s, c in cands:
        if a in seen: continue
        seen.add(a); out.append(dict(artist=a, song=s, clips=c))
        if len(out) == 20: break
    return out


def record(d, p):
    notes, chords, form, keys = [], {}, [], []
    t0 = 0
    for k, cid in enumerate(p["clips"], 1):
        a = d[cid]["annotations"]; sec = f"Clip {k}"; nb = int(a["num_beats"]); bars = -(-nb // 4)
        key = _j(a["keys"])[0]; ton = key["tonic_pitch_class"]; keys.append(dict(section=sec, tonic_pc=ton, intervals=key["scale_degree_intervals"]))
        mel = sorted(_j(a["melody"]), key=lambda n: n["onset"]); line = 0; last_end = None
        for n in mel:
            if last_end is not None and n["onset"] - last_end >= 1: line += 1
            notes.append(dict(on=int(round((t0 + n["onset"]) * 12)), dur=int(round((n["offset"] - n["onset"]) * 12)), midi=60 + 12 * n["octave"] + n["pitch_class"],
                              sec=sec, line=line)); last_end = n["offset"]
        per_bar = []; H = _j(a["harmony"])
        for b in range(bars):                                    # the chord sounding at each of the bar's four beats (fixed 10 Dec 2026)
            bt = []
            for q in range(4):
                hs = [h for h in H if h["onset"] <= 4 * b + q < h["offset"]]
                bt.append(chord_name(hs[0]) if hs else "N.C.")
            if len(set(bt)) == 1: per_bar.append(bt[0])
            elif bt[0] == bt[1] and bt[2] == bt[3]: per_bar.append(f"{bt[0]} {bt[2]}")
            else: per_bar.append(" ".join(bt))
        chords[sec] = per_bar; form.append([sec, "section", bars]); t0 += bars * 4
    return dict(title=f"{p['artist']} / {p['song']}", source="Hooktheory (CC BY-NC-SA 3.0) via Sheet Sage", clips=p["clips"], metre="4/4", bar=48, beats=[0, 12, 24, 36],
                form=form, chords=chords, keys=keys, key=dict(tonic_midi=60 + keys[0]["tonic_pc"]), melody=dict(notes=notes), parts={})


if __name__ == "__main__":
    d = json.load(gzip.open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    P = pick(d); json.dump(P, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "real20.json"), "w"), indent=1)
    for i, p in enumerate(P, 1):
        r = record(d, p); f = os.path.join(out, f"real{i:02d}.song.json"); json.dump(r, open(f, "w"))
        print(f, r["title"], len(r["melody"]["notes"]), "notes", len(r["form"]), "sections")
