"""Judging research, 2 Jan 2027, 02:17 pass: the v57 draft as a whole, read as a hostile reader, in the maintainer's order of 00:35:
Window 214's text against what was done; lib/luthier/readings_v57.py; studies/v57_invariance.

Runs committed code READ-ONLY from three worktrees: OLD = cf1d4c56~1 (ae6e205d, before any v57 change), PREMEND = 2c71ec93~1
(a6bb4f87: fixes 990 to 993 in, before the 19:12 mends) and NOW = luthier-v8-stage1 at 29ff04a8. Lyrics are copied to a scratch
folder; nothing is written into any repo. The Luthier_v56.docx is copied to scratch for the make scripts.

DECLARED BEFORE THE FORECASTS: while reading, I ran the engine once on lyric 78 and readings_v57.py on its record, and saw that the
notices name lines counted from 0 ("Verse 1:0"). R1 below is therefore SEEN, not forecast. Everything else is forecast unseen.

FORECASTS, committed and pushed before the first run:
 Window 214 against the record of the work
  W1  maintainer.md holds the writer's approval of the nine as "Yes to all" (12:34), and no approval item by item: Window 214's
      "approved, one by one" says more than the record.
  W2  maintainer.md (08:10, 08:20) gives the roads as (a) no listeners, (b) one small trial, (c) (a) now and (b) later, and the
      writer's "I choose c". No road was "change nothing". Window 214's three roads are not the roads he was offered.
  W3  the sentence Window 214 gives as the writer's words, "Don't build anything into the engine until we know it works.", is not
      in coord/ verbatim; the record holds it only as the maintainer's paraphrase ("nothing built into the engine until we know
      it works").
  W4  the make script at its six commits prints 16, 27, 27, 36, 39, 39 places: the history is 16, then 11 more, then 9, then 3.
      Window 214's "the maintainer's sixteen, nine more by the formulas window, and fourteen by judging research and the
      formulas window again" does not match it.
  W5  (see the readings and the trial below) "NO SONG SOUNDS DIFFERENT" and "six lyrics built ... the same" hold for the
      engine as it runs by default, and not for the trial LUTHIER_MELISMA_FOLLOW=1 (749.261), with which the records of lyrics
      68, 70 and 72 were made.
 The trial: fix 990's 19:12 mend writes a source for "818 rhythm" lines into self._src; under melisma_follow, metre_engine.py
 line 983 copies _src into each note's "of", and song_from_lyric.py line 651 gives a line with an "of" its source's melisma places.
  T1  with LUTHIER_MELISMA_FOLLOW=1, over the six lyrics of the invariance test and seeds 1 to 4 (200 builds, K 4): OLD and
      PREMEND give the same record (apart from the new fields) and the same MIDI in every case.
  T2  PREMEND and NOW differ (notes of the record or MIDI) in at least one case, and only in cases whose pick has an
      "818 rhythm" line; where the pick has none, they are the same.
  T3  without the trial, NOW = OLD in all 24 (the invariance test's claim at more seeds), and BLANK = FULL.
 The intake, recorded only
  I1  a room_range given as note names (["Bb3", "D5"]) stops the song: the run fails at the end and writes no record.
  I2  a turns_at given as a bare number (5) stops the song the same way.
  I3  a lyric with a section named "Last Chorus": its notes carry another section name in the record than intake.sung_by and
      turns_at use, so the room's range and the turn miss that section (the turn is "not found").
 readings_v57.py on made-up records
  R1  (SEEN) near copies and far-before-near name lines counted from 0; the turn is counted from 1; "where" counts places
      from 1. Three ways of counting in one print.
  R2  two lines the plan calls two lines, with every pitch the same: nothing is said (only a difference at exactly one place
      is noticed).
  R3  of the fifteen plans of four lines, far-before-near speaks of exactly one, A B A A (Window 214's sentence holds).
  R4  a section for all, written wholly an octave below the room's range: the notice says nothing, because the section is
      moved by whole octaves first; Window 214 does not say it is moved.
  R5  a section "both" is read by the room's range notice; Window 214 says "for all".
Usage: python3 checks_v57_whole.py <old> <premend> <now> <scratch>
"""
import copy, hashlib, itertools, json, os, re, shutil, subprocess, sys

OLD, PRE, NOW, SCR = sys.argv[1:5]
os.makedirs(SCR, exist_ok=True)
INV = os.path.join(NOW, "studies", "v57_invariance")
LYR = [os.path.join(INV, f"made_up_{i}.json") for i in range(1, 5)] + [os.path.join(NOW, "songs/p88/lyric78.json"), os.path.join(NOW, "songs/p89/lyric79.json")]
sys.path.insert(0, os.path.join(NOW, "lib", "luthier"))
import readings_v57 as RV


