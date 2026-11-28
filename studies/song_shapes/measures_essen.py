"""Song shapes test 3 (PREDICTION_essen.md), the notes side. Reads the German-language Essen collections inside music21,
reads each song's phrases (one ABC body line = one phrase, as in the Essen encodings), groups songs by title, picks one melody
per title, and writes essen_shapes.json with archedness and the controls. It never counts how many collections a title is in.
python3 -I measures_essen.py"""
import os, re, json, glob, hashlib, math, collections
import numpy as np
import music21
HERE = os.path.dirname(os.path.abspath(__file__))
CORPUS = os.path.join(os.path.dirname(music21.__file__), "corpus", "essenFolksong")
GERMAN = ["altdeu10", "altdeu20", "ballad10", "ballad20", "ballad30", "ballad40", "ballad50", "ballad60", "ballad70", "ballad80", "boehme10", "boehme20",
          "dva0", "erk5", "erk10", "erk20", "erk30", "fink0", "folkHaydn", "kinder0", "lot", "lux", "variant0", "zuccal0"]
FIFTHS = {"C": 0, "G": 1, "D": 2, "A": 3, "E": 4, "B": 5, "F#": 6, "F": -1, "Bb": -2, "Eb": -3, "Es": -3, "Ab": -4, "Db": -5, "Gb": -6,
          "Am": 0, "Em": 1, "Bm": 2, "Dm": -1, "Gm": -2, "Cm": -3, "Fm": -4}
SHARPS = "FCGDAEB"; BASE = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
NOTE = re.compile(r"(\^\^|__|\^|_|=)?([A-Ga-g])([,']*)")

def md5i(s): return int(hashlib.md5(s.encode()).hexdigest(), 16)
def collection_of(stem): return re.sub(r"\d+$", "", stem)
def title_key(t): return re.sub(r"[^a-z]", "", re.sub(r"\([^)]*\)", "", t.lower()))

def keysig(k):
    n = FIFTHS.get(k.strip(), 0); acc = {}
    if n > 0:
        for L in SHARPS[:n]: acc[L] = 1
    elif n < 0:
        for L in SHARPS[::-1][:-n]: acc[L] = -1
    return acc

def phrase_pitches(line, ks):
    out, bar, i, n, tied = [], {}, 0, len(line), False
    while i < n:
        ch = line[i]
        if ch == "|": bar = {}; i += 1; continue
        if ch == "-": tied = True; i += 1; continue
        if ch == '"':
            j = line.find('"', i + 1); i = (j + 1) if j > 0 else n; continue
        m = NOTE.match(line, i)
        if m:
            acc, L, octs = m.groups(); up = L.upper(); key = (up, L.islower(), octs)
            if acc: a = {"^": 1, "^^": 2, "_": -1, "__": -2, "=": 0}[acc]; bar[key] = a
            else: a = bar.get(key, ks.get(up, 0))
            p = 60 + BASE[up] + a + (12 if L.islower() else 0) + 12 * octs.count("'") - 12 * octs.count(",")
            if not (tied and out and out[-1] == p): out.append(p)
            tied = False; i = m.end(); continue
        if ch == "z": tied = False
        i += 1
    return out

def tunes(path):
    text = open(path, encoding="latin-1").read(); cur = None
    for line in text.splitlines():
        if re.match(r"^\s*X\s*:", line):
            if cur: yield cur
            cur = dict(x=line.split(":", 1)[1].strip(), T=[], M="", K="", body=[])
        elif cur is None: continue
        elif re.match(r"^\s*T\s*:", line): cur["T"].append(line.split(":", 1)[1].strip())
        elif re.match(r"^\s*M\s*:", line): cur["M"] = line.split(":", 1)[1].strip()
        elif re.match(r"^\s*K\s*:", line): cur["K"] = line.split(":", 1)[1].strip()
        elif re.match(r"^\s*[A-Za-z]\s*:", line) or line.strip().startswith("%"): continue
        elif line.strip(): cur["body"].append(line)
    if cur: yield cur

def arch(q):
    x = np.interp(np.linspace(0, len(q) - 1, 50), np.arange(len(q)), np.array(q, float)); k = np.arange(50)
    return -float(np.sum(x * np.cos(np.pi * (k + 0.5) * 2 / 50))) / 50

def repetition_share(p):
    iv = list(np.diff(p)); g = [tuple(iv[i:i + 4]) for i in range(len(iv) - 3)]; seen = set(); rep = 0
    for x in g:
        rep += x in seen; seen.add(x)
    return rep / max(len(g), 1)

def main():
    songs = []
    for stem in GERMAN:
        for t in tunes(os.path.join(CORPUS, stem + ".abc")):
            if not t["T"] or t["M"] in ("", "none"): continue
            ks = keysig(t["K"]); phrases = [phrase_pitches(l, ks) for l in t["body"]]; phrases = [q for q in phrases if q]
            allp = [p for q in phrases for p in q]
            if len(allp) < 16 or len(phrases) < 2: continue
            tk = title_key(t["T"][0])
            if len(tk) < 4: continue
            songs.append(dict(uid=stem + ":" + t["x"], collection=collection_of(stem), title=t["T"][0], tkey=tk, metre=t["M"],
                              n=len(allp), ln_notes=math.log(len(allp)), arched=float(np.mean([arch(q) for q in phrases if len(q) >= 3])),
                              repetition=repetition_share(allp), n_phrases=len(phrases)))
    groups = collections.defaultdict(list)
    for s in songs: groups[s["tkey"]].append(s)
    reps = {k: min(v, key=lambda s: md5i(s["uid"])) for k, v in groups.items()}
    out = {k: dict(r, half=md5i(k) % 2) for k, r in reps.items()}
    json.dump(dict(n_songs=len(songs), n_titles=len(out), shapes=out), open(os.path.join(HERE, "essen_shapes.json"), "w"))
    print("songs", len(songs), "titles", len(out), "half 0", sum(1 for r in out.values() if r["half"] == 0), "half 1", sum(1 for r in out.values() if r["half"] == 1))

if __name__ == "__main__":
    main()
