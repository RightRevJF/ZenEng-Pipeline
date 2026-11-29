"""The Luthier Who Could Not Hear (song 76), full production: every document against the record, and the production's own checks."""
import pickle, re, subprocess, collections, os, json, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import harm68 as _h
R = pickle.load(open(f"{H}/out/song_record.pkl", "rb")); RB = pickle.load(open(f"{H}/out/readback.pkl", "rb")); RS = pickle.load(open(f"{H}/out/readback_score.pkl", "rb"))
SRC = json.load(open(f"{H}/../again_own/lyric76.again_own.song.json"))
SB = open(f"{H}/songbook.md").read(); NV = open(f"{H}/out/nashville.html").read()
FT = "The Luthier Who Could Not Hear (full production)"
def pdf(n): return subprocess.run(["pdftotext", f"{H}/out/{FT} - {n}.pdf", "-"], capture_output=True, text=True).stdout
LY, PT, SC = pdf("lead sheet").replace("’", "'"), pdf("parts"), pdf("full score")
DX = subprocess.run(["pandoc", f"{H}/out/{FT} - songbook.docx", "-t", "plain"], capture_output=True, text=True).stdout
C = []
def chk(name, ok): C.append((name, bool(ok)))
lead = R["lead"]; ps = [n["midi"] for n in lead]; B0 = R["B0"]
by = collections.defaultdict(list)
for n in lead: by[(n["sec"], n["line"])].append(n)
def chord_at(t): x = R["bars"][t // 36]; return x["chord"] if t % 36 < 18 else x["chord2"]
sys.argv = ["x"]; import build_p86 as B
for nm_, txt in (("songbook", SB), ("lead sheet", LY), ("parts", PT), ("full score", SC), ("chart", NV), ("songbook (Word)", DX)): chk(f"credit line on the {nm_}", "Words and music: Jason Bryant" in txt)
chk("readback: voice (lead sheet)", RB["voice"][0]); chk("readback: voice (full score)", RS["voice"][0])
for k, v in RB["parts"].items(): chk(f"readback: {k} (parts)", v[0])
for k, v in RS["parts"].items(): chk(f"readback: {k} (full score)", v[0])
# the melody is the engine's record, moved and lifted as logged
src = sorted(SRC["melody"]["notes"], key=lambda n: n["on"])
mv = [(n["on"] + B.shift(n["sec"]), n["dur"], n["midi"] + B.LIFT.get(n["sec"], 0)) for n in src]
chk("melody: every note the engine record's, moved and lifted only as logged (hand edits 1 to 3)", sorted(mv) == sorted((n["on"], n["dur"], n["midi"]) for n in lead))
chk("metre: 6/8 throughout, bars of 36 ticks", all(b["meter"] == "6/8" and b["len"] == 36 for b in R["bars"]))
chk("form: intro, six verses, interlude after verse 4, turn after verse 5, outro", [s for s, _ in R["form"]] == ["Intro", "Verse 1", "Verse 2", "Verse 3", "Verse 4", "Interlude", "Verse 5", "Turn", "Verse 6", "Outro"])
chk("voice inside the alto range (F3-D5)", 53 <= min(ps) and max(ps) <= 74)
chk("verses 1-5 in C major, verse 6 in D major", all(p % 12 in B.SCALE_C for n, p in zip(lead, ps) if n["sec"] != "Verse 6") and all(n["midi"] % 12 in B.SCALE_D for n in lead if n["sec"] == "Verse 6"))
# every sung note on a beat or an eighth and longer is a chord tone or the chord's ninth
def ok_note(n):
    c = chord_at(n["on"]); T = B.tones(c); r = B.root(c)
    return n["midi"] % 12 in T or n["midi"] % 12 == (r + 2) % 12 or not (n["on"] % 18 == 0 or n["dur"] >= 12)
bad = [n for n in lead if not ok_note(n)]
chk(f"voice against the chords: notes on a beat or a quarter long are chord tones or ninths ({len(bad)} of {len(lead)} not; at most 8 in 100)", len(bad) <= len(lead) * 0.08)
# the build
def present(part, s): return any(B0[s] * 36 <= e["on"] < (B0[s] + dict(R["form"])[s]) * 36 for e in R["parts"].get(part, []))
chk("verse 1: guitar only under the voice", present("guitar", "Verse 1") and not any(present(p, "Verse 1") for p in ("bass", "piano", "cello", "fiddle")))
chk("verse 2: the bass in", present("bass", "Verse 2") and not present("cello", "Verse 2"))
chk("verse 3: the cello in", present("cello", "Verse 3"))
chk("verse 4: the hush (no guitar, no bass; piano and cello)", not present("guitar", "Verse 4") and not present("bass", "Verse 4") and present("piano", "Verse 4") and present("cello", "Verse 4"))
chk("interlude: the fiddle plays verse 4's last four lines an octave up", sorted(p for e in R["parts"]["fiddle"] if B0["Interlude"] * 36 <= e["on"] < B0["Verse 5"] * 36 for p in e["p"]) == sorted(n["midi"] + 12 for n in lead if n["sec"] == "Verse 4" and n["line"] >= 4 and n["on"] - (B0["Verse 4"] + 8) * 36 + B0["Interlude"] * 36 < B0["Verse 5"] * 36))
chk("verse 5: fiddle answers only in the voice's gaps", all(not any(n["on"] < e["on"] + e["dur"] and e["on"] < n["on"] + n["dur"] for n in lead) for e in R["parts"]["fiddle"] if B0["Verse 5"] * 36 <= e["on"] < B0["Turn"] * 36))
chk("verse 6: everyone plays", all(present(p, "Verse 6") for p in ("guitar", "bass", "piano", "cello", "fiddle")))
def gpat(s): return tuple((e["on"] % 36, len(e["p"]), e["p"][0] - min(x["p"][0] for x in R["parts"]["guitar"] if x["on"] // 36 == e["on"] // 36)) for e in R["parts"]["guitar"] if B0[s] * 36 <= e["on"] < (B0[s] + 1) * 36)
chk("the band's parts change by section (guitar: three patterns; out in verse 4)", len({gpat(s) for s in ("Verse 1", "Verse 2", "Verse 6")}) == 3)
chk("chords: colours in verses 2 to 6 (verse 3's E7, verse 4's major sevenths, verse 6 in D)", any("E7" in (b["chord"], b["chord2"]) for b in R["bars"] if b["sec"] == "Verse 3") and any("maj7" in b["chord"] for b in R["bars"] if b["sec"] == "Verse 4") and all(b["key"] == "D major" for b in R["bars"] if b["sec"] == "Verse 6"))
# harmony
HI = [n for n in lead if n["first"] and n["sec"] == "Verse 6"]
RH = _h.readings(HI, R["harm_hi"]); LOs = [n for n in lead if n["first"] and n["sec"] in ("Verse 5", "Verse 6") and n["line"] >= 4]; RL = _h.readings(LOs, R["harm_lo"])
chk("harmony: no parallel fifths or octaves with the lead (749.9)", RH["parallel fifths or octaves"] == 0 and RL["parallel fifths or octaves"] == 0)
chk("harmony: neither part moves with the lead more than half the time (749.9)", RH["moves with the lead (similar)"] <= 0.5 and RL["moves with the lead (similar)"] <= 0.5)
chk("harmony: high part sings every syllable of verse 6, a third to a sixth above", [n["on"] for n in R["harm_hi"]] == [n["on"] for n in HI] and all(3 <= h["midi"] - n["midi"] <= 9 for h, n in zip(R["harm_hi"], HI)))
# perception (749.21): low intervals
low_bad = 0
for k in ("guitar", "piano"):
    for e in R["parts"][k]:
        ps_ = sorted(e["p"])
        for a, b in zip(ps_, ps_[1:]):
            if (b - a <= 2 and a < 60) or (b - a <= 4 and a < 53): low_bad += 1
chk(f"perception: no second below C4, no third below F3 in the chord parts ({low_bad})", low_bad == 0)
# the songbook
chk("songbook: no engine terms", not re.search(r"\b(engine|judge|survivor|gate|calibrat|fix \d|ZenEng|Luthier \(|Essen|sketch)\b", SB, re.I))
_nm = lambda p: f"{['C','C♯','D','E♭','E','F','F♯','G','G♯','A','B♭','B'][p % 12]}{p // 12 - 1}"
chk("songbook: the range", f"{_nm(min(ps))} to {_nm(max(ps))}" in SB)
chk("songbook: bar count", f"{R['nbars']} bars" in SB)
chk("songbook: every section", all(f"## {s}" in SB for s, _ in R["form"]))
chk("songbook: producer one-sheet and production brief, references checked by search", "Producer one-sheet" in SB and "Production brief" in SB and SB.count("checked by search") == 1)
chk("songbook (Word): the one-sheet and the brief each start a page", SB.count("w:pageBreakBefore") == 2 and "Producer one-sheet" in SB and "Production brief" in SB)
chk("songbook: every lyric line in the lyric sheet", all(l in SB for s in B.LOCK for l in B.LOCK[s]))
chk("chart: every section", all(s.upper() in NV for s, _ in R["form"]))
chk("lead sheet: tempo marked", "Like a story told" in LY)
chk("deliverables: no GarageBand MIDI", not any("GarageBand" in f for f in os.listdir(f"{H}/out")))
for n_, ok in C: print(("PASS " if ok else "FAIL ") + n_)
print(f"{sum(ok for _, ok in C)}/{len(C)} checks pass")
pickle.dump(C, open(f"{H}/out/consistency.pkl", "wb"))
