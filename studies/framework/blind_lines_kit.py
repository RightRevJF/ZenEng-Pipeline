"""S2's blind test, as a kit any window can answer: the lines where the original "I Took Him for the Gardener"
(studies/framework/gardener_original.song.json; its line starts serve both records, which share form and words) and its automatic V3 (studies/production/song32/fourteenth_reading.song.json) differ,
each pair shown as X and Y in an order shuffled in code. Writes studies/framework/BLIND_LINES.md (the pairs, no labels). The key (which
of X and Y is the original) is written OUTSIDE the repository, to the path given, and only its sha256 goes in BLIND_LINES.md, so the
answers can be checked against it after they are posted. Usage: python3 blind_lines_kit.py <original.json> <v3.json> <key_out.json>"""
import json, random, hashlib, sys
O, V, KEY = sys.argv[1:4]
o, v = json.load(open(O)), json.load(open(V))
NM = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
def nm(p): return NM[p % 12] + str(p // 12 - 1)
def lines(r):
    out = {}
    for n in r["melody"]["notes"]: out.setdefault((n["sec"], n["line"]), []).append(n)
    return {k: sorted(v_, key=lambda n: n["on"]) for k, v_ in out.items()}
def chord_at(r, t):
    b, acc = r["bar"], 0
    for sec, kind, nb in r["form"]:
        if t < acc + nb * b: return r["chords"][sec][(t - acc) // b]
        acc += nb * b
    return "?"
lo, lv = lines(o), lines(v)
def sig(ns, r, k): st = o["line_starts"][k[0]][k[1]]; return [(n["on"] - st, n["dur"], n["midi"]) for n in ns]
diff = [k for k in lo if k in lv and sig(lo[k], o, k) != sig(lv[k], v, k)]
order = {s: i for i, (s, _, _) in enumerate(o["form"])}
diff.sort(key=lambda k: (order[k[0]], k[1]))
DESIGNED = {("Refrain 1", 0), ("Refrain 2", 0), ("Refrain 3", 0), ("Refrain 3", 1), ("Refrain 3", 2), ("Refrain 3", 4), ("The Name", 3),
            ("Verse 1", 0), ("Verse 2", 0), ("Verse 3", 0), ("Verse 4", 0), ("Verse 4", 1), ("Verse 4", 2), ("Verse 4", 3)}   # melody_p32.DESIGNED
rng = random.Random(20261209)
pairs, key = [], []
for k in diff:
    a, b = ("orig", lo[k], o), ("v3", lv[k], v)
    x, y = (a, b) if rng.random() < 0.5 else (b, a)
    key.append({"sec": k[0], "line": k[1] + 1, "X": x[0], "Y": y[0]})
    pairs.append((k, x, y))
def show(ns, r, k):
    st = o["line_starts"][k[0]][k[1]]; E = r["bar"] // 6
    return " ".join(f"{n['text']}{'*' if n['stress'] else ''}:{nm(n['midi'])}@{(n['on']-st)//E}/{n['dur']//E}[{chord_at(r, n['on'])}]" for n in ns)
kj = json.dumps(key, indent=1); json.dump(key, open(KEY, "w"), indent=1)
md = ["# The blind lines: the original Gardener against its automatic V3 (S2)", "",
      f"{len(pairs)} lines differ. Each is shown as X and Y, in an order shuffled in code (seed 20261209). For each note: the syllable "
      "(* stressed), its pitch, its onset in the line and its length in eighths, and the chord under it. The key is held outside the "
      f"repository; its sha256 is `{hashlib.sha256(kj.encode()).hexdigest()}`. Answer each pair X or Y with the rule you chose by, "
      "say whether you recognised either side, then post; the key is published after.", "",
      "**Who should answer.** The songwriting session is not blind. It wrote V4, which kept the original's designed lines, and on 9 Dec it "
      "saw the maintainer's transcription script (`gardener_original_record.py`), which lists the original's notes bar by bar. A window "
      "that has read neither file, nor `song32_notes.json`, `HOW_SONG_32_WAS_MADE.md`, V4's files or either song's printed pages, should answer.", ""]
for i, (k, x, y) in enumerate(pairs, 1):
    words = " ".join(n["text"] for n in x[1])
    tag = " (a line the original designed note by note)" if k in DESIGNED else " (a line the original's search filled)"
    md += [f"## {i}. {k[0]}, line {k[1] + 1}{tag}: \"{words}\"", "", f"- **X:** {show(x[1], x[2], k)}", f"- **Y:** {show(y[1], y[2], k)}", ""]
open("studies/framework/BLIND_LINES.md", "w").write("\n".join(md))
print(len(pairs), "pairs; key written outside the repository; sha256", hashlib.sha256(kj.encode()).hexdigest()[:16])
