"""Build the record of 'I Took Him for the Gardener V4' from the read-through melody (melody_final_v4.pkl), with a job for each player.
The original's parts (songs/p32/build_p32.py) are the starting point; what changes is written with its reason. The outside rater's
words on the automatic V3 were the brief: the piano figure 'runs almost non-stop', the strings 'sit on block triads', the cello 'generic',
the turn at 'Mary' 'a mechanical gear change'.

  piano    The left hand MOVES WHERE THE VOICE HOLDS. In a bar where she sings three or more notes, the left hand plays the root and the
           fifth as two dotted quarters and leaves her the rhythm; in a bar where she holds (two notes or fewer), it rocks in eighths,
           root-fifth-tenth | octave-tenth-fifth, the original's figure. Reason: the original kept the piano off her 'by time' (the
           account, section 5); doing it bar by bar makes that a rule and stops the figure running non-stop. Verse 1 bare (root and fifth
           in dotted quarters: the dark). Bare too in the interlude, where the cello sings, and in any bar where the cello answers. Verse 4 and the last refrain rock throughout (the light has come). Under MARY no figure.
           The right hand: one chord a bar from refrain 1, struck and held, VOICE-LED (each chord the nearest to the one before, common
           notes kept) and voiced UNDER her lowest note in the bar (the original's sat above her when she sang F4 or G4: the account,
           section 5; the perception check 749.21 allows 2%), softer than the section; on both beats in verse 4 and the last refrain. The coda as the original's (fix 93).
  cello    Her second voice, as the original's: the bar's root held from verse 2 (an octave lower than the original's, under the piano's
           rocking tenth, so the two never make a third below F3: Module 9.14); in verses 2 and 3 it ANSWERS each line (fix 90) with the
           line's last notes an octave below, and finding 101 is met: where three notes have no room, it answers with two, and an answer
           may run to the next line's first sung note rather than its downbeat. The interlude: the refrain's first two lines an octave
           below, DAWN raised to C#4 over A (fix 91). New: in verse 4 it WALKS: the root on the downbeat and a passing note on the second
           beat, a step toward the next bar's root, so the bass climbs with her into the last refrain. At MARY it is silent and enters on
           RABBONI's bar.
  strings  A pad, VOICE-LED: three notes kept as close as the chords allow, a note held across the bar line when the next chord has it,
           so the strings move by step and tie rather than re-strike block triads. Under the refrains, swelling in the interlude's last
           two bars, building through the Name's first two lines; at MARY they enter softly (pp) and swell over two bars, so the light
           comes up rather than being switched on. In verse 4 and the last refrain the top voice moves against her (a step the other way
           from her line's direction when it can), kept under her lowest note in the bar where the chord allows.
  anchors  NAME: the whole band silent for its bar (N.C.), the voice alone (the original's). MARY: the piano's held D major chord, soft;
           the strings from pp; the cello waits. The last line: the title cell, a bar where only the strings hold A, then 'and he WAS'.
"""
import json, pickle, sys
sys.path.insert(0, "/home/claude/zeneng-pipeline/songs/p32/v4")
import melody_v4 as V
M = V.M
import lyric as L
c = pickle.load(open("/home/claude/p32/v4/melody_final_v4.pkl", "rb"))
TITLE = "I Took Him for the Gardener V4"
MARY_AT = M.SECS["The Name"][3]["at"]
bars = []
for i, b in enumerate(M.BARS):
    k = sum(1 for x in M.BARS[:i] if x["sec"] == b["sec"])
    key = "D major" if b["start"] >= MARY_AT else "D minor"
    nc = any(b["sec"] == s and M.SECS[s][li]["at"] + 6 * bl == b["start"] for s, li, bl in M.TACET)
    bars.append(dict(sec=b["sec"], meter="6/8", chord=("N.C." if nc else b["chord"]), implied=b["chord"], start=b["start"], len=6,
                     qbpm=M.QBPM.get(b["sec"], M.QDEF), k=k, key=key, instrumental=b["sec"] in ("Intro", "Interlude", "Coda")))
lead = []
for s in M.SINGS:
    for o, d, p, x, li in c[s]:
        lead.append(dict(on=o, dur=d, midi=p, syl=x, sec=s, line=li, role=M.SECS[s][li]["role"], meter="6/8", singer="her"))
