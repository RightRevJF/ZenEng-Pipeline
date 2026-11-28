"""Luthier v15, stage 5b (Module 27.96; fixes 825-832): the band, a harmony voice, the song's edges and the checks that need no ear, in any metre.

    import band; band.arrange(rec, genre="pop", lead="guitar")      # rec: a record from song_from_lyric.write; adds rec["parts"], rec["levels"], rec["band_checks"]

Every choice is read from a kept table where one exists, and says so where one does not:
  825 edges      intro and outro in kept seconds at the song's tempo (studies/edges: 13.3 s in; a cold ending's outro 19.5 s, capped at eight bars); edges() below
  826 levels     a section's level is its role's kept piano density over the chorus's (POP909 by role): intro .61, verse .78, bridge .94, break .86, chorus 1, outro .75
  827 drums      4/4: the genre's commonest kept kick and snare bars and eighth-note hats (LPD by genre); drums enter at the intro's second bar (kept median);
                 fills at the kept rate (3 bars in 100), on the last bar before a chorus. Other metres have no kept drum table: kick on the bar's first beat,
                 snare on its other beats, hats on the eighths - a rule, flagged in the record.
  828 chords     the lead instrument's commonest kept bar rhythm; in a chorus the commonest that is busier (kept choruses are denser than verses). 4/4 from the
                 genre tables; other metres from the kept piano accompaniments of that metre (the Lieder table: art song, the only kept accompaniment by metre).
                 Three notes of the chord inside the instrument's kept register, under the sung note, nearest the last voicing, inside the low-interval limits.
  829 harmony    a second voice in the choruses, in the lead's rhythm and words, below it: each note's interval class drawn at the kept shares for a voice below
                 the lead in popular two-voice scores (PDMX: thirds 25, fifths 15, octaves 13, unisons 13, fourths 10, sixths 9 in a hundred), chord tones on
                 the beats, the nearest move preferred, no two perfect fifths or octaves in a row.
  830 the break  kept songs have a mid-song instrumental 61 times in a hundred, eight bars at the median, after a chorus; the engine writes one after the second
                 chorus when a sung section follows, on the verse's chords (kept: its own 48, the verse's 30, the chorus's 20; 'its own' waits for the solo writer).
  831 checks     low-interval limits, accompaniment above or a second from the sung note, the harmony voice's intervals and parallels against the kept,
                 crossings, sung phrases over eight seconds, the bass and the kick together.
Deterministic for a seed. Ticks are twelfths of a quarter note."""
import json, os, random, collections, math
HERE = os.path.dirname(os.path.abspath(__file__)); ST = os.path.join(HERE, "..", "..", "studies")
LPD = json.load(open(os.path.join(ST, "arrangement", "lpd_band_tables.json")))["by_genre"]; TEX = json.load(open(os.path.join(ST, "arrangement", "pop909_texture.json")))["by_role"]
EDG = json.load(open(os.path.join(ST, "edges", "edges_tables.json")))["all"]; VOX = json.load(open(os.path.join(ST, "voices", "voices_pdmx_results.json")))["popular | 2 voices, both with words"]
SOLO = json.load(open(os.path.join(ST, "solos", "solos_results.json")))
LIED = json.load(open(os.path.join(HERE, "..", "..", "tables", "metre_atlas", "accompaniment_lieder.json")))["by_metre"]
LOW_LIMIT = {1: 60, 2: 60, 3: 53, 4: 53, 5: 46, 6: 47, 7: 34, 8: 41, 9: 41, 10: 41, 11: 41}       # Module 9.14
ROLE = {"intro": "intro", "verse": "A", "chorus": "B", "bridge": "other sung", "pre": "other sung", "solo": "instrumental", "outro": "outro"}
DR = dict(kick=36, snare=38, hat=42, tom_hi=48, tom_mid=45, tom_lo=41)
ICLASS = {0: "unison", 3: "3rd", 4: "3rd", 5: "4th", 7: "5th", 8: "6th", 9: "6th", 12: "octave"}
_V = {"bass": (40, 60), "baritone": (43, 64), "tenor": (48, 69), "alto": (55, 74), "mezzo": (57, 77), "soprano": (60, 81)}; _NB = {"soprano": "mezzo", "mezzo": "alto", "alto": "tenor", "tenor": "baritone", "baritone": "bass", "bass": "bass"}
HARMONY_UNDER = {v: (_V[_NB[v]][0], _V[v][1]) for v in _V}                                        # 749.222: the harmony's stated range by the lead's voice (chord_writer.VOICES)
# 835: the draw is hemmed in by the chord and the scale, so each class carries a weight fitted until the written shares meet the kept ones (fitted on songs 54 and 55)
HW = {"unison": 0.55, "3rd": 1.21, "4th": 1.13, "5th": 1.5, "6th": 1.05, "octave": 0.88}; HOLD, WITH, STAY = 8.0, 16.0, 8.0

