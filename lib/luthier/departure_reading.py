"""749.303: a build read in the paper's own terms (Luthier v53). Nothing here writes a note.

Every count below is a clause of the paper, cited beside it. Where the paper's words needed a number to be
counted at all, the number is marked MINE and printed in the record, so the next version of the paper can
either adopt it or replace it.

  Window 19.9 s2  the cross-dimensional table (0 to 3 DU, melodic and rhythmic columns)
  Window 19.9 s3  total budget and per-moment ceiling by type
  Window 19.9 s4  the Tradeoff Rule's practical test (the hook at or near the ceiling; the rest under it)
  Window 19.6 s2  tessitura tiers; s3 the break; s7 the type's row
  Window 19.7 s1  where the hook lands in the bar, by type; s2 density; s3 syncopation
  Part XII        the melodic contour checklist
  Module 11.23    nominal DU against the ceiling is the rule; everything else is information

Usage: departure_reading.py record.song.json design.json [type]
"""
import json, sys, statistics, collections

# Window 19.9 s3: (total budget, per-moment ceiling)
BUDGET = {"Contemplative Worship": (4, 2), "Groove": (5, 2), "Enthronement Worship": (5, 2), "Lament": (6, 2),
          "Praise / Thanksgiving Worship": (6, 3), "Blues": (6, 3), "Love Song": (7, 3),
          "Testimony / Gospel": (7, 3), "Anthem": (8, 3), "Narrative": (8, 4), "Paradox": (9, 4)}
# Window 19.7 s1: the hook's prescribed place in the bar. "down" = downbeat at 0 DU; "lean" = displaced at 0 DU.
HOOK_PLACE = {"Narrative": "down", "Anthem": "down", "Lament": "down", "Blues": "down", "Prophetic": "down",
              "Praise / Thanksgiving Worship": "down", "Enthronement Worship": "down",
              "Groove": "lean", "Love Song": "lean", "Contemplative Worship": "lean", "Paradox": "lean",
              "Testimony / Gospel": "down"}
# Window 19.6 s7, tessitura verse / chorus as tiers of the singer's compass (0 low, 1 mid, 2 high).
# A pair means either tier is the baseline ("mid-to-high").
TESS = {"Narrative": ((1,), (1, 2)), "Anthem": ((1,), (2,)), "Lament": ((0, 1), (1,)), "Love Song": ((0, 1), (1,))}
# Window 19.6 s3: "approximately E4 to F4" for men, "A4 to B4" for women.
# Module 11.2's voice rows give the break as one note (female 69, A4; male 64, E4); the songwriting session
# prices designs from that row, so the counter reads the same note.
BREAK = {"soprano": (69, 69), "mezzo": (69, 69), "alto": (69, 69), "female": (69, 69),
         "tenor": (64, 64), "baritone": (64, 64), "bass": (64, 64), "male": (64, 64)}
MINE = {"a leap": "3 semitones or more (a third is the smallest leap)",
        "just above the break": "the peak from the break to 4 semitones over it",
        "well above the break": "the peak 5 semitones or more over the break (as the songwriting session prices it)",
        "tessitura tier": "thirds of the design's compass; a phrase's tier is that of its median pitch",
        "held high": "every note of the phrase in the top tier, 4 notes or more",
        "density band": "19.7 s2's sung band (3.5 to 7 a bar of 4/4; ceiling 10) scaled to the bar's length",
        "a syncopated hit": "a note that starts off the beat and is still sounding at the next beat",
        "consistent syncopation": "hits at half or more of the phrase's beats",
        "near the ceiling": "within 1 DU of it"}

MAJ = [0, 2, 4, 5, 7, 9, 11]; MIN = [0, 2, 3, 5, 7, 8, 10]
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def key_of(name):
    """'D minor' -> (2, MIN)"""
    t, m = name.split()[0], name.split()[1].lower()
    pc = PC[t[0]] + t.count("#") - t[1:].count("b")
    return pc % 12, (MIN if m.startswith("min") else MAJ)


def degree(midi, key):
    """Scale degree 1..7 of a pitch in a key; a pitch outside the scale is read as the degree below it."""
    pc, sc = key; d = (midi - pc) % 12
    return max(i for i, s in enumerate(sc) if s <= d) + 1


def phrases(rec):
    d = collections.OrderedDict()
    for n in rec["melody"]["notes"]: d.setdefault((n["sec"], n["line"]), []).append(n)
    return d


def keys_by_phrase(design, P):
    """The key each phrase is in: the design's start key until a turn's place is reached."""
    k = design.get("key") or {}; start = k.get("start", "C major"); turns = k.get("turns") or []
    out = {}; cur = start; order = list(P)
    marks = {(t["at"]["section"], t["at"]["line"] - 1): t["to"] for t in turns}
    for ph in order:
        if ph in marks: cur = marks[ph]
        out[ph] = key_of(cur)
    return out