lead.sort(key=lambda n: n["on"])
secs = sum(6 * 60 / b["qbpm"] / 2 for b in bars)
plan = []
for sec, met, scale, lines, chs in M.FORM:
    b0 = next(i for i, b in enumerate(bars) if b["sec"] == sec); nb = sum(1 for b in bars if b["sec"] == sec)
    plan.append((sec, nb, b0, "6/8"))
ROOT = {"Dm": 2, "Gm": 7, "Bb": 10, "F": 5, "C": 0, "A": 9, "Am": 9, "D": 2, "G": 7, "Bm": 11, "Em": 4, "F#m": 6}
THIRD = {k: (r + (3 if k.endswith("m") else 4)) % 12 for k, r in ROOT.items()}
def at_or_above(pc, lo):
    p = lo
    while p % 12 != pc: p += 1
    return p
def tones(ch, lo, hi): return [p for p in range(lo, hi + 1) if p % 12 in M.CH[ch]]
def voice_lead(ch, prev, lo, hi, n=3):
    """the n-note voicing of ch inside lo..hi nearest to prev (fewest semitones moved), every chord tone class present when n >= 3"""
    import itertools
    cand = tones(ch, lo, hi); best = None
    for combo in itertools.combinations(cand, n):
        if n >= 3 and len({p % 12 for p in combo}) < 3: continue
        if max(combo) - min(combo) > 12: continue
        cost = sum(min(abs(p - q) for q in prev) for p in combo) if prev else sum(combo) / 100.0
        if best is None or cost < best[0]: best = (cost, list(combo))
    return best[1] if best else None
def voice_lead2(ch, prev, lo, hi):
    """two notes of ch inside lo..hi, a third or a sixth apart (never a second), nearest to prev"""
    cand = tones(ch, lo, hi); best = None
    for a in cand:
        for b in cand:
            if b - a in (3, 4, 8, 9) and a % 12 != b % 12:
                cost = sum(min(abs(p - q) for q in prev) for p in (a, b)) if prev else (a + b) / 100.0
                if best is None or cost < best[0]: best = (cost, [a, b])
    return best[1] if best else None
def sung_in(st, en): return [n for n in lead if st <= n["on"] < en]
pno, cello, strings = [], [], []
NC_BAR = next(b for b in bars if b["chord"] == "N.C.")["start"]
MARY = next(n for n in lead if n["sec"] == "The Name" and n["syl"][0] == "mary")
_bo = next(n for n in lead if n["sec"] == "The Name" and n["line"] == 3 and n["syl"][0] == "rabboni" and n["syl"][2])
RABBONI_BAR = next(b["start"] for b in bars if b["start"] <= _bo["on"] < b["start"] + 6)
LAST5 = M.SECS["Refrain 3"][4]["at"]; HUSH = LAST5 + 12
DYN = {"Intro": 48, "Verse 1": 44, "Refrain 1": 56, "Verse 2": 52, "Refrain 2": 62, "Interlude": 52, "Verse 3": 56, "The Name": 52,
       "Verse 4": 72, "Refrain 3": 82, "Coda": 48}
