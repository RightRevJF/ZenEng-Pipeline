"""selftest_pab.py: made-up songs only (no CoCoPops record is read). Checks that each option of pab.py does what it says, that the
as-written P-a reproduces FRAMEWORK_V5_CHECK.md finding S's bias on a null with no boundary effect, and that the label-only and
note-alone settings give D near 0 on it.   python3 selftest_pab.py"""
import os, sys, math, random, tempfile, importlib.util
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("pab", os.path.join(HERE, "pab.py")); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
FAILS = []


def check(name, cond, info=""):
    print(("ok   " if cond else "FAIL ") + name + (f"  [{info}]" if info else ""))
    if not cond: FAILS.append(name)


def song(notes, label_bars, sub=None, nb=None, meter=(4, 4)):
    """notes: dicts with on, dur, midi, syl (None = no syllable), optional lead; label_bars: [(bar, label)] at bar lines."""
    BL = 4.0 * meter[0] / meter[1]
    end = max(n["on"] + n["dur"] for n in notes)
    nb = nb or int(math.ceil(end / BL + 1e-9)) + 1
    labels = [l for _, l in label_bars]
    bars = []
    for b in range(nb):
        inst = max([i for i, (lb, _) in enumerate(label_bars) if lb <= b], default=-1)
        bars.append(dict(start=b * BL, end=(b + 1) * BL, meter=meter, inst=inst))
    out = []
    for n in sorted(notes, key=lambda n: n["on"]):
        b = int(n["on"] // BL + 1e-9)
        out.append(dict(on=n["on"], dur=n["dur"], midi=n.get("midi", 60), syl=n.get("syl", "la"), rhyme=n.get("rhyme", False),
                        lead=n.get("lead", "voice"), bar=b, inst=bars[b]["inst"]))
    return dict(bars=bars, notes=out, labels=labels, sub=sub or [False] * len(labels))


def line(t0, durs, end_punct=True, text=None, midi=None):
    ns = []; t = t0
    for i, d in enumerate(durs):
        s = (text[i] if text else "la")
        if end_punct and i == len(durs) - 1 and not s.endswith("."): s += "."
        ns.append(dict(on=t, dur=d, syl=s, midi=(midi[i] if midi else 60))); t += d
    return ns


# ---------------------------------------------------------------------------------------------------------------- the S null
def null_song(rng, lengthen=1.0, p_bar_rest=0.2):
    """16 lines, 4 sections of 4; each line starts on a bar line, fills about 1.5 to 2 bars, then rests to the next bar line; with
    probability p_bar_rest one whole empty bar follows. Nothing tied to sections, unless lengthen != 1 (section-final last note x lengthen)."""
    notes = []; labels = []; bar = 0
    for s in range(4):
        labels.append((bar, ["verse", "chorus"][s % 2]))
        for k in range(4):
            t0 = bar * 4.0; target = rng.uniform(6.0, 7.5); durs = []
            while sum(durs) < target - 0.5: durs.append(rng.choice([0.5, 0.5, 1.0]))
            durs.append(rng.choice([0.5, 1.0]))
            if k == 3 and lengthen != 1.0: durs[-1] *= lengthen
            notes += line(t0, durs)
            bar = int(math.ceil((t0 + sum(durs)) / 4.0 - 1e-9))
            if rng.random() < p_bar_rest: bar += 1
    return song(notes, labels)


rng = random.Random(7)
null = [null_song(rng) for _ in range(2000)]
def summary(o):
    D = [P.pa_D(S, o) for S in null]; D = [d for d in D if d is not None]
    return float(np.median(D)), float(np.mean([d > 0 for d in D])), len(D)
m, sh, n = summary(P.PA_AS_WRITTEN)
check("S null, as written (rest clause; label or >= 1 bar silence): median D clearly > 0, D > 0 in most songs (check S: +0.65, 95%)",
      m > 0.3 and sh > 0.85, f"median {m:+.3f}, share {sh:.2f}, songs {n}")
m, sh, n = summary(dict(P.PA_AS_WRITTEN, final_by="label"))
check("S null, label change only (rest clause kept): D near 0", abs(m) < 0.08 and 0.40 < sh < 0.60, f"median {m:+.3f}, share {sh:.2f}, songs {n}")
m, sh, n = summary(dict(P.PA_AS_WRITTEN, rest_clause=False))
check("S null, the rule's own classes, note alone: D near 0", abs(m) < 0.08 and 0.40 < sh < 0.60, f"median {m:+.3f}, share {sh:.2f}, songs {n}")
m, sh, n = summary(P.PA_MENDED)
check("S null, mended (label only, note alone): D near 0", abs(m) < 0.08 and 0.40 < sh < 0.60, f"median {m:+.3f}, share {sh:.2f}, songs {n}")
pos = [null_song(random.Random(i), lengthen=2.0) for i in range(300)]
D = [P.pa_D(S, P.PA_MENDED) for S in pos]; D = [d for d in D if d is not None]
check("positive control: section-final last note doubled -> D > 0 in nearly all songs (mended)", np.mean([d > 0 for d in D]) > 0.9,
      f"median {np.median(D):+.3f}")
check("pa_test reads a sign test", P.pa_test([0.1] * 25 + [-0.1] * 5)["p"] < 0.01 and P.pa_test([0.1] * 25)["under_power"])

# ---------------------------------------------------------------------------------------------------------------- pickups and short lines
def pickup_song(npick):
    """verse lines at bars 0, 2, 4 (each 6 notes, ending with '.'); a pickup of npick notes in bar 7 runs into the chorus at bar 8
    without punctuation; the chorus has three lines; a last line after."""
    notes = line(0, [1] * 6) + line(8, [1] * 6) + line(16, [1] * 6)
    pk = [dict(on=32 - npick * 0.5 + i * 0.5, dur=0.5, syl="and") for i in range(npick)]
    notes += pk + line(32, [1] * 6) + line(40, [1] * 6) + line(48, [1] * 6) + line(56, [1] * 6)
    return song(notes, [(0, "verse"), (8, "chorus")])
S2 = pickup_song(2)
L3 = lambda c: [L for L in c["final"] if L["notes"][0]["on"] == 16.0]
c = P.pa_classify(S2, dict(P.PA_MENDED, pickup="own", drop_short="after"))
check("pickup own + drop after: the 2-note fragment is the verse's last line, short, so the verse has no final line (the chorus's is the song's last)",
      not L3(c) and c["counts"]["pickups"] == 1 and len(c["final"]) == 0, f"final {len(c['final'])}")
c = P.pa_classify(S2, dict(P.PA_MENDED, pickup="own", drop_short="before"))
check("pickup own + drop before: the line before the fragment is section-final", len(L3(c)) == 1)
S3 = pickup_song(3)
c = P.pa_classify(S3, dict(P.PA_MENDED, pickup="own", drop_short="after"))
check("pickup own, 3-note fragment: the fragment itself is the verse's section-final line",
      any(L["pickup"] and L in c["final"] for L in c["lines"]) and not L3(c))
for pk in ("merge", "own_new"):
    for ds in ("after", "before"):
        c = P.pa_classify(S3, dict(P.PA_MENDED, pickup=pk, drop_short=ds))
        check(f"pickup {pk} + drop {ds}: the line before the pickup is the verse's section-final line", len(L3(c)) == 1)
c = P.pa_classify(S3, dict(P.PA_MENDED, pickup="merge"))
first_ch = [L for L in c["lines"] if L["sec"] == 2][0]
check("pickup merge: the chorus's first line starts with the pickup notes", len(first_ch["notes"]) == 9 and first_ch["notes"][0]["on"] == 30.5)
c = P.pa_classify(S3, dict(P.PA_MENDED, pickup="own_new"))
check("pickup own_new: the fragment is its own line, in the chorus", any(L["sec"] == 2 and len(L["notes"]) == 3 for L in c["lines"]))
c = P.pa_classify(S3, P.PA_MENDED)
check("the song's last line is left out of both classes (final: the 3-note fragment; internal: 3 verse + 3 chorus lines)",
      all(L["notes"][0]["on"] != 56.0 for L in c["final"] + c["internal"]) and c["counts"]["final"] == 1 and c["counts"]["internal"] == 6)

# ---------------------------------------------------------------------------------------------------------------- r: rest clause, cap, rest_to, median
S = song(line(0, [1, 1, 2, 1]) + line(11, [1, 1, 1, 1]) + line(20, [1] * 4), [(0, "verse")])
c = P.pa_classify(S, dict(P.PA_AS_WRITTEN, min_internal=0, min_final=0)); L = c["lines"][0]
L["_pick_notes"] = c["info"]["pick_notes"]; L["_down"] = c["info"]["down"]
r = lambda **k: P.pa_r(S, L, dict(P.PA_AS_WRITTEN, **k))
check("note alone: r = last / median (incl. last)", abs(r(rest_clause=False) - 1 / 1.0) < 1e-9)
check("rest clause, cap on rest: (1 + min(6, 4)) / 1", abs(r() - 5.0) < 1e-9)
check("rest clause, cap on sum: min(1 + 6, 4) / 1", abs(r(cap_on="sum") - 4.0) < 1e-9)
S = song(line(0, [1, 1, 2, 4]), [(0, "verse")])
c = P.pa_classify(S, dict(P.PA_AS_WRITTEN, min_internal=0, min_final=0)); L = c["lines"][0]
check("median includes last note: 4 / median(1,1,2,4) = 2.67; excludes: 4 / median(1,1,2) = 4",
      abs(P.pa_r(S, L, dict(P.PA_MENDED)) - 4 / 1.5) < 1e-9 and abs(P.pa_r(S, L, dict(P.PA_MENDED, median_incl_last=False)) - 4.0) < 1e-9)
c = P.pa_classify(S3, dict(P.PA_AS_WRITTEN, pickup="merge", drop_short="before"))
L = L3(c)[0]; L["_pick_notes"] = c["info"]["pick_notes"]; L["_down"] = c["info"]["down"]
a = P.pa_r(S3, L, dict(P.PA_AS_WRITTEN)); b = P.pa_r(S3, L, dict(P.PA_AS_WRITTEN, rest_to="downbeat"))
check("rest_to: up to the pickup (22 -> 30.5, capped 4) vs up to the downbeat (same cap here); next_sung counts the pickup", abs(a - 5.0) < 1e-9 and abs(b - 5.0) < 1e-9)
S4 = song(line(0, [1] * 6) + [dict(on=8.5, dur=0.5, syl="and"), dict(on=9.0, dur=0.5, syl="I"), dict(on=9.5, dur=0.5, syl="said")] + line(12, [1] * 6) + line(20, [1] * 4),
          [(0, "verse"), (3, "chorus")])
c = P.pa_classify(S4, dict(P.PA_AS_WRITTEN, pickup="own", drop_short="before", min_final=0, min_internal=0)); L = c["lines"][0]
L["_pick_notes"] = c["info"]["pick_notes"]; L["_down"] = c["info"]["down"]
check("rest_to downbeat: rest 6 -> 8.5 (to pickup) is 2.5; to the downbeat at 12 is 6, capped 4",
      abs(P.pa_r(S4, L, dict(P.PA_AS_WRITTEN)) - 3.5) < 1e-9 and abs(P.pa_r(S4, L, dict(P.PA_AS_WRITTEN, rest_to="downbeat")) - 5.0) < 1e-9)

# ---------------------------------------------------------------------------------------------------------------- silence, boundaries, sub-labels, lines
S = song(line(0, [1] * 6) + line(10, [1] * 6) + line(16, [1] * 6) + line(24, [1] * 6), [(0, "verse")])     # gap 6 -> 10: four quarters, no whole bar
c1 = P.pa_classify(S, dict(P.PA_AS_WRITTEN, silence_def="gap")); c2 = P.pa_classify(S, dict(P.PA_AS_WRITTEN, silence_def="empty_bar"))
check("silence gap: a 4-quarter gap ends a block; empty_bar: it does not (no whole bar inside)", c1["counts"]["final"] == 1 and c2["counts"]["final"] == 0)
c3 = P.pa_classify(S, dict(P.PA_AS_WRITTEN, final_by="label"))
check("final_by label: silence does not end a section", c3["counts"]["final"] == 0)
S = song(line(0, [1] * 6) + line(8, [1] * 6) + line(16, [1] * 6) + line(24, [1] * 6) + line(32, [1] * 6), [(0, "verse"), (4, "verse")])
check("boundary instance: Verse, Verse are two sections; name: one", P.pa_classify(S, dict(P.PA_MENDED, boundary="instance"))["counts"]["final"] == 1
      and P.pa_classify(S, dict(P.PA_MENDED, boundary="name"))["counts"]["final"] == 0)
S = song(line(0, [1] * 6) + line(8, [1] * 6) + line(16, [1] * 6) + line(24, [1] * 6) + line(32, [1] * 6), [(0, "chorus"), (4, "fadeout")], sub=[False, True])
check("sub-label section: Chorus >>Fadeout splits; ignore: one section", P.pa_classify(S, dict(P.PA_MENDED, sublabels="section"))["counts"]["final"] == 1
      and P.pa_classify(S, dict(P.PA_MENDED, sublabels="ignore"))["counts"]["final"] == 0)
S = song(line(0, [1, 1, 1], end_punct=False) + line(5, [1, 1, 1]) + line(12, [1] * 4), [(0, "verse")])
l1 = P.build_lines(S, dict(P.PA_OPTS, line_def="lyric"))[0]; l2 = P.build_lines(S, dict(P.PA_OPTS, line_def="rest"))[0]
check("line_def lyric joins across a 2-beat rest until punctuation; rest cuts there", [len(L["notes"]) for L in l1] == [6, 4] and [len(L["notes"]) for L in l2] == [3, 3, 4])
S = song([dict(n, lead="guitar", syl=None) for n in line(0, [1] * 6)] + line(8, [1] * 6), [(0, "verse")])
check("sung: a guitar lead with no syllable is not sung", P.pa_classify(S, P.PA_MENDED)["counts"]["sung_notes"] == 6)
S = song(line(0, [1] * 6) + line(8, [1] * 6), [(0, "verse")]); S["notes"][2]["graceQ"] = True
check("graces keep: a 'Q' grace is a sung note; drop: it is left out", P.pa_classify(S, P.PA_MENDED)["counts"]["sung_notes"] == 12
      and P.pa_classify(S, dict(P.PA_MENDED, graces="drop"))["counts"]["sung_notes"] == 11)

# ---------------------------------------------------------------------------------------------------------------- P-b
def pb_song(labels_lines):
    """labels_lines: [(label, n_notes or 0, pitch list or None)], each section 8 bars, notes of 1 quarter from its downbeat."""
    notes = []; lb = []
    for k, (lab, n, pit) in enumerate(labels_lines):
        lb.append((8 * k, lab))
        if n: notes += line(32 * k, [1] * n, midi=pit or [60 + (i % 5) for i in range(n)])
    return song(notes, lb, nb=8 * len(labels_lines) + 1)
S = pb_song([("verse", 13, None), ("hook", 13, None)])
check("refrain chorus: a 'hook' is not a refrain; family: it is", P.pb_select(S, P.PB_AS_WRITTEN)["status"] == "no refrain"
      and P.pb_select(S, dict(P.PB_AS_WRITTEN, refrain="family"))["arrival"] == "hook")
S = pb_song([("verse", 13, None), ("chorus", 0, None), ("verse", 13, None), ("chorus", 14, None)])
s1 = P.pb_select(S, dict(P.PB_AS_WRITTEN, arrival="first_label")); s2 = P.pb_select(S, dict(P.PB_AS_WRITTEN, arrival="first_sung"))
check("arrival first_label: an unsung first chorus -> drops out; first_sung: the next sung chorus, E = both verses",
      s1["status"] == "first arrival unsung" and s2["status"] == "ok" and len(s2["E"]) == 26 and len(s2["F"]) == 14)
check("e_scope previous_section: E = the last sung section only", len(P.pb_select(S, dict(P.PB_AS_WRITTEN, arrival="first_sung", e_scope="previous_section"))["E"]) == 13)
S = pb_song([("chorus", 13, None), ("verse", 13, None), ("chorus", 13, None)])
check("refrain first: E empty, the song drops out", P.pb_select(S, P.PB_AS_WRITTEN)["status"] == "refrain first (E empty)")
S = pb_song([("verse", 13, None), ("chorus", 13, None), ("chorus", 13, None)])
check("f_extent run: back-to-back choruses joined in F", len(P.pb_select(S, dict(P.PB_AS_WRITTEN, f_extent="run"))["F"]) == 26
      and len(P.pb_select(S, P.PB_AS_WRITTEN)["F"]) == 13)
notes = line(0, [1] * 12) + [dict(on=14.0, dur=1, syl="and"), dict(on=15.0, dur=1, syl="I")] + line(16, [1] * 12)
S = song(notes, [(0, "verse"), (4, "chorus")])
a = P.pb_select(S, dict(P.PB_AS_WRITTEN, pickup_to="E")); b = P.pb_select(S, dict(P.PB_AS_WRITTEN, pickup_to="F"))
check("pickup_to E: the 2-note pickup stays in E (14, 12); F: it moves (12, 14)", (len(a["E"]), len(a["F"])) == (14, 12) and (len(b["E"]), len(b["F"])) == (12, 14))
E = list(range(60, 73)); F = list(range(58, 75))
S = pb_song([("verse", 13, E), ("chorus", 17, F)]); sel = P.pb_select(S, P.PB_AS_WRITTEN); v = P.pb_values(sel, P.PB_AS_WRITTEN)
qe = np.percentile(E, [10, 90]); qf = np.percentile(F, [10, 90])
check("percentiles: numpy linear; W, Lo, Hi as defined", abs(v["W"] - ((qf[1] - qf[0]) - (qe[1] - qe[0]))) < 1e-9 and abs(v["Lo"] - (qf[0] - qe[0])) < 1e-9
      and abs(v["Hi"] - (qf[1] - qe[1])) < 1e-9, str({k: round(x, 2) for k, x in v.items()}))
v2 = P.pb_values(sel, dict(P.PB_AS_WRITTEN, pct_method="nearest"))
check("pct_method is passed to numpy (nearest differs from linear here)", abs(v2["W"] - v["W"]) > 1e-6)
x = [60] * 12 + [72]; w = [1] * 12 + [12]
check("weight duration: one long high note moves q90 up; note weighting does not", P.wquant(x, w, 0.9, "linear") > 70 and P.wquant(x, None, 0.9, "linear") < 70)
rows = [dict(W=0.0, Lo=0.0, Hi=0.0)] * 10 + [dict(W=1.0, Lo=-1.0, Hi=0.0)] * 12 + [dict(W=-1.0, Lo=0.0, Hi=-1.0)] * 8
t1 = P.pb_test(rows, dict(P.PB_AS_WRITTEN, ties="drop")); t2 = P.pb_test(rows, dict(P.PB_AS_WRITTEN, ties="against"))
check("ties drop: n = 20; against: n = 30 and a larger p", t1["sign_W"]["n"] == 30 and t1["sign_W"]["p"] < t2["sign_W"]["p"]
      and t1["widened"] == 12 and t1["widened_lower_too"] == 12)
rng = random.Random(3); Ws = []
for _ in range(400):
    S = pb_song([("verse", 30, [rng.randint(55, 70) for _ in range(30)]), ("chorus", 30, [rng.randint(55, 70) for _ in range(30)])])
    Ws.append(P.pb_values(P.pb_select(S, P.PB_AS_WRITTEN), P.PB_AS_WRITTEN)["W"])
check("P-b null (same pitch law in E and F): median W near 0", abs(np.median(Ws)) <= 0.5, f"median W {np.median(Ws):+.2f}, share W>0 {np.mean([w > 0 for w in Ws]):.2f}")

# ---------------------------------------------------------------------------------------------------------------- the parser path, on a made-up .hum
HUM = """!!!OTL: Made Up
**harm\t**harte\t**kern\t**silbe\t**rhyme\t**timestamp\t**phrase\t**leadinstrument\t**valence\t**arousal\t**rms
*M4/4\t*M4/4\t*M4/4\t*\t*\t*\t*\t*\t*\t*\t*
*C:\t*C:\t*C:\t*\t*\t*\t*\t*\t*\t*\t*
=1\t=1\t=1\t=1\t=1\t=1\t=1\t=1\t=1\t=1\t=1
*>Label>Intro\t*>Label>Intro\t*>Label>Intro\t*>Label>Intro\t*>Label>Intro\t*>Label>Intro\t*>Label>Intro\t*>Label>Intro\t*>Label>Intro\t*>Label>Intro\t*>Label>Intro
1I\tC:maj\t4c\t.\t.\t0\tnewline\tguitar\t1 1 1 1\t1 1 1 1\t1
.\t.\t4d\t.\t.\t.\t.\t.\t1 1 1 1\t1 1 1 1\t1
.\t.\t[2e\t.\t.\t.\t.\t.\t1 1 1 1\t1 1 1 1\t1
=2\t=2\t=2\t=2\t=2\t=2\t=2\t=2\t=2\t=2\t=2
*>Label>Verse\t*>Label>Verse\t*>Label>Verse\t*>Label>Verse\t*>Label>Verse\t*>Label>Verse\t*>Label>Verse\t*>Label>Verse\t*>Label>Verse\t*>Label>Verse\t*>Label>Verse
1I\tC:maj\t4e]\t.\t.\t2\t.\t.\t1 1 1 1\t1 1 1 1\t1
.\t.\t4g\tHel-\t.\t.\tnewline\tvoice\t1 1 1 1\t1 1 1 1\t1
.\t.\t16bQ\t_\t.\t.\t.\t.\t1 1 1 1\t1 1 1 1\t1
.\t.\t4a\t-lo\t.\t.\t.\t.\t1 1 1 1\t1 1 1 1\t1
.\t.\t4g\tthere.\tA\t.\t.\t.\t1 1 1 1\t1 1 1 1\t1
=3\t=3\t=3\t=3\t=3\t=3\t=3\t=3\t=3\t=3\t=3
*>Label>>Fadeout\t*>Label>>Fadeout\t*>Label>>Fadeout\t*>Label>>Fadeout\t*>Label>>Fadeout\t*>Label>>Fadeout\t*>Label>>Fadeout\t*>Label>>Fadeout\t*>Label>>Fadeout\t*>Label>>Fadeout\t*>Label>>Fadeout
1V\tG:maj\t4f\tgood\t.\t4\t.\t.\t1 1 1 1\t1 1 1 1\t1
.\t.\t4e\tbye\t.\t.\t.\t.\t1 1 1 1\t1 1 1 1\t1
.\t.\t2d\tnow.\tA\t.\t.\t.\t1 1 1 1\t1 1 1 1\t1
==\t==\t==\t==\t==\t==\t==\t==\t==\t==\t==
*-\t*-\t*-\t*-\t*-\t*-\t*-\t*-\t*-\t*-\t*-
"""
d = tempfile.mkdtemp(); p = os.path.join(d, "Made_Up.varms.hum"); open(p, "w").write(HUM)
S = P.load_song(p)
check("parser: J6 parse + lead alignment + sub-label marks", S["lead_aligned"] and S["sub_aligned"] and S["labels"] == ["intro", "verse", "fadeout"]
      and S["sub"] == [False, False, True], f"labels {S['labels']} sub {S['sub']}")
sung = [n for n in S["notes"] if P.is_sung(n, P.PA_OPTS)]
check("parser: the guitar intro (tie into bar 2 joined) is not sung; 7 sung notes, one of them a 'Q' grace read as timed (as parse() reads it)",
      len(S["notes"]) == 10 and len(sung) == 7 and sum(bool(n["graceQ"]) for n in S["notes"]) == 1, f"{len(S['notes'])} notes")
ls = P.build_lines(S, dict(P.PA_OPTS))[0]
check("parser: lyric lines 'Hel-lo there.' (with its grace) and 'good bye now.' (the sub-label also cuts)", [len(L["notes"]) for L in ls] == [4, 3])
check("bench_ok: 4/4, key token -> accepted", P.bench_ok(HUM)[0])

# ---------------------------------------------------------------------------------------------------------------- the mended rules (PA_RULE2, PB_RULE2)
m, sh, n = summary(P.PA_RULE2)
check("RULE2 S null (label_next, rest clause kept, cap on rest): D near 0", abs(m) < 0.08 and 0.40 < sh < 0.60, f"median {m:+.3f}, share {sh:.2f}, songs {n}")
D = [P.pa_D(S, P.PA_RULE2) for S in pos]; D = [d for d in D if d is not None]
check("RULE2 positive control: section-final last note doubled -> D > 0 in most songs (the rest clause dilutes the note cue: the next line still "
      "starts on its bar line, so note + rest moves less than the note)", np.mean([d > 0 for d in D]) > 0.75 and np.median(D) > 0.2,
      f"median {np.median(D):+.3f}, share {np.mean([d > 0 for d in D]):.2f}")
S = song(line(0, [1] * 4) + line(8, [1] * 4) + line(16, [1] * 4) + line(48, [1] * 4) + line(56, [1] * 4) + line(64, [1] * 4) + line(72, [1] * 4)
         + line(80, [1] * 4), [(0, "verse"), (6, "solo"), (12, "verse"), (18, "chorus")])
c = P.pa_classify(S, dict(P.PA_RULE2, min_final=0, min_internal=0))
fon = sorted(L["notes"][0]["on"] for L in c["final"])
check("label_next: verse, unsung solo, verse -> the first verse's last line is internal (same label next); verse -> chorus is final; song's last out",
      fon == [64.0] and len(c["internal"]) == 6, f"final starts {fon}")
S = song(line(0, [1] * 4) + line(12, [1] * 4) + line(16, [1] * 4) + line(24, [1] * 4), [(0, "verse")])
c = P.pa_classify(S, dict(P.PA_RULE2, min_final=0, min_internal=0))
check("label_next: a line followed by two empty bars inside a section is not final (never by a rest)", len(c["final"]) == 0 and len(c["internal"]) == 3)
S = song(line(0, [1] * 4) + line(8, [1] * 2) + line(16, [1] * 4) + line(24, [1] * 4), [(0, "verse"), (4, "chorus")])
c = P.pa_classify(S, dict(P.PA_RULE2, min_final=0, min_internal=0))
check("label_next: a 2-note line is dropped first; the verse's 4-note line before it is final", [L["notes"][0]["on"] for L in c["final"]] == [0.0])
S = pb_song([("verse", 13, None), ("chorus", 8, None), ("verse", 13, None), ("chorus", 14, None)])
x = P.pb_select(S, P.PB_RULE2)
check("first_min: a first chorus of 8 notes is passed over; the arrival is the 14-note chorus; E = the verse just before (13)",
      x["status"] == "ok" and x["arrival_index"] == 4 and len(x["E"]) == 13 and len(x["F"]) == 14)
S = pb_song([("verse", 13, None), ("chorus", 8, None), ("chorus", 14, None)])
check("previous_nonrefrain: the sung section before the arrival is a (short) chorus -> drops out", P.pb_select(S, P.PB_RULE2)["status"] == "E is a refrain")
S = pb_song([("verse", 13, None), ("solo", 0, None), ("chorus", 14, None)])
check("previous_nonrefrain: an unsung section between is passed over", P.pb_select(S, P.PB_RULE2)["status"] == "ok")
notes = line(0, [1] * 12) + line(12, [1] * 2, end_punct=False) + line(16, [1] * 12)
S = song(notes, [(0, "verse"), (4, "chorus")])
x = P.pb_select(S, P.PB_RULE2)
check("line_lastbar: the 2-note pickup in bar 3 running into the chorus moves to F (E 12, F 14)", (len(x["E"]), len(x["F"])) == (12, 14), f"{len(x['E'])}, {len(x['F'])}")
notes = line(0, [1] * 8) + line(8, [1] * 8, end_punct=False) + line(16, [1] * 12)
S = song(notes, [(0, "verse"), (4, "chorus")])
x = P.pb_select(S, P.PB_RULE2); y = P.pb_select(S, dict(P.PB_RULE2, pickup_def="line")); z = P.pb_select(S, dict(P.PB_RULE2, pickup_def="bar"))
check("run-on line (E's last line has no end mark, bars 2-3): line_lastbar moves only bar 3's 4 notes; line moves all 8; bar moves none",
      (len(x["E"]), len(y["E"]), len(z["E"])) == (12, 8, 16), f"{len(x['E'])}, {len(y['E'])}, {len(z['E'])}")
x = [60] * 12 + [72]
check("Mid: duration-weighted median difference is returned", "Mid" in P.pb_values(P.pb_select(pb_song([("verse", 13, None), ("chorus", 13, None)]), P.PB_RULE2), P.PB_RULE2))

# ---------------------------------------------------------------------------------------------------------------- the dry path cannot reach a value
saved = {f: getattr(P, f) for f in ("pa_r", "pa_D", "pb_values", "wquant")}
for f in saved: setattr(P, f, P._refuse)
try:
    for S in null[:50] + [S3, S4]: P.pa_classify(S, P.PA_AS_WRITTEN); P.pb_select(S, P.PB_AS_WRITTEN); P.pa_classify(S, P.PA_RULE2); P.pb_select(S, P.PB_RULE2)
    ok = True
except RuntimeError: ok = False
for f, g in saved.items(): setattr(P, f, g)
check("classification and selection (the dry path) call no value function", ok)

print(f"\n{len(FAILS)} failure(s)" + (": " + "; ".join(FAILS) if FAILS else ""))
sys.exit(1 if FAILS else 0)