def norm(s):
    return "".join(c for c in s.lower() if c.isalnum() or c == " ").split()


def text_of(ns):
    w = []
    for n in ns:
        if n.get("word_start", True) or not w: w.append(n["text"])
    return w


def read(rec, design, kind=None):
    dep = design.get("departures") or {}
    ty = dep.get("type"); ty = ty.get("primary") if isinstance(ty, dict) else ty
    kind = kind or ty or "Narrative"
    total, ceiling = BUDGET[kind]
    bar = rec["bar"]; beats = rec["beats"]
    P = phrases(rec); K = keys_by_phrase(design, P)
    v = design.get("voice") or {}; lo = v.get("range", {}).get("low", {}).get("midi"); hi = v.get("range", {}).get("top", {}).get("midi")
    allp = [n["midi"] for n in rec["melody"]["notes"]]
    lo = lo if lo is not None else min(allp); hi = hi if hi is not None else max(allp)
    brk = BREAK.get((v.get("type") or "").lower())
    tier = lambda m: min(2, int(3 * (m - lo) / max(1, hi - lo + 1)))
    kinds = {s[0]: s[1] for s in rec["form"]}
    title = norm((design.get("title_cell") or {}).get("words", ""))
    summit = design.get("summit") or {}
    hm = dep.get("hook_moment") or []; hm = [hm] if isinstance(hm, dict) else hm
    hm = [h.get("at", h) for h in hm]   # the form writes {"at": {section, line, word}}
    priced = collections.defaultdict(lambda: {"harmonic": 0, "arrangement": 0, "why": []})
    for e in dep.get("chosen", []):
        at = e.get("at") or {}
        if e.get("dimension") in ("harmonic", "arrangement") and "section" in at:
            for ph in P:
                if ph[0] == at["section"] and (at.get("line") is None or ph[1] == at["line"] - 1):
                    priced[ph][e["dimension"]] = max(priced[ph][e["dimension"]], e.get("price", e.get("du", 0)) - e.get("discount", 0)); priced[ph]["why"].append(e.get("what", ""))
    rows = []
    for ph, ns in P.items():
        sec, li = ph; key = K[ph]; ps = [n["midi"] for n in ns]; why = []
        iv = [b - a for a, b in zip(ps, ps[1:])]
        peak = max(ps); words = norm(" ".join(text_of(ns)))
        hook = bool(title) and " ".join(title) in " ".join(words)
        top = summit.get("section") == sec and summit.get("line", 0) - 1 == li
        named = any(h.get("section") == sec and h.get("line", 0) - 1 == li for h in hm)
        moment = hook or top or named   # the table's "hook": only here are the degree and break clauses counted
        # --- melodic, Window 19.9 s2 ---
        m = 0
        if any(3 <= abs(i) <= 5 for i in iv): m = max(m, 1); why.append("m1 leap of a 4th or less")
        dg = degree(peak, key)
        if moment and dg == 2: m = max(m, 1); why.append("m1 peak on the 2nd")
        base = TESS.get(kind, ((1,), (2,)))[0 if kinds.get(sec) == "verse" else 1]
        over = tier(statistics.median(ps)) - max(base)
        if over >= 1: m = max(m, over); why.append(f"m{over} tessitura {over} tier over the baseline")
        if moment and dg in (6, 7): m = max(m, 2); why.append(f"m2 peak on the {dg}th")
        if any(i >= 7 for i in iv): m = max(m, 2); why.append("m2 rising leap of a 5th or more")
        if moment and brk and brk[0] <= peak <= brk[1] + 4 and min(ps) < brk[0]: m = max(m, 2); why.append("m2 the break crossed at the peak")
        if brk and peak >= brk[1] + 5: m = max(m, 3); why.append("m3 peak well above the break")
        if len(ps) >= 4 and all(tier(p) == 2 for p in ps): m = max(m, 3); why.append("m3 the whole phrase held high")
        if any(abs(i) > 12 for i in iv): m = max(m, 3); why.append("m3 leap past an octave")
        # --- rhythmic, Window 19.7 s1 to s3 ---
        r = 0; on0 = ns[0]["on"]; end = ns[-1]["on"] + ns[-1]["dur"]
        span = max(bar, end - (on0 // bar) * bar); bars = span / bar
        dens = len(ns) / bars; q = bar / 12  # quarters in the bar (a quarter is 12 ticks)
        band = (3.5 * q / 4, 7 * q / 4, 10 * q / 4)
        if dens > band[2]: r = max(r, 2); why.append(f"r2 density {dens:.1f} a bar, over the ceiling {band[2]:.1f}")
        elif dens > band[1]: r = max(r, 1); why.append(f"r1 density {dens:.1f} a bar, a tier over {band[1]:.1f}")
        beat_at = sorted(b + k * bar for k in range(on0 // bar, end // bar + 1) for b in beats)
        hits = sum(1 for n in ns if (n["on"] % bar) not in beats and any(n["on"] < b < n["on"] + n["dur"] for b in beat_at))
        inside = [b for b in beat_at if on0 <= b < end]
        if hits and inside and hits >= len(inside) / 2: r = max(r, 2); why.append(f"r2 syncopation at {hits} of {len(inside)} beats")
        elif hits: r = max(r, 1); why.append(f"r1 {hits} syncopated hit")
        if hook:
            st = next((n for n in ns if n.get("stress")), ns[0]); pos = st["on"] % bar
            where = "down" if pos == 0 else "beat" if pos in beats else "off"
            want = HOOK_PLACE.get(kind, "down")
            cost = {"down": {"down": 0, "beat": 1, "off": 2}, "lean": {"down": 1, "beat": 0, "off": 0}}[want][where]
            if cost: r = max(r, cost); why.append(f"r{cost} the hook's first stress lands {where}, the type asks {want}")
        h, a = priced[ph]["harmonic"], priced[ph]["arrangement"]
        rows.append(dict(sec=sec, line=li + 1, hook=hook, summit=top, named=named, mel=m, rhy=r, har=h, arr=a, du=m + r + h + a,
                         peak=peak, degree=dg, why=why + priced[ph]["why"], ivs=iv, ns=ns, kind=kinds.get(sec)))
    # --- the Tradeoff Rule's practical test, Window 19.9 s4 ---
    hooks = [x for x in rows if x["hook"] or x["summit"] or x["named"]]
    top = max(x["du"] for x in rows)
    tr = dict(ceiling=ceiling, budget=total, over=[(x["sec"], x["line"], x["du"]) for x in rows if x["du"] > ceiling],
              hook_spend=max((x["du"] for x in hooks), default=None), peak_spend=top,
              peak_at_hook=bool(hooks) and max(x["du"] for x in hooks) == top,
              payload_delivered=bool(hooks) and max(x["du"] for x in hooks) >= ceiling - 1,
              spent_elsewhere=[(x["sec"], x["line"], x["du"]) for x in rows if not (x["hook"] or x["summit"] or x["named"]) and x["du"] >= ceiling - 1])
    # --- Part XII, the contour checklist ---
    def steps(xs): iv = [i for x in xs for i in x["ivs"]]; return sum(1 for i in iv if abs(i) <= 2) / max(1, len(iv))
    V = [x for x in rows if x["kind"] == "verse"]; R = [x for x in rows if x["kind"] in ("refrain", "chorus")]
    def weighted_leap(x):
        return any(abs(b["midi"] - a["midi"]) in (5, 7) and b.get("stress") for a, b in zip(x["ns"], x["ns"][1:]))
    big = max(rows, key=lambda x: max([abs(i) for i in x["ivs"]] or [0]))
    hi_row = max(rows, key=lambda x: x["peak"])
    chk = dict(verse_by_step=round(steps(V), 3), verse_mostly_by_step=steps(V) >= 0.5,
               refrain_leap_4th_5th_on_weighted_word=any(weighted_leap(x) for x in R) if R else None,
               refrain_lines_with_it=[(x["sec"], x["line"]) for x in R if weighted_leap(x)],
               largest_leap=(big["sec"], big["line"], max([abs(i) for i in big["ivs"]] or [0])),
               largest_leap_at_hook_or_summit=big["hook"] or big["summit"] or big["named"],
               highest_pitch=(hi_row["sec"], hi_row["line"], hi_row["peak"]), highest_at_summit=hi_row["summit"] or not summit)
    for x in rows: x.pop("ns"); x.pop("ivs")
    return dict(type=kind, hook_moment_named=bool(hm), rows=rows, tradeoff=tr, checklist=chk, mine=MINE,
                unpriced_dimensions=[d for d in ("harmonic", "arrangement") if not any(e.get("dimension") == d for e in dep.get("chosen", []))])


def show(R):
    t = R["tradeoff"]
    print(f"type {R['type']}: budget {t['budget']}, per-moment ceiling {t['ceiling']}")
    if R["unpriced_dimensions"]: print("not priced in the design, counted 0 here:", ", ".join(R["unpriced_dimensions"]))
    print(f"{'phrase':22} mel rhy har arr  DU")
    for x in R["rows"]:
        tag = ("HOOK " if x["hook"] else "") + ("SUMMIT " if x["summit"] else "") + ("NAMED " if x["named"] else "")
        print(f"{x['sec'][:16]:16} {x['line']:<5} {x['mel']:>3} {x['rhy']:>3} {x['har']:>3} {x['arr']:>3} {x['du']:>3}  {tag}{'; '.join(x['why'])}")
    print("tradeoff:", json.dumps({k: v for k, v in t.items()}))
    print("checklist:", json.dumps(R["checklist"]))


if __name__ == "__main__":
    rec = json.load(open(sys.argv[1])); design = json.load(open(sys.argv[2]))
    show(read(rec, design, sys.argv[3] if len(sys.argv) > 3 else None))