rh_prev, pad_prev = None, None
MARY_BARS = [b["start"] for b in bars if b["sec"] == "The Name" and b["start"] >= MARY_AT]
for bi, b in enumerate(bars):
    sec, ch, st, k = b["sec"], b["implied"], b["start"], b["k"]
    if st == NC_BAR: continue                                                  # NAME: the whole band silent for its bar
    mary = sec == "The Name" and st >= MARY_AT
    v = DYN[sec] + (2 * k if sec == "The Name" and k < 4 else 0) + (4 if mary else 0)
    r = at_or_above(ROOT[ch], 36); fifth = r + 7; tenth = at_or_above(THIRD[ch], r + 12); octv = r + 12
    last = sec == "Refrain 3" and st >= LAST5
    nsung = len(sung_in(st, st + 6))
    # ---- piano ----
    if sec == "Coda":
        if k < 2: pno.append(dict(on=st, dur=6, p=[r, fifth], vel=46 - 3 * k, hand="lh", art="ring", job="held"))
        elif k == 2: pno.append(dict(on=st, dur=6, p=[r, fifth] + (voice_lead(ch, rh_prev, 62, 74) or [62, 66, 69]), vel=44, hand="both", art="ring", job="held"))
        else: pno.append(dict(on=st, dur=6, p=[r, fifth, 62, 64, 66, 69], vel=40, hand="both", art="ring", job="held"))
        continue
    if st == HUSH: pass
    elif mary:
        pno.append(dict(on=st, dur=6, p=[r, fifth, tenth], vel=v - 12, hand="lh", art="ring", job="held"))
        sb = sung_in(st, st + 6); hm = min([74] + [n["midi"] - 1 for n in sb])
        v_ = None
        while v_ is None: v_ = voice_lead(ch, rh_prev, max(60, min(62, hm - 9)), hm, 3); hm += 1
        rh_prev = v_
        pno.append(dict(on=st, dur=6, p=rh_prev, vel=v - 16, hand="rh", art="ring", job="held"))
    elif sec == "Interlude":                                                     # the cello sings: the piano holds the root alone
        pno.append(dict(on=st, dur=6, p=[r], vel=v - 4, hand="lh", art="", job="bare"))
    elif sec == "Verse 1" or (nsung >= 3 and sec not in ("Verse 4", "Refrain 3", "Intro")):
        pno += [dict(on=st + e, dur=3, p=[q], vel=v - (0 if e == 0 else 6), hand="lh", art="", job="bare") for e, q in zip((0, 3), (r, fifth))]
    else:
        fig = [r, fifth, tenth, octv, tenth, fifth]
        pno += [dict(on=st + e, dur=1, p=[q], vel=v - (0 if e == 0 else 8), hand="lh", art="", job="figure") for e, q in enumerate(fig)]
    if not mary and st != HUSH and (sec not in ("Intro", "Verse 1", "Verse 2", "Verse 3", "Interlude") or (sec == "Intro" and k in (0, 2))):
        full = sec in ("Verse 4", "Refrain 3")
        sung_b = sung_in(st, st + 6); hi_r = 78 if full else 74
        if sung_b: hi_r = min(hi_r, min(n["midi"] for n in sung_b) - 1)          # the right hand under her lowest note in the bar (749.21)
        lo_r = min(66 if full else 62, hi_r - 9)
        v_ = None
        while v_ is None:                                                          # three notes under her, else two, else one step higher
            v_ = voice_lead(ch, rh_prev, max(53, lo_r), hi_r, 3 if not last else 2) or (voice_lead2(ch, rh_prev, max(55, lo_r), hi_r) if not last else None); hi_r += 1
        rh_prev = v_
        for e in ((0, 3) if full and not last else (0,)):
            pno.append(dict(on=st + e, dur=6 - e if not full else 3, p=rh_prev, vel=v - 8 - (14 if last else 0) - (4 if e else 0), hand="rh", art="ring", job="chord"))
    # ---- cello ----
    if sec == "Interlude": pass
    elif mary and st < RABBONI_BAR: pass                                        # the cello waits through MARY and enters on RABBONI's bar
    elif sec == "Verse 4":
        nxt_root = at_or_above(ROOT[bars[bi + 1]["implied"]], 36) if bi + 1 < len(bars) else r
        lo_r = r; nr = nxt_root
        step = lo_r + (2 if nr > lo_r else -2) if nr != lo_r else lo_r + 7
        cello += [dict(on=st, dur=3, p=[lo_r], vel=v - 6, art="", job="walk"), dict(on=st + 3, dur=3, p=[step], vel=v - 10, art="", job="walk")]
    elif sec in ("Verse 2", "Refrain 2", "Verse 3", "The Name") or (sec == "Refrain 3" and not last):
        cello.append(dict(on=st, dur=6, p=[r], vel=v - 4, art="", job="root_held"))
    elif last and st != HUSH: cello.append(dict(on=st, dur=6, p=[r], vel=48, art="", job="root_held"))
    # ---- strings ----
    plays = sec in ("Refrain 1", "Refrain 2", "Verse 4", "Refrain 3") or (sec == "Interlude" and k >= 2) or (sec == "The Name" and (k < 4 or mary))
    if plays:
        lo_, hi_ = (57, 69) if sec not in ("Verse 4", "Refrain 3") else (57, 74)
        sung = sung_in(st, st + 6)
        if sung: hi_ = min(hi_, min(n["midi"] for n in sung) - 1)                 # under her in the bar
        if hi_ - lo_ < 7: lo_ = max(50, hi_ - 9)
        pad = voice_lead(ch, pad_prev, lo_, hi_, 3)
        while pad is None: hi_ += 1; pad = voice_lead(ch, pad_prev, lo_, hi_, 3)
        if sec in ("Verse 4", "Refrain 3") and not last and sung and pad_prev:
            d_her = sung[-1]["midi"] - sung[0]["midi"]                           # the top voice moves against her line where it can
            top_c = [p for p in tones(ch, pad[1] + 1, hi_)]
            if top_c:
                pt = max(pad_prev)
                want = [p for p in top_c if (p < pt if d_her > 0 else p > pt if d_her < 0 else True) and abs(p - pt) <= 4]
                pad = sorted(pad[:2] + [min(want or top_c, key=lambda p: abs(p - pt))])
        sv = v - 10 + (8 * (k - 1) if sec == "Interlude" else 0)
        if mary: sv = 34 + 8 * MARY_BARS.index(st) if st in MARY_BARS else sv  # MARY: from pp, swelling
        if mary and ch == "D": pad = sorted(set(pad + [69]))[:4]                   # the original's added A4, over D only
        strings.append(dict(on=st, dur=6, p=pad, vel=max(30, min(sv, v) - (18 if last else 0)), art="pad", job="pad"))
        pad_prev = pad
    else: pad_prev = None