def build(tree, L, tag, env=None):
    d = os.path.join(SCR, tag); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    p = os.path.join(d, "x.json"); json.dump(L, open(p, "w"))
    e = dict(os.environ); e.pop("LUTHIER_MELISMA_FOLLOW", None); e.update(env or {})
    r = subprocess.run([sys.executable, os.path.join(tree, "lib", "luthier", "song_from_lyric.py"), p, "200", "4"], capture_output=True, text=True, cwd=tree, env=e)
    sp = os.path.join(d, "x.song.json")
    if r.returncode or not os.path.exists(sp): return dict(fail=(r.stderr.strip().splitlines() or ["?"])[-1][:200])
    rec = json.load(open(sp)); mid = hashlib.sha256(open(os.path.join(d, "x.song.mid"), "rb").read()).hexdigest()
    return dict(rec=rec, mid=mid)


def strip(rec, keys=("intake", "lines_made", "lines_of")):
    r = copy.deepcopy(rec); r.pop("intake", None)
    for k in ("lines_made", "lines_of"):
        if k in keys: r["melody"].pop(k, None)
    return r


def fill(L):
    L = copy.deepcopy(L); names = [n for n, _ in L["sections"]]
    L["sung_by"] = {n: ("all" if ("chorus" in n.lower() or "refrain" in n.lower() or "tag" in n.lower()) else "one") for n in names}; L["sung_by"][names[-1]] = "both"
    L["room_range"] = [57, 72]; L["says"] = "A made-up sentence of what the song says."; L["turns_at"] = [f"{names[len(names) // 2]}:1", f"{names[-1]}:2"]
    return L


print("=== W1 to W4: the record of the work")
mm = open(os.path.join(NOW, "coord", "maintainer.md")).read()
print("W1 'Yes to all' in maintainer.md:", mm.count("Yes to all"), "| 'one by one' near 'approv':", len(re.findall(r"approv[^.\n]{0,80}one by one|one by one[^.\n]{0,80}approv", mm)))
print("W2 'I choose c':", "I choose c" in mm, "| roads as given at 08:10:", bool(re.search(r"\(a\) no listeners.*\(b\) one small trial.*\(c\) \(a\) now and \(b\) decided later", mm)), "| 'change nothing' as a road before 12:34:", bool(re.search(r"change nothing", mm[:mm.find("### 1 Jan 13:05")][-40000:])))
hits = subprocess.run(["grep", "-rn", "-i", "build anything into the engine", os.path.join(NOW, "coord")], capture_output=True, text=True).stdout.strip()
print("W3 verbatim in coord/:", bool(hits), "| paraphrase 'nothing built into the engine until we know it works':", subprocess.run(["grep", "-rlc", "until we know it works", os.path.join(NOW, "coord")], capture_output=True, text=True).stdout.split())
mk = os.path.join(SCR, "make"); shutil.rmtree(mk, ignore_errors=True); os.makedirs(mk); shutil.copy(os.path.join(NOW, "reports", "Luthier_v56.docx"), mk)
for c in ("df53be8d", "0c8fc66a", "2c71ec93", "e1a0d163", "8e4ee1bf", "f995bd91"):
    src = subprocess.run(["git", "-C", NOW, "show", f"{c}:reports/make_luthier_v57_from_v56.py"], capture_output=True, text=True).stdout
    open(os.path.join(mk, f"m_{c}.py"), "w").write(src)
    r = subprocess.run([sys.executable, f"m_{c}.py"], capture_output=True, text=True, cwd=mk)
    m = re.search(r"(\d+) places changed", r.stdout); print(f"W4 make script at {c}: {m.group(1) if m else 'FAILED ' + r.stderr[-200:]} places")

print("\n=== T1 to T3: the trial melisma_follow, and more seeds without it")
rows = []
for ly in LYR:
    L0 = json.load(open(ly))
    for seed in (1, 2, 3, 4):
        L = copy.deepcopy(L0); L["seed"] = seed; tag = f"{os.path.basename(ly)[:-5]}_s{seed}"
        o = build(OLD, L, "o_" + tag, {"LUTHIER_MELISMA_FOLLOW": "1"}); p = build(PRE, L, "p_" + tag, {"LUTHIER_MELISMA_FOLLOW": "1"}); n = build(NOW, L, "n_" + tag, {"LUTHIER_MELISMA_FOLLOW": "1"})
        o0 = build(OLD, L, "o0_" + tag); n0 = build(NOW, L, "n0_" + tag); f0 = build(NOW, fill(L), "f0_" + tag)
        if any("fail" in x for x in (o, p, n, o0, n0, f0)): print(tag, "FAILED", [x.get("fail") for x in (o, p, n, o0, n0, f0)]); continue
        rhy = [k for k, v in (n["rec"]["melody"]["lines_made"] or {}).items() if v == "818 rhythm"]
        rhy_pre = [k for k, v in (p["rec"]["melody"]["lines_made"] or {}).items() if v == "818 rhythm"]
        t1 = strip(o["rec"]) == strip(p["rec"]) and o["mid"] == p["mid"]
        pn_notes = p["rec"]["melody"]["notes"] == n["rec"]["melody"]["notes"]; pn_mid = p["mid"] == n["mid"]
        pn_pitch = [(x["on"], x["dur"], x["midi"]) for x in p["rec"]["melody"]["notes"]] == [(x["on"], x["dur"], x["midi"]) for x in n["rec"]["melody"]["notes"]]
        t3 = strip(o0["rec"]) == strip(n0["rec"]) and o0["mid"] == n0["mid"]; bf = strip(n0["rec"], ("intake",)) == strip(f0["rec"], ("intake",)) and n0["mid"] == f0["mid"]
        rows.append((tag, t1, bool(rhy), pn_notes, pn_mid, t3, bf))
        print(f"{tag:16s} T1 OLD=PRE(trial) {t1} | 818 rhythm in pick: NOW {rhy} PRE {rhy_pre} | PRE=NOW(trial): record notes {pn_notes} (on, dur, pitch {pn_pitch}) MIDI {pn_mid} | T3 no trial OLD=NOW {t3} BLANK=FULL {bf}")