def edges(bpm, metre_beats, compound=False, q=1):
    """825: bars in and out. bpm counts the metre's beat. 888: q=0 gives the kept lower quartiles, for a song that runs long."""
    bar_s = 60.0 / bpm * metre_beats; even = lambda x: max(2, int(round(x / 2.0)) * 2)
    return even(EDG["intro_s"][q] / bar_s), min(8, even(EDG["outro_s_cold"][q] / bar_s))
def break_after(form):
    """830: index of the section a mid-song instrumental follows, or None"""
    ch = [i for i, (n, k, b) in enumerate(form) if k == "chorus"]
    if len(ch) >= 2 and any(k in ("verse", "chorus", "bridge") for _, k, _ in form[ch[1] + 1:]): return ch[1]
    return None
def levels(form):
    top = TEX["B"]["piano_per_beat"][1]; return {n: round(TEX[ROLE.get(k, "A")]["piano_per_beat"][1] / top, 2) for n, k, b in form}

def _pat16(p, barlen): return [i * barlen // 16 for i, c in enumerate(p) if c == "x"]
def chord_patterns(metre, inst, genre, barlen):
    """[(onsets in the bar, kept share)], commonest first, empty bars left out"""
    if metre == "4/4": return [(_pat16(p, barlen), w) for p, w in LPD[genre][inst]["rhythm"] if "x" in p], "the genre's kept bars for the instrument (LPD)"
    L = LIED.get(metre)
    if L: return [(list(dict.fromkeys(p)), c) for p, c in L["rh_patterns"] if p], "kept piano accompaniments in this metre (Lieder; art song)"
    return [([0], 1)], "no kept table: one chord a bar"
def drum_bar(metre, genre, barlen, beats):
    if metre == "4/4":
        D = LPD[genre]["drums"]; kick = next(p for p, w in D["kick"] if "x" in p); snare = next(p for p, w in D["snare"] if "x" in p)
        return _pat16(kick, barlen), _pat16(snare, barlen), list(range(0, barlen, 6)), "the genre's commonest kept kick and snare bars, eighth-note hats (LPD)"
    return [0], [b for b in beats if b], list(range(0, barlen, 6)), "no kept drum table for this metre: kick on the first beat, snare on the others, hats on the eighths (a rule)"

NEAREST = {"pop-punk": "rock", "punk": "rock", "indie": "rock", "alternative": "rock", "americana": "folk", "singer-songwriter": "folk", "soul": "soul / r&b", "r&b": "soul / r&b", "hip-hop": "hip hop", "edm": "electronic", "dance": "electronic"}
def band_genre(genre):
    """749.262: the band tables' key for a lyric's genre: itself where the tables hold it; a named nearest key; a key that stands as a word in its name; else pop. Returns (key, why); why is None where the genre is a key."""
    g = (genre or "pop").strip().lower()
    if g in LPD: return g, None
    if g in NEAREST: return NEAREST[g], "the named nearest key"
    import re as _re
    w = [k for k in LPD if k in _re.split(r"[^a-z&]+", g)]
    if w: return w[0], "a table key in the genre's name"
    return "pop", "no key fits: the band step's default"
def arrange(rec, genre="pop", lead="guitar", seed=1, voice=None):
    rng = random.Random(f"band {seed}"); BAR, BEATS = rec["bar"], rec["beats"]; metre = rec["metre"]; inst = "piano" if lead in ("piano", "keys", "organ", "synthesizer", "strings") else "guitar"
    asked_ = genre; genre, why_ = band_genre(genre)
    if why_: rec.setdefault("flags", []).append(f"749.262: the band tables hold no genre '{asked_}'; the band is arranged as '{genre}' ({why_})")
    G = LPD[genre][inst]; tonic = rec["key"]["tonic_midi"] % 12; form = [tuple(f) for f in rec["form"]]; LV = levels(form); parts = collections.defaultdict(list); notes_ = rec["melody"]["notes"]
    import chord_writer as C
    # the chord sounding at every tick a chord begins
    starts = []; b = 0; sec_of_bar = []
    for n, k, nb in form:
        for bar in rec["roman"][n]:
            bar = bar.split(); at = C.place(bar, BAR, BEATS)
            for j, rn in enumerate(bar): starts.append((b * BAR + at[j], rn))
            sec_of_bar.append((n, k)); b += 1
    NB = b; st_t = [t for t, _ in starts]
    def chord(t):
        import bisect; return starts[max(0, bisect.bisect_right(st_t, t) - 1)][1]
    def tones(rn): return {(x + tonic) % 12 for x in C.tones(rn)}
    sung = collections.defaultdict(list)
    for n in notes_:
        for t in range(n["on"], n["on"] + max(3, n["dur"]), 3): sung[t].append(n["midi"])
    def sung_in(t0, t1): return [p for t in range(t0 - t0 % 3, t1, 3) for p in sung.get(t, [])]
    # 828 the chordal part
    pats, src_c = chord_patterns(metre, inst, genre, BAR); verse_p = pats[0][0]; cap_on = G["onsets_a_bar"][2] if metre == "4/4" else 10 ** 6; chorus_p = next((p for p, w in pats if len(verse_p) < len(p) <= cap_on), verse_p)      # busier, but inside the kept 75th of onsets a bar
    lo, hi = int(G["low"][1]), int(G["high"][1]); held = G["held"][1]; prev = None
    def voicing(rn, cap, near=()):
        nonlocal prev
        pool = [q for q in range(lo, min(hi, cap) + 1) if q % 12 in tones(rn) and not any(0 < abs(q - s_) <= 2 for s_ in near)]
        if len(pool) < 3: pool = [q for q in range(lo - 7, min(hi, cap) + 1) if q % 12 in tones(rn) and not any(0 < abs(q - s_) <= 2 for s_ in near)]
        best = None
        for i in range(len(pool)):
            for j in range(i + 1, len(pool)):
                for k in range(j + 1, len(pool)):
                    v = (pool[i], pool[j], pool[k])
                    if v[2] - v[0] > 12 or len({q % 12 for q in v}) < 3: continue
                    if any(0 < y - x < 12 and x < LOW_LIMIT[y - x] for x, y in zip(v, v[1:])): continue
                    cost = sum(abs(x - y) for x, y in zip(v, prev)) if prev else -v[2] * 0.01
                    if best is None or (cost, v) < best: best = (cost, v)
        if best is None and near:                                                              # 900 (749.79): no three notes clear the voice: the chord with the clashing tone left out, two notes
            for i in range(len(pool)):
                for j in range(i + 1, len(pool)):
                    v = (pool[i], pool[j])
                    if v[1] - v[0] > 12 or v[0] % 12 == v[1] % 12 or (0 < v[1] - v[0] < 12 and v[0] < LOW_LIMIT[v[1] - v[0]]): continue
                    cost = sum(min(abs(x - y) for y in prev) for x in v) if prev else -v[1] * 0.01
                    if best is None or (cost, v) < best: best = (cost, v)
            if best is not None: return list(best[1])                                          # the voice leading still counts from the last full chord
        if best is None: return None
        prev = best[1]; return list(best[1])
    for bi in range(NB):
        n, k = sec_of_bar[bi]; pat = chorus_p if k == "chorus" else verse_p; vel = int(48 + 34 * LV[n]); t0 = bi * BAR
        cuts = sorted(set(pat) | {t - t0 for t in st_t if t0 <= t < t0 + BAR})
        for j, x in enumerate(cuts):
            t = t0 + x; t1 = t0 + (cuts[j + 1] if j + 1 < len(cuts) else BAR); s = sung_in(t, t1)
            # 892 (749.73): a guitar plays in its own kept register, around and above a low voice, and only keeps off the seconds either side of the sung note; the piano stays under the tune (749.21)
            v = (voicing(chord(t), hi, near=set(s)) or voicing(chord(t), (min(s) - 1) if s else hi, near=set(s))) if inst == "guitar" else voicing(chord(t), (min(s) - 1) if s else hi)
            if v: parts["chords"].append(dict(on=t, dur=max(3, int((t1 - t) * held)), p=v, vel=vel))
    # 827 drums
    kick, snare, hats, src_d = drum_bar(metre, genre, BAR, BEATS); enter = int(LPD[genre]["drums_enter_bar"][1]); fills = []; intro_bars = form[0][2] if form[0][1] == "intro" else 0
    want = max(1, int(round(LPD[genre]["drums"]["fill_rate"][1] * NB))); before_chorus = [bi for bi in range(NB - 1) if sec_of_bar[bi + 1][1] == "chorus" and sec_of_bar[bi][1] != "chorus"]
    fills = set(before_chorus[:: max(1, len(before_chorus) // want)][:want]) if before_chorus else set()
    for bi in range(NB):
        if bi < min(enter, max(0, intro_bars - 1)): continue
        n, k = sec_of_bar[bi]; vel = int(60 + 36 * LV[n]); t0 = bi * BAR
        if bi in fills:
            half = BAR // 2
            for x in kick + snare + hats:
                if x < half: parts["drums"].append(dict(on=t0 + x, dur=3, p=[DR["kick"] if x in kick else DR["snare"] if x in snare else DR["hat"]], vel=vel))
            steps = list(range(half, BAR, 6))
            for j, x in enumerate(steps): parts["drums"].append(dict(on=t0 + x, dur=3, p=[DR[["snare", "tom_hi", "tom_mid", "tom_lo"][min(3, j * 4 // max(1, len(steps)))]]], vel=vel + j))
            continue
        for x in kick: parts["drums"].append(dict(on=t0 + x, dur=3, p=[DR["kick"]], vel=vel))
        for x in snare: parts["drums"].append(dict(on=t0 + x, dur=3, p=[DR["snare"]], vel=vel))
        for x in hats: parts["drums"].append(dict(on=t0 + x, dur=3, p=[DR["hat"]], vel=vel - 26 + (6 if x in BEATS else 0)))
    # 829 the harmony voice, in the choruses, below the lead. 889: its class weights are fitted to the song: the voice is written, its shares of thirds, fourths, fifths, sixths,
    # octaves and unisons read against the kept shares, each weight moved by kept over written, and written again (ten rounds at most; the round nearest the kept is kept).
    HFLOOR, HTOP = 40, 81                                                                           # the lowest and highest notes of the kept voice ranges (bass E2, soprano A5)
    UNDER = False                                                                                   # 749.222, a trial (studies/harmony_under): with the lead's voice given, the harmony is never over the lead and sings in the voice next below the lead's, up to the lead voice's top
    WANT_UNDER = voice in HARMONY_UNDER
    HR = [HFLOOR, HTOP, False]; rests_ = []
    def room_below(n):
        ct_ = tones(chord(n["on"])); return any((n["midi"] - iv) >= HR[0] and ((n["midi"] - iv) % 12 in ct_) for iv in ICLASS if iv)
    def harmony_voice(HW_, rng):
        HFLOOR, HTOP = HR[0], HR[1]; UNDER = HR[2]; del rests_[:]
        above = {k: v for k, v in VOX["above"].items()}; below = {k: v for k, v in VOX["below"].items()}; scale = {(x + tonic) % 12 for x in rec["spec"]["scale"]}; hv = []; last = None; lastiv = None; lastlead = None
        for n in notes_:
            if "horus" not in n["sec"]: last = None; lastiv = None; lastlead = None; continue
            if UNDER and not room_below(n): last = None; lastiv = None; rests_.append((n["sec"], n["on"], n["text"])); continue      # 749.222, third form: where no kept interval under the lead lands on a chord tone inside the stated range, the harmony rests on that syllable
            ct = tones(chord(n["on"])); onbeat = (n["on"] % BAR) in BEATS; cands = []
            for iv, cls, side in [(iv, cls, -1) for iv, cls in ICLASS.items()] + ([] if UNDER else [(iv, cls, 1) for iv, cls in ICLASS.items() if iv]):
                p = n["midi"] + side * iv
                if p < HFLOOR or p > HTOP or (side == 1 and room_below(n)): continue                                    # 893 (749.74): the harmony voice has a singer's range; above the lead only where below has no room
                if p % 12 not in scale and p % 12 not in ct: continue
                if onbeat and p % 12 not in ct and iv != 0: continue
                if lastiv in (7, 12) and iv == lastiv and last is not None and p != last and rng.random() > 0.3: continue      # perfect fifths and octaves in a row kept rare (kept: 9 motions in 100)
                w = HW_[cls] * (below if side < 0 else above).get(cls, 0.01) / (2 if cls in ("3rd", "6th") else 1)                                     # a class of two sizes shares its weight
                if last is not None:
                    w *= math.exp(-abs(p - last) / 6.0)                                                            # the nearest move
                    if n["midi"] == lastlead and p == last: w *= HOLD                                               # the lead holds: the harmony holds (kept: static 23 in 100)
                    elif n["midi"] != lastlead and iv and ICLASS[iv] == ICLASS.get(lastiv): w *= WITH
                    elif n["midi"] != lastlead and p == last: w *= STAY                                           # the lead moves over a held harmony note (kept: oblique 30 in 100)                     # the lead moves: the harmony moves with it (kept: parallel 28 in 100)
                cands.append((p, iv, w))
            if not cands: last = None; lastiv = None; continue
            p, iv, _ = rng.choices(cands, [c[2] for c in cands])[0]; hv.append(dict(on=n["on"], dur=n["dur"], p=[p], vel=70, text=n["text"], lead=n["midi"])); last = p; lastiv = iv; lastlead = n["midi"]
        return hv
    keptsh = {k: VOX["below"].get(k) / sum(VOX["below"][c] for c in HW) for k in HW}
    def fit_(start_, rounds_):
        HWs = dict(start_); best = None
        for round_ in range(rounds_):
            hv = harmony_voice(HWs, random.Random(f"harmony {seed}")); cnt = collections.Counter(ICLASS[abs(x["lead"] - x["p"][0])] for x in hv); tot = max(1, sum(cnt.values())); miss = sum(abs(cnt[k] / tot - keptsh[k]) for k in HW)
            if best is None or miss < best[0]: best = (miss, hv, dict(HWs), round_)
            if miss < 0.06 or not hv: break
            HWs = {k: HWs[k] * min(3.0, max(0.33, (keptsh[k] + 0.01) / (cnt[k] / tot + 0.01))) for k in HW}
        return best
    best = fit_(HW, 10)
    if WANT_UNDER:
        # 749.222: the harmony under the lead in the stated range, fitted from the song's present weights (the fit above), for up to twenty rounds
        HR[0], HR[1] = HARMONY_UNDER[voice]; HR[2] = True; best = fit_(best[2], 20)
        harmony_voice(best[2], random.Random(f"harmony {seed}")); rec["harmony_rests"] = [dict(section=x[0], on=x[1], text=x[2]) for x in rests_]
        rec["harmony_range"] = dict(lowest=HR[0], highest=HR[1], note="749.222: the voice next below the lead's, from its floor to the lead voice's top; never over the lead")
    hv = best[1]; rec["harmony_fit"] = dict(rounds=best[3] + 1, miss=round(best[0], 3), weights={k: round(v, 3) for k, v in best[2].items()})
    parts["harmony"] = hv
    parts["bass"] = [dict(on=x["on"], dur=x["dur"], p=[x["midi"]], vel=int(62 + 30 * LV[sec_of_bar[min(NB - 1, max(0, x["on"] // BAR))][0]])) for x in rec["bass"]]
    rec["parts"] = {k: v for k, v in parts.items()}; rec["levels"] = LV
    rec["band_sources"] = dict(chords=src_c, drums=src_d, harmony="kept shares of a voice below the lead, popular two-voice scores (PDMX)", levels="kept piano density by role over the chorus's (POP909)",
                               chord_patterns=dict(verse=verse_p, chorus=chorus_p), fills=sorted(fills), genre=genre, instrument=inst)
    rec["band_instrument"] = inst; rec["band_checks"] = checks(rec, chord, tones); return rec

def checks(rec, chord, tones):
    """831"""
    BAR, BEATS = rec["bar"], rec["beats"]; P = rec["parts"]; ns = rec["melody"]["notes"]; out = {}
    ch = P.get("chords", []); low = sum(1 for e in ch for x, y in zip(sorted(e["p"]), sorted(e["p"])[1:]) if 0 < y - x < 12 and x < LOW_LIMIT[y - x]); out["chord voicings inside the low-interval limits"] = low == 0
    def acc_at(t): return [q for e in ch if e["on"] <= t < e["on"] + e["dur"] for q in e["p"]]
    above = second = 0
    for n in ns:
        a = acc_at(n["on"]); above += any(q > n["midi"] for q in a); second += any(0 < abs(q - n["midi"]) <= 2 for q in a)
    out["sung notes with the chordal part sounding under them, share (892)"] = round(sum(1 for n in ns if acc_at(n["on"])) / len(ns), 3)
    if rec.get("band_instrument") != "guitar": out["sung notes with accompaniment above them, share"] = round(above / len(ns), 3)      # 900 (749.79): the rule under it (749.21) was measured on piano song; a guitar is not read against it
    else: out["sung notes with the guitar above them, share (no kept figure; not a fault)"] = round(above / len(ns), 3)
    out["sung notes with accompaniment a second away, share"] = round(second / len(ns), 3)
    hv = P.get("harmony", [])
    if hv:
        ivs = [abs(e["lead"] - e["p"][0]) for e in hv]; cls = collections.Counter(ICLASS[i] for i in ivs); n = len(ivs)
        out["harmony voice: interval classes, written / kept below the lead"] = {k: [round(cls[k] / n, 3), round(VOX["below"].get(k) / sum(VOX["below"][c] for c in HW), 3)] for k in ("3rd", "5th", "octave", "unison", "4th", "6th")}
        par = sum(1 for a, b, x, y in zip(ivs, ivs[1:], hv, hv[1:]) if a == b and a in (7, 12, 0) and x["p"][0] != y["p"][0] and y["on"] - x["on"] < BAR)
        mot = collections.Counter();
        for x, y in zip(hv, hv[1:]):
            if y["on"] - x["on"] >= BAR: continue
            dl, dh = y["lead"] - x["lead"], y["p"][0] - x["p"][0]; mot["static" if dl == 0 and dh == 0 else "oblique" if dl == 0 or dh == 0 else "contrary" if dl * dh < 0 else "parallel" if (dl == dh or ICLASS.get(abs(x["lead"] - x["p"][0])) == ICLASS.get(abs(y["lead"] - y["p"][0]))) else "similar"] += 1
        m = sum(mot.values()) or 1
        out["harmony voice: parallel perfect fifths, octaves and unisons a hundred motions, written / kept"] = [round(100 * par / m, 1), VOX["parallel_P5_P8_per_100"]]
        out["harmony voice: motion, written / kept"] = {k: [round(mot[k] / m, 3), VOX["motion"].get(k) if k != "parallel" else round(VOX["motion"]["parallel exact"] + VOX["motion"]["parallel class"], 3)] for k in ("static", "oblique", "contrary", "parallel", "similar")}
        out["harmony voice: lowest note; notes under E2 (893)"] = [min(e["p"][0] for e in hv), sum(e["p"][0] < 40 for e in hv)]
        out["harmony voice crosses the lead"] = sum(e["p"][0] > e["lead"] for e in hv); out["harmony voice a second from the lead"] = sum(0 < e["lead"] - e["p"][0] <= 2 for e in hv)
    unit = 18 if rec["metre"] in ("6/8", "9/8", "12/8") else 12; spt = 60.0 / rec["bpm"] / unit; phrases = []; start = ns[0]["on"]      # 906 (749.83): a breath is read at half a beat of silence, as kept singers take it, not a whole beat
    for a, b in zip(ns, ns[1:]):
        if b["on"] - (a["on"] + a["dur"]) >= unit // 2: phrases.append((a["on"] + a["dur"] - start) / unit); start = b["on"]
    phrases.append((ns[-1]["on"] + ns[-1]["dur"] - start) / unit); KP = json.load(open(os.path.join(HERE, "..", "..", "tables", "kept_line_ends.json"))).get("phrases_split_at_half_a_beat", {})
    out["sung phrases, seconds (median, longest)"] = [round(sorted(phrases)[len(phrases) // 2] * unit * spt, 1), round(max(phrases) * unit * spt, 1)]
    out["sung phrases over 12 beats, share; the longest in beats (kept %s; each kept song's longest %s by quartile)" % (KP.get("share_over_12_beats"), KP.get("each_songs_longest_quartiles"))] = [round(sum(p_ > 12 for p_ in phrases) / len(phrases), 3), round(max(phrases), 1)]
    kicks = {e["on"] for e in P.get("drums", []) if e["p"] == [DR["kick"]]}; bs = P.get("bass", [])
    out["kicks with a bass note on them, share"] = round(sum(any(b["on"] == t for b in bs) for t in kicks) / max(1, len(kicks)), 3)
    # 836: roughness (Sethares 1993 on Plomp and Levelt; six harmonics a note), of everything pitched that sounds at each sung onset. A ranking, not a test: it has no kept reference.
    def hz(m_): return 440.0 * 2 ** ((m_ - 69) / 12)
    def rough(ps_):
        pr = [(hz(p) * h, 0.88 ** (h - 1)) for p in ps_ for h in range(1, 7)]; r = 0.0
        for i in range(len(pr)):
            for j in range(i + 1, len(pr)):
                f1, f2 = sorted((pr[i][0], pr[j][0])); sc = 0.24 / (0.0207 * f1 + 18.96); d = f2 - f1; r += pr[i][1] * pr[j][1] * (math.exp(-3.5 * sc * d) - math.exp(-5.75 * sc * d))
        return r / max(1, len(ps_) - 1)
    pitched = [e for k in ("chords", "bass", "harmony") for e in P.get(k, [])]; pitched.sort(key=lambda e: e["on"]); R = []; idx = 0; live = []
    for n in ns:
        while idx < len(pitched) and pitched[idx]["on"] <= n["on"]: live.append(pitched[idx]); idx += 1
        live = [e for e in live if e["on"] + e["dur"] > n["on"]]; S_ = sorted({n["midi"]} | {q for e in live for q in e["p"]})
        if len(S_) > 1: R.append((rough(S_), n["on"] // BAR + 1))
    if R:
        v = sorted(r for r, _ in R); worst = []
        for r, b in sorted(R, reverse=True):
            if b not in worst: worst.append(b)
            if len(worst) == 5: break
        out["roughness at sung onsets (median, 90th percentile)"] = [round(v[len(v) // 2], 3), round(v[int(len(v) * 0.9)], 3)]; out["roughest bars"] = worst
    return out

def midi(rec, path):
    import mido
    tpq = 480; f = 40; mid = mido.MidiFile(ticks_per_beat=tpq); bpm = rec["bpm"] * (1.5 if rec["metre"] in ("6/8", "9/8", "12/8") else 1.0); off = rec["bar"]
    meta = mido.MidiTrack(); mid.tracks.append(meta); num, den = (int(x) for x in rec["metre"].split("/")); meta.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm))); meta.append(mido.MetaMessage("time_signature", numerator=num, denominator=den))
    def track(name, prog, chan, evs):
        tr = mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage("track_name", name=name)); msgs = []
        if chan != 9: tr.append(mido.Message("program_change", program=prog, channel=chan))
        for e in evs:
            for p in e["p"]: msgs += [((e["on"] + off) * f, 1, p, e.get("vel", 80)), ((e["on"] + off + e["dur"]) * f - 1, 0, p, 0)]
        last = 0
        for t, kind, p, v in sorted(msgs): tr.append(mido.Message("note_on" if kind else "note_off", note=p, velocity=v, channel=chan, time=max(0, t - last))); last = max(last, t)
    track("voice", 52, 0, [dict(on=n["on"], dur=n["dur"], p=[n["midi"]], vel=96) for n in rec["melody"]["notes"]]); P = rec["parts"]
    track("harmony voice", 53, 1, P.get("harmony", [])); track("chords", 25 if rec["band_sources"]["instrument"] == "guitar" else 0, 2, P.get("chords", [])); track("bass", 33, 3, P.get("bass", [])); track("drums", 0, 9, P.get("drums", []))
    if P.get("break"): track("lead", 27 if rec["band_sources"]["instrument"] == "guitar" else 0, 4, P["break"])
    mid.save(path)