# ties: a string note held into the next bar when the next chord keeps it (one longer note instead of a re-strike)
strings.sort(key=lambda e: e["on"]); tied = []
for e in strings:
    for p in e["p"]: tied.append(dict(on=e["on"], dur=e["dur"], p=[p], vel=e["vel"], art="pad", job=e["job"]))
merged = []
for e in sorted(tied, key=lambda e: (e["p"][0], e["on"])):
    if merged and merged[-1]["p"] == e["p"] and merged[-1]["on"] + merged[-1]["dur"] == e["on"] and e["on"] not in (HUSH,) and merged[-1]["dur"] < 18 \
            and all(n["midi"] > e["p"][0] for n in sung_in(e["on"], e["on"] + e["dur"])):
        merged[-1]["dur"] += e["dur"]
    else: merged.append(dict(e))
strings = sorted(merged, key=lambda e: (e["on"], e["p"][0]))
# the interlude (fix 91), as the original
I0 = M.STARTS["Interlude"][1]; d = I0 - M.STARTS["Refrain 1"][1]
R1 = [n for n in lead if n["sec"] == "Refrain 1" and n["line"] in (0, 1)]
VARIED = None
for n in R1:
    p = n["midi"] - 12; dur = n["dur"]
    if n["line"] == 1 and n["syl"][0] == "dawn":
        p = 61; dur = I0 + 24 - (n["on"] + d); VARIED = dict(on=n["on"] + d, was=n["midi"] - 12, now=61)
    cello.append(dict(on=n["on"] + d, dur=dur, p=[p], vel=54, art="interlude", job="sing"))
assert VARIED and next(b for b in bars if b["start"] <= VARIED["on"] < b["start"] + 6)["implied"] == "A"
# verses 2 and 3: the answers (fix 90), with finding 101's room: three notes where they fit, else two; to the next sung note
ANSWERS = []
lines_ = {}
for n in lead: lines_.setdefault((n["sec"], n["line"]), []).append(n)
for (sec_, li), ns in lines_.items():
    if sec_ not in ("Verse 2", "Verse 3"): continue
    t = ns[-1]["on"] + 1
    nxt = [n["on"] for n in lead if n["on"] > ns[-1]["on"] and (n["sec"], n["line"]) != (sec_, li)]
    stop = min(M.SECS[sec_][li]["at"] + 12, nxt[0]) if nxt else M.SECS[sec_][li]["at"] + 12
    room = stop - t
    if room < 2: continue
    m = 3 if room >= 3 else 2
    figure = [x["midi"] - 12 for x in ns[-m:]]
    bar0 = next(b for b in bars if b["start"] <= t < b["start"] + 6)["start"]
    held = [e for e in cello if e["on"] == bar0 and e["art"] == ""]
    cello = [e for e in cello if not (e["on"] == bar0 and e["art"] == "")] + ([dict(on=bar0, dur=t - bar0, p=held[0]["p"], vel=50, art="", job="root_held")] if held and t > bar0 else [])
    cello += [dict(on=t + j, dur=1 if j < m - 1 else max(1, min(2, stop - (t + j))), p=[q], vel=56, art="answer", job="answer") for j, q in enumerate(figure)]
    ANSWERS.append(dict(sec=sec_, line=li, on=t, figure=figure, notes=m))
    for b_ in {bar0, bar0 + 6} & {x["start"] for x in bars}:                      # the piano leaves the answer its bar: root and fifth only
        if any(e["on"] == b_ and e.get("job") == "figure" for e in pno):
            rr_ = [e["p"][0] for e in pno if e["on"] == b_ and e.get("job") == "figure"][0]
            pno[:] = [e for e in pno if not (b_ <= e["on"] < b_ + 6 and e.get("job") == "figure")] + [
                dict(on=b_, dur=3, p=[rr_], vel=50, hand="lh", art="", job="bare"), dict(on=b_ + 3, dur=3, p=[rr_ + 7], vel=44, hand="lh", art="", job="bare")]