print("T1 all:", all(r[1] for r in rows), "| T2 differ:", [r[0] for r in rows if not (r[3] and r[4])], "| differ without an 818 rhythm line:", [r[0] for r in rows if not (r[3] and r[4]) and not r[2]],
      "| 818 rhythm and same:", [r[0] for r in rows if r[3] and r[4] and r[2]], "| T3 all:", all(r[5] and r[6] for r in rows), f"({len(rows)} cases)")

print("\n=== I1 to I3: the intake")
L = json.load(open(LYR[0]))
for nm, ch in (("I1 room_range as note names", {"room_range": ["Bb3", "D5"], "sung_by": {"chorus": "all"}}), ("I2 turns_at a bare number", {"turns_at": 5})):
    x = copy.deepcopy(L); x.update(ch); b = build(NOW, x, "i_" + nm[:2]); print(nm, "->", b.get("fail") or "built; intake notes: " + str(b["rec"]["intake"]["notes"]))
x = copy.deepcopy(L); x["sections"][-1][0] = "Last Chorus"; x["sung_by"] = {"Last Chorus": "all", "verse": "one"}; x["room_range"] = [57, 72]; x["turns_at"] = ["Last Chorus:2"]
b = build(NOW, x, "i_I3")
if "fail" in b: print("I3 FAILED to build:", b["fail"])
else:
    secs = sorted({n["sec"] for n in b["rec"]["melody"]["notes"]}); it = b["rec"]["intake"]; rd = RV.notices(b["rec"])
    print("I3 note section names:", secs, "| intake.sung_by:", it["sung_by"], "| intake notes:", it["notes"])
    print("I3 room-range notice sections:", [s["section"] for s in rd["room_range"]["sections"]], "| turn:", rd["highest_and_turn"]["turns"])

print("\n=== R2 to R5: readings_v57.py on made-up records")
def rec(lines, of=None, intake=None):
    notes = []; t = 0
    for (sec, i, ps) in lines:
        for k, p in enumerate(ps): notes.append(dict(on=t, dur=6, midi=p, sec=sec, line=i, text=f"w{i}{k}", stress=k % 2 == 0)); t += 6
        t += 6
    return dict(melody=dict(notes=notes, lines_of=of or {}, lines_made={}), intake=intake or {})
r2 = rec([("V", 0, [60, 62, 64, 65]), ("V", 1, [60, 62, 64, 65]), ("V", 2, [60, 62, 64, 67])], of={})
nc = RV.near_copies(r2); print("R2 identical pitches, plan says two lines: two_lines said of", [(d["line"], d["other"]) for d in nc["two_lines"]], "| one_line", nc["one_line"])
def letters(n):
    def rgs(prefix, m):
        if len(prefix) == n: yield prefix; return
        for c in range(m + 2): yield from rgs(prefix + [c], max(m, c))
    yield from rgs([0], 0)
for n in (4, 5, 6, 7, 8):
    spoke = []; tot = 0
    for pl in letters(n):
        tot += 1; first = {}; of = {}; lines = []
        for i, c in enumerate(pl):
            if c in first: of[f"V:{i}"] = ["V", first[c]]
            else: first[c] = i
            lines.append(("V", i, [60 + c, 62 + c, 64]))
        fb = RV.far_before_near(rec(lines, of))
        if fb["sections"]: spoke.append(fb["sections"][0]["plan"])
    print(f"R3 plans of {n} lines: {tot}; spoken of: {len(spoke)}" + (f" {spoke}" if n <= 5 else ""))
ir = dict(room_range=dict(range=[57, 72], source="the writer"), sung_by={"C": "all", "B": "both"})
r4 = rec([("C", 0, [45, 47, 48, 50]), ("C", 1, [48, 52, 55, 57]), ("B", 0, [60, 70, 76, 79])], intake=ir)
print("R4/R5 room range:", json.dumps(RV.room_range(r4)))