cello.sort(key=lambda e: e["on"])
for a_, b_ in zip(cello, cello[1:]):
    if a_["on"] + a_["dur"] > b_["on"]: a_["dur"] = b_["on"] - a_["on"]
cello = [e for e in cello if e["dur"] >= 1]
CODA0 = next(b["start"] for b in bars if b["sec"] == "Coda")
T3 = [n for n in lead if n["sec"] == "Refrain 3" and n["line"] == 0]
at0 = M.SECS["Refrain 3"][0]["at"]
CODA_PHRASE = [dict(on=CODA0 + (n["on"] - at0), dur=n["dur"] if i < len(T3) - 1 else 4, p=[n["midi"]], vel=50, hand="rh", art="coda", job="state_cell") for i, n in enumerate(T3)]
assert CODA_PHRASE[0]["on"] >= max(n["on"] + n["dur"] for n in lead), "the coda's pickup clears the voice"
pno += CODA_PHRASE; pno.sort(key=lambda e: e["on"])
assert not [e for e in pno + cello + strings if NC_BAR <= e["on"] < NC_BAR + 6], "NAME: the band silent"
assert not [e for e in pno + cello if HUSH <= e["on"] < HUSH + 6] and [e for e in strings if HUSH <= e["on"] < HUSH + 6], "bar 77: the strings alone"
assert not [e for e in strings if e["on"] < NC_BAR + 6 < e["on"] + e["dur"] or e["on"] < NC_BAR < e["on"] + e["dur"]], "no tie into the silent bar"
# last: any piano or string note that would sound above a note she is singing moves down an octave (lib/luthier/parts.py's V1, 749.291)
MOVED = 0
for part in (pno, strings):
    for e in part:
        if e.get("art") == "coda": continue
        sb = [n["midi"] for n in lead if n["on"] < e["on"] + e["dur"] and e["on"] < n["on"] + n["dur"]]
        if not sb: continue
        keep = [q for q in e["p"] if q < min(sb)]
        if len(keep) >= 2 or (keep and len(e["p"]) == 1): e["p"] = keep; MOVED += len(e["p"]) - len(keep)   # the note above her is left out
        else:
            newp = []
            for q in e["p"]:
                while q >= min(sb) and q - 12 >= 55: q -= 12; MOVED += 1
                newp.append(q)
            e["p"] = sorted(set(newp))
R = c["search"]
rec = dict(title=TITLE, nbars=len(bars), bars=bars, plan=plan, lead=lead, harm=[], pno=pno, cello=cello, strings=strings,
           total_eighths=M.TOTAL, slot="eighth", seconds=secs, singers=dict(her=dict(lo=62, top=81)), singer_by_sec=L.SINGER, stop_at=None,
           nc_bar=NC_BAR, mary=dict(on=MARY["on"], dur=MARY["dur"], bar=next(i for i, b in enumerate(bars) if b["start"] == MARY_AT) + 1),
           hush_bar=HUSH, meas={k_: (float(v_) if isinstance(v_, (int, float)) else v_) for k_, v_ in c["meas"].items()},
           read_through=c["read_through"], from_fp=c["from"], fp=c["fp"], order_fp=R["order_fp"], survivors=R["survivors"], built=R["made"],
           attempts=R["tries"], deaths=dict(sorted(R["deaths"].items(), key=lambda kv: -kv[1])), plans=c["plans"],
           qbpm={"6/8": M.QDEF, "Refrain 3": 72, "Coda": 66}, varied=VARIED, answers=ANSWERS, coda_phrase=[e["p"][0] for e in CODA_PHRASE])
pickle.dump(rec, open("/home/claude/p32/v4/song_record_v4.pkl", "wb"))
print(rec["nbars"], "bars,", f"{secs:.0f} s ({int(secs//60)}:{int(round(secs%60)):02d});", len(lead), "sung;", len(pno), "piano;", len(cello), "cello;",
      len(strings), "strings; fp", rec["fp"], "answers", [(a["sec"], a["line"] + 1, a["notes"]) for a in ANSWERS])
