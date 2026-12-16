"""design_spec.py (749.287): a lyric and its design become the spec metre_engine.Engine takes; the engine runs; the record says, entry by entry, what was honoured.

    python3 lib/luthier/design_spec.py lyric.json design.json out.song.json [builds, default 1000]

lyric.json: {"title", "sections": [[name, [line, ...]], ...]}. The design's form is songs/DESIGN_FORM.md. Designed lines' notes and the title cell's notes are not read:
the design names shapes and landings and the engine searches (the maintainer's 11:50 post, 29 Nov). What this step does not build is listed in the record as not honoured.
"""
import json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import metre_engine as M
NOTE = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
MAJOR = [0, 2, 4, 5, 7, 9, 11]; MINOR = [0, 2, 3, 5, 7, 8, 10]
def pc(name): return (NOTE[name[0]] + name[1:].count("#") + (name[1:2] == "#") * 0 - name[1:].count("b")) % 12
def scale(name):
    root, mode = name.split()[0], name.split()[1]; return sorted((pc(root) + x) % 12 for x in (MAJOR if mode == "major" else MINOR))
def chord(name):
    m = re.match(r"^([A-G][#b]?)(m(?!aj))?", name); r = pc(m.group(1)); return sorted({r, (r + (3 if m.group(2) else 4)) % 12, (r + 7) % 12})
def kind(k): return {"verse": "Verse", "refrain": "Chorus", "chorus": "Chorus", "bridge": "Bridge", "pre": "Verse"}.get(k, "Verse")
def syl(line):
    import song_from_lyric as SL
    return [(w.lower(), bool(st)) for w, v, st, fn in SL.syllables(line, [])]
def find(sy, word, nth=1):
    w = re.sub(r"[^a-z']", "", word.lower()); ix = [i for i, x in enumerate(sy) if x[0] == w]; 
    if not ix: raise SystemExit(f"design: the word {word!r} is not in the line {' '.join(dict.fromkeys(x[0] for x in sy))!r}")
    first = [i for i in ix if i == 0 or sy[i - 1][0] != w or i - 1 not in ix]; start = first[min(nth, len(first)) - 1]; run = [i for i in ix if i >= start and all(sy[j][0] == w for j in range(start, i + 1))]
    return next((i for i in run if sy[i][1]), run[0])
def build(lyric, design, N=1000):
    lines = dict((n, ls) for n, ls in lyric["sections"]); SY = {n: [syl(l) for l in ls] for n, ls in lines.items()};
    for st in design.get("stress", []):      # a word's stress given where the lexicon is wrong: {"word", "stress": [0, 1, 0], optional "section", "line"}
        for n in SY:
            for i, ln in enumerate(SY[n]):
                if (st.get("section") and st["section"] != n) or (st.get("line") and st["line"] - 1 != i): continue
                ix = [k for k, x in enumerate(ln) if x[0] == st["word"].lower()]
                if not ix: continue
                pat = st.get("pattern") or st["stress"]
                for g in range(0, len(ix) - len(pat) + 1, len(pat)):
                    for k, v in zip(ix[g:g + len(pat)], pat): ln[k] = (ln[k][0], bool(v))
    F = design["form"]; home = scale(design["key"]["start"])
    chords = {}; form = []; slots = {}; sung = []; reg = {}; scale_by = {}; order = [f["section"] for f in F if f.get("lines")]
    for f in F:
        if f.get("lines"):
            bars = [c for ln in f["chords_by_line"] for c in ln]; slots[f["section"]] = [len(ln) for ln in f["chords_by_line"]]; sung.append([f["section"], kind(f["kind"]), [[list(x) for x in ln] for ln in SY[f["section"]]]])
            lo, cap = f["range"]["low"]["midi"], f["range"]["cap"]["midi"]; reg[f["section"]] = [int(round(lo + 0.45 * (cap - lo))), lo, cap]; reg.setdefault(kind(f["kind"]), reg[f["section"]])
        else: bars = list(f["chords_by_bar"])
        for c in bars: chords[c] = chord(c)
        form.append([f["section"], bars])
        if scale(f["scale"]) != home: scale_by[f["section"]] = scale(f["scale"])
    for k in ("Verse", "Chorus", "Bridge"): reg.setdefault(k, reg[order[0]])
    rules = collections.defaultdict(dict); gates = []; notes_ = []
    for t in design["key"].get("turns", []):      # the turn: from that line on in its section, the new scale (later sections carry their own)
        a = t["at"]; to = scale(t["to"])
        for i in range(a["line"] - 1, len(lines[a["section"]])): scale_by[f"{a['section']}:{i}"] = to
    how = {}; first = {}
    for n in order:      # a returning verse is sung again (each line on its own rhythm, 749.282); a returning refrain is copied where the words return, else again
        k = next(f["kind"] for f in F if f["section"] == n); ch = next(f["chords_by_line"] for f in F if f["section"] == n)
        if k in first:
            src = first[k]; sch = next(f["chords_by_line"] for f in F if f["section"] == src)
            for i, ln in enumerate(lines[n]):
                if i >= len(lines[src]): continue
                same_words = re.sub(r"[^a-z ]", "", ln.lower()) == re.sub(r"[^a-z ]", "", lines[src][i].lower())
                if any(x_.get("section") == n and x_.get("line") == i + 1 for x_ in design.get("fresh", [])): continue      # 749.316 (12 Dec; song 72): design fresh [{section, line}]: a returning refrain line the design names is drawn fresh despite the same words, so its own pins apply
                if same_words: how[f"{n}:{i}"] = ["copy", src, i]
                elif len(SY[n][i]) == len(SY[src][i]) and [c[0][0] for c in [ch[i]]] == [c[0][0] for c in [sch[i]]] and len(ch[i]) == len(sch[i]) and k == "verse" and scale_by.get(n) == scale_by.get(src): how[f"{n}:{i}"] = ["again", src, i]
        else: first[k] = n
    tc = design.get("title_cell")
    if tc:      # the cell: its last stressed syllable is the section's cap and what follows holds it; the cell and the seeded lines share their first four pitches (the earliest of them is drawn free)
        cs, ci = tc["line"]["section"], tc["line"]["line"] - 1; sy = SY[cs][ci]; pk = max(i for i, x in enumerate(sy) if x[1]); cap = reg[cs][2]
        for i in range(pk, len(sy)): rules[f"{cs}:{ci}"].setdefault("pin", {})[str(i)] = cap
        rules[f"{cs}:{ci}"]["climb"] = True
        sds_ = [s_ for sd in tc.get("seeds", []) for s_ in (sd.get("sections") or [sd["section"]])]
        if sds_: rules[f"{cs}:{ci}"]["head_cap"] = [max((sd.get("contour") or {}).get("keep_first", 4) for sd in tc["seeds"]), min(reg[s_][2] for s_ in sds_), max(reg[s_][1] for s_ in sds_)]      # the cell's opening sits inside the range of the lines that open on it
        for sd in tc.get("seeds", []):      # the cell is drawn first (the engine's first_draw); each seeded line opens on its first pitches
            for s_ in (sd.get("sections") or [sd["section"]]):
                if how.get(f"{s_}:{sd['line'] - 1}", ["fresh"])[0] == "fresh": rules[f"{s_}:{sd['line'] - 1}"]["seed"] = [cs, ci, (sd.get("contour") or {}).get("keep_first", 4)]
    gaps_keys = {f"{(sl.get('between') or sl.get('at'))['section']}:{(sl.get('between') or sl.get('at'))['line'] - 1}" for sl in design.get("silences", []) if "voice" in sl.get("who", "")}
    for a in design.get("aimed", []):
        for sec in [a["section"]] + ([a["also"]] if a.get("also") else []):
            if how.get(f"{sec}:{a['line'] - 1}", ["fresh"])[0] != "copy": rules[f"{sec}:{a['line'] - 1}"].setdefault("pin", {})[str(find(SY[sec][a["line"] - 1], a["word"], a.get("nth", 1)))] = a["lands"]["midi"]
    def shape_(sec, i, c):      # of a contour the engine reads the shape's name, the peak's word and its degree; not the list of degrees (the 11:50 ruling)
        if not c or not c.get("shape"): return
        rules[f"{sec}:{i}"]["shape"] = dict(kind=c["shape"], peak=find(SY[sec][i], c["peak_word"]) if c.get("peak_word") else 0, degree=c.get("peak_degree"))
    if tc and tc.get("contour"): shape_(cs, ci, tc["contour"])      # the cell keeps 749.288b's climb as well: up by a third or less, into the peak too
    for ls in design.get("line_shapes", []):
        if how.get(f"{ls['section']}:{ls['line'] - 1}", ["fresh"])[0] == "fresh" and f"{ls['section']}:{ls['line'] - 1}" not in gaps_keys: shape_(ls["section"], ls["line"] - 1, ls.get("contour"))
    for sd in (tc or {}).get("seeds", []):
        for sec_ in (sd.get("sections") or [sd["section"]]):
            c = (sd.get("contour") or {}).get(sec_)
            if c and how.get(f"{sec_}:{sd['line'] - 1}", ["fresh"])[0] == "fresh" and "seed" not in rules[f"{sec_}:{sd['line'] - 1}"]: shape_(sec_, sd["line"] - 1, c)
    gaps = {}
    for sl in design.get("silences", []):      # 749.288: the voice's silences inside a line
        if "voice" not in sl.get("who", ""): continue
        a = dict(sl.get("at") or {}, **(sl.get("between") or {})); sy = SY[a["section"]][a["line"] - 1]; key = f"{a['section']}:{a['line'] - 1}"
        if a.get("after_word"): j = max(i for i, x in enumerate(sy) if x[0] == a["after_word"].lower()); fb = a.get("bar_of_line", 2) - 1 if a.get("bar_of_line") else (1 if j + 1 <= 4 else 2)
        else:
            w = [x.strip("'") for x in re.findall(r"[A-Za-z']+", sl.get("then", "")) if x.strip("'")]
            if not w: raise SystemExit(f"design: the silence in {key} names neither the word before it nor the words after")
            j = max(i for i, x in enumerate(sy) if x[0] == w[0].lower() and (i == 0 or sy[i - 1][0] != w[0].lower())) - 1; fb = a["bar_of_line"] - 1
        gaps[key] = dict(after=j, first_bars=fb, bars=sl.get("bars", 1))
    if tc:
        for r in tc.get("returns", []):      # the cell at the head of a longer line
            if r.get("line") and f"{r['section']}:{r['line'] - 1}" in gaps:
                key = f"{r['section']}:{r['line'] - 1}"; gaps[key]["head_from"] = [cs, ci]; rules[key]["seed"] = [cs, ci, len(SY[cs][ci])]
    def hold_(key):      # a pinned syllable's later syllables of the same word hold its pitch ("Ma-ry", "rab-BO-ni", "GAR-den-er")
        sec_, i_ = key.rsplit(":", 1); sy = SY[sec_][int(i_)]; pins = rules[key].get("pin") or {}
        for j in sorted(int(x) for x in list(pins)):
            k = j + 1
            while k < len(sy) and sy[k][0] == sy[j][0] and not sy[k][1] and str(k) not in pins and k not in word_heads[key]: pins[str(k)] = pins[str(j)]; k += 1
    word_heads = {}
    for n in SY:
        for i, ln in enumerate(lines[n]):
            import song_from_lyric as SL; k = 0; hs = set()
            for w in re.findall(r"[A-Za-z'’]+", ln): hs.add(k); k += len(SL.syllables(w, []))
            word_heads[f"{n}:{i}"] = hs
    spec = dict(title=lyric["title"], metre=design["metre"], seed=lyric.get("seed", 1), scale=home, scale_by=scale_by, chords=chords, form=form, sung=sung, slots=slots, how=how, registers=reg,
                line_rules=dict(rules), gaps=gaps, first_draw=[[tc["line"]["section"], tc["line"]["line"] - 1]] if tc else [], gates=gates, clash_rule=True, again_own=4.0, lean=bool(design.get("lean")), directed=os.environ.get("DESIGN_DIRECTED", "1") != "0", turns=os.environ.get("DESIGN_TURNS", "1") != "0", formula_share=1.0 if os.environ.get("DESIGN_TURNS", "1") != "0" else 0.0, hook_leap=os.environ.get("DESIGN_PAPER", "0") == "1")
    if os.environ.get("DESIGN_FIGURES", "0") == "1" or design.get("figure"): spec["figure"] = True
    if os.environ.get("DESIGN_PAPER", "0") == "1": spec["line_deaths"] = True
    if os.environ.get("DESIGN_PAPER", "0") == "1" and design["metre"] == "4/4" and os.environ.get("DESIGN_RHYTHM_BUNDLE", "1") != "0":      # 749.307 (10 Dec; fix 968): the default route's 4/4 rhythm bundle (song_from_lyric.py lines 352-368), which this route never set; found on song 67 (builds 5 and 6). DESIGN_RHYTHM_BUNDLE=0 gives the route as it stood (V3, V4)
        import song_from_lyric as SL_, word_weight as WW_
        KL_ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tables", "kept_line_ends.json")))
        spec["line_ends"] = True                                                                      # 899
        spec["one_bar_share"] = SL_.ONE_BAR                                                           # 876, 911
        spec["kept_rests"] = [[12, 15, 18, 24, 36, 48], [0.2, 0.15, 0.1, 0.25, 0.15, 0.15]]           # 870
        spec["stressed on the beat, at least"] = KL_["stressed_syllables_on_a_beat_by_song_5_10_25_50_75"][1]      # 911
        spec["all_windows"] = True                                                                    # 912
        spec["word_weight"] = dict(place=SL_.WORD_PLACE, step=SL_.WORD_STEP, again_cost=SL_.WORD_AGAIN, length=SL_.WORD_LENGTH, last_note=True, short_stress=SL_.WORD_SHORT, gate=WW_.table()["fit_percentiles_10_25_50_75_90"][0])      # 879-891, 913
        spec["word_pitch"] = SL_.WORD_PITCH                                                           # 847
    cz = {}      # 749.301: a rest where the sense breaks inside a line (a full stop, semicolon or colon)
    for n in SY:
        for i, ln in enumerate(lines[n]):
            import song_from_lyric as SL2; k = 0; toks = re.findall(r"[A-Za-z'’]+|[.;:]", ln); js = []
            for a_, w in enumerate(toks):
                if w in ".;:":
                    if k and k < len(SY[n][i]) and f"{n}:{i}" not in gaps: js.append(k - 1)
                else: k += len(SL2.syllables(w, []))
            if js: cz[f"{n}:{i}"] = js
    spec["caesura"] = cz
    le_ = design.get("line_ends")      # 749.319 (14 Dec; song 75; trial 307 given a design field): outside 4/4, where 899's kept line ends are not read, the design may ask that a line's last note be held: "hold" is a quarter at least, {"hold_eighths": n} is n eighths at least; 844's quarter rest follows as before. Unset, an eighth, as 844.
    if le_ and not spec.get("line_ends"): spec["end_hold"] = 12 if le_ == "hold" else 6 * int(le_["hold_eighths"])
    sm = design.get("summit")
    if sm:      # 749.318 (13 Dec; song 73): said aloud, changes nothing: a pin on a line that repeats an earlier line's tune is skipped unless the design lists the line in "fresh"
        h_ = how.get(sm["section"] + ":" + str(sm["line"] - 1), ["fresh"])[0]
        if h_ in ("copy", "again"): print("design note: the summit is on " + sm["section"] + " line " + str(sm["line"]) + ", a line sung to an earlier line's tune (" + h_ + "); list it in the design's fresh list or its pin is skipped and every build may die at the summit", file=sys.stderr)
    for a_ in design.get("aimed", []):
        for s_ in [a_["section"]] + ([a_["also"]] if a_.get("also") else []):
            if how.get(s_ + ":" + str(a_["line"] - 1), ["fresh"])[0] == "copy": print("design note: the aimed word on " + s_ + " line " + str(a_["line"]) + " is on a copied line and its pin is skipped; list the line in the design's fresh list to apply it", file=sys.stderr)
    if sm:
        k = find(SY[sm["section"]][sm["line"] - 1], sm["word"]); spec["summit"] = [sm["section"], sm["line"] - 1, k]; gates.append(dict(type="summit", name="the summit", at=spec["summit"]))
        if sm.get("pitch"):
            key = f"{sm['section']}:{sm['line'] - 1}"; rules[key].setdefault("pin", {})[str(k)] = sm["pitch"]["midi"]; r0 = reg[sm["section"]]; reg[key] = [r0[0], r0[1], max(r0[2], sm["pitch"]["midi"])]; spec["line_rules"] = dict(rules); spec["summit_pinned"] = True      # 749.286b
    hl_ = {}
    hm_ = {}      # 749.320 (15 Dec; song 79): a summit or an aimed pin may carry "hold" ("quarter", or {"hold_eighths": n}): the pinned syllable lasts at least that long inside its line, the later syllables fitted after it. A line's last word is held by line_ends, not by this. Unset, as before.
    for p_ in ([sm] if sm else []) + [dict(a_, section=s_) for a_ in design.get("aimed", []) for s_ in [a_["section"]] + ([a_["also"]] if a_.get("also") else [])]:
        if not p_.get("hold"): continue
        sy_ = SY[p_["section"]][p_["line"] - 1]; k_ = find(sy_, p_["word"])
        while k_ + 1 < len(sy_) and sy_[k_ + 1][0] == sy_[k_][0] and not sy_[k_ + 1][1] and (k_ + 1) not in word_heads.get(f"{p_['section']}:{p_['line'] - 1}", ()): k_ += 1      # the word's last syllable is the one that waits
        if k_ + 1 < len(sy_): hm_.setdefault(f"{p_['section']}:{p_['line'] - 1}", {})[str(k_)] = 12 if p_["hold"] in ("quarter", "hold", True) else 6 * int(p_["hold"]["hold_eighths"])
        elif isinstance(p_["hold"], dict) and p_["hold"].get("hold_eighths"): hl_[f"{p_['section']}:{p_['line'] - 1}"] = 6 * int(p_["hold"]["hold_eighths"])      # 749.321 (16 Dec; song 76): the pinned word is its line's last: its own hold, in eighths, beyond what line_ends gives
    if hm_: spec["hold_mid"] = hm_
    if hl_: spec["hold_last"] = hl_
    for key in list(rules):
        if rules[key].get("pin"): hold_(key)
    spec["line_rules"] = dict(rules)
    ah_ = {}
    aa_ = {}
    ar_ = {}      # 749.310 (12 Dec): a line that a design player answers ends early enough for the answer. parts.py's answer job begins an eighth after the line's last syllable and needs three eighths before the line's two bars end, so the last syllable begins no later than four eighths before that
    eb_ = {"6/8": 6, "3/4": 6, "4/4": 8, "2/4": 4, "12/8": 12, "9/8": 9}.get(design["metre"])
    for pl_ in design.get("players", []):
        for jb_ in pl_.get("jobs", []):
            if jb_.get("job") != "answer" or not eb_: continue
            for sec_ in jb_.get("sections", []):
                for i_ in range(len(dict((n_, l_) for n_, l_ in lyric["sections"]).get(sec_, []))):
                    ar_[f"{sec_}:{i_}"] = 2 * eb_ * 6 - 4 * 6
                    if ((jb_.get("options") or {}).get("after_lead") or (design.get("answers") or {}).get("after_lead")) and not ((jb_.get("options") or {}).get("sung") or re.search(r"sing|vocal|voice|choir|crowd", pl_.get("name", ""), re.I)):      # 749.314 (12 Dec; song 69): an instrument's answer begins when the lead's last note has ended, so that note ends three eighths before the line's two bars do, and begins a beat before that at the latest
                        aa_[f"{sec_}:{i_}"] = 2 * eb_ * 6 - 3 * 6; ar_[f"{sec_}:{i_}"] = aa_[f"{sec_}:{i_}"] - (18 if design["metre"] in ("6/8", "9/8", "12/8") else 12)
                    if (jb_.get("options") or {}).get("sung") or re.search(r"sing|vocal|voice|choir", pl_.get("name", ""), re.I): ah_[f"{sec_}:{i_}"] = True      # 749.312: parts.py's own test for a sung answer (749.311)
    kn_ = {}      # 749.313: the key in force at each line (the section's, or a turn's from its line on), to move a copied refrain by its turn
    for f_ in F:
        if f_.get("lines"):
            for i_ in range(len(lines[f_["section"]])): kn_[f"{f_['section']}:{i_}"] = f_["scale"]
    for t_ in design["key"].get("turns", []):
        for i_ in range(t_["at"]["line"] - 1, len(lines[t_["at"]["section"]])): kn_[f"{t_['at']['section']}:{i_}"] = t_["to"]
    cs_ = {}
    for k_, h_ in how.items():
        if h_[0] != "copy" or k_ not in kn_ or f"{h_[1]}:{h_[2]}" not in kn_: continue
        a_, b_ = kn_[f"{h_[1]}:{h_[2]}"].split(), kn_[k_].split()
        if a_[1:] != b_[1:]: continue      # a change of mode is 749.287's degree-for-degree map, not a move
        d_ = (pc(b_[0]) - pc(a_[0])) % 12; d_ = d_ - 12 if d_ > 6 else d_
        if d_: cs_[k_] = d_
    if cs_: spec["copy_shift"] = cs_
    if ar_: spec["answer_room"] = ar_
    if aa_: spec["answer_after"] = aa_
    if ah_ and (design.get("answers") or {}).get("lead_holds", True): spec["answer_hold"] = ah_      # design {"answers": {"lead_holds": false}} gives the clipped ends of song 65's build 4
    return spec, SY
def run(lyric, design, N=1000, judge=True, keep=False):
    spec, SY = build(lyric, design, N); spec["keep_pool"] = True; E = M.Engine(spec); r = E.run(N, spec["seed"])
    if not r.get("pick"): return dict(spec=spec, made=N, survivors=r["survivors"], deaths=r["deaths"], stats=r.get("stats"))
    pick = r["pick"]["notes"]; judged = None
    if judge:      # 749.300: the pick by the design's judge, among the living builds
        import design_judge as J; tc = design.get("title_cell"); copies = {tuple([k.rsplit(":", 1)[0], int(k.rsplit(":", 1)[1])]) for k, v in spec["how"].items() if v[0] == "copy"}
        ctx = dict(bar=E.BAR, beats=E.BEATS, tonic=NOTE[design["key"]["start"][0]] % 12 if len(design["key"]["start"].split()[0]) == 1 else pc(design["key"]["start"].split()[0]), title=(tc["line"]["section"], tc["line"]["line"] - 1) if tc else None)
        paper = os.environ.get("DESIGN_PAPER", "0") == "1"; rows = []
        if paper:      # 749.303: the judge's private rules for steps, leaps and turns give way to the paper's checklist
            ctx["paper"] = True; ctx["rules"] = spec["line_rules"]; ctx["kind_of"] = {f["section"]: f["kind"] for f in design["form"]}; sm_ = design.get("summit"); ctx["summit"] = (sm_["section"], sm_["line"] - 1) if sm_ else None
            hm_ = (design.get("departures") or {}).get("hook_moment") or {}; hm_ = hm_.get("at", hm_)
            ctx["hooks"] = ({ctx["title"]} if ctx["title"] else set()) | ({(hm_["section"], hm_["line"] - 1)} if hm_.get("section") and hm_.get("line") else set())
        if paper:
            import old_composite as OC; ks_ = {f["section"]: f["kind"] for f in design["form"] if f.get("lines")}
            v1_ = next(n_ for n_, k_ in ks_.items() if k_ == "verse"); h1_ = next((n_ for n_, k_ in ks_.items() if k_ in ("refrain", "chorus")), v1_)
            tpc_ = (ctx["tonic"] + (3 if "minor" in design["key"]["start"] else 0)) % 12; vcap_ = spec["registers"][v1_][2]
        for c in E._pool:
            L_ = collections.OrderedDict()
            for n in c["notes"]: L_.setdefault((n["sec"], n["line"]), []).append(n)
            g = J.gate(L_, spec["line_rules"], copies, spec["registers"])
            if g: rows.append((None, g, c)); continue
            t, per = J.score(L_, spec["line_rules"], ctx, copies)
            if paper: ck = J.checklist(L_, ctx, copies); rd_, in_ = J.invariants(L_); per = dict(per, checklist=ck, invariants=rd_, inside=in_)
            if paper:
                od_ = J.old_deaths(L_, spec["line_rules"], ctx, copies)
                if od_: rows.append((None, "the old search's death: " + od_.split(":")[0], c)); continue
            if paper:      # 749.306: the composite that chose song 32's searched lines, on the first verse and the first refrain
                dth_, oc_ = OC.score([(n["on"], n["dur"], n["p"]) for n in c["notes"] if n["sec"] == v1_], [(n["on"], n["dur"], n["p"]) for n in c["notes"] if n["sec"] == h1_], E.BAR, tpc_, vcap_)
                if dth_: rows.append((None, "the composite's gate: " + dth_[0], c)); continue
                per["composite"] = oc_      # 749.305: Module 0.4's bands are the gate; the checklist is printed and ranks nothing
            rows.append((t, per, c))
        ok = [x for x in rows if x[0] is not None]; pool_read = None
        if ok and paper:      # 749.303 form 7 (Module 27.16's reading against the pool): among builds level on the checklist, the most distinct that is no less coherent than the pool's middle
            import pool_reading as PR, statistics
            keys = [k for k in dict.fromkeys((n["sec"], n["line"]) for n in ok[0][2]["notes"]) if k not in copies]
            def L(c):
                d = collections.OrderedDict()
                for n in c["notes"]: d.setdefault((n["sec"], n["line"]), []).append(n["p"])
                return {k: d[k] for k in keys if k in d}
            met = [sum(1 for v in x[1]["inside"].values() if v) for x in ok]; top = max(met); LS = [L(x[2]) for x in ok]; step = max(1, len(ok) // 80); others = LS[::step][:80]
            cohf = lambda l: PR.score_lines([l[k] for k in keys if k in l]) or 0.0
            cm = statistics.median(cohf(l) for l in LS[::max(1, len(LS) // 150)][:150]); cand0 = [j for j in range(len(ok)) if met[j] == top]
            cand = cand0      # 749.306: the top of the composite among the builds inside the most bands (rule 730's charge is printed)
            jb = max(cand, key=lambda j: (ok[j][1]["composite"]["composite"], -ok[j][2]["charge"]))
            coh = {jb: cohf(LS[jb])}; dis = {jb: PR.distinct_song(LS[jb], {k: [o[k] for o in others if o is not LS[jb] and k in o] for k in keys}) or 0.0}
            fails = collections.Counter(k for x in ok for k, v in x[1]["inside"].items() if not v)
            pool_read = dict(gate="Module 0.4: steps, leaps, gap-fill, tessitura", pick="the top of the composite that chose song 32's searched lines (749.306)", composite_quartiles=[round(sorted(x[1]["composite"]["composite"] for x in ok)[int(q_ * (len(ok) - 1))], 3) for q_ in (0.25, 0.5, 0.75, 1.0)], deaths_at_the_composites_gates=dict(collections.Counter(x[1] for x in rows if x[0] is None and str(x[1]).startswith("the composite"))), deaths_of_the_old_search=dict(collections.Counter(x[1] for x in rows if x[0] is None and str(x[1]).startswith("the old search"))), charge=round(ok[jb][2]["charge"], 3), distance=round(ok[jb][2]["distance"], 3), bands_passed_by_the_living_builds_kept=top, of=4, builds_passing_that_many=sum(1 for m in met if m == top), builds_passing_all_four=sum(1 for m in met if m == 4),
                             builds_outside_each_band=dict(fails), read_for_the_pick=len(cand0), candidates=len(cand), coherent=round(coh[jb], 3), coherent_pool_median=round(cm, 3), distinct=round(dis[jb], 3), the_picks_composite=ok[jb][1]["composite"])
            best = ok[jb]; pick = best[2]["notes"]
        elif ok:
            best = max(ok, key=lambda x: (round(x[0], 6), -x[2]["charge"])); pick = best[2]["notes"]
        if not ok: judged = dict(living=len(rows), dropped=len(rows), no_build_passed=True, reasons=dict(collections.Counter(str(x[1]).split(" inside ")[0].split(":")[0] + (":" + str(x[1]).split(":")[1] if str(x[1]).startswith("the ") and ":" in str(x[1]) else "") for x in rows).most_common(12)))
        if ok:
            judged = dict(living=len(rows), dropped=len(rows) - len(ok), the_pick=round(best[0], 4), its_scores={k: (round(v, 3) if not isinstance(v, dict) else v) for k, v in best[1].items()}, the_old_pick=next((round(x[0], 4) if x[0] is not None else x[1] for x in rows if x[2]["fp"] == r["pick"]["fp"]), None),
                          quartiles=[round(sorted(x[0] for x in ok)[int(q * (len(ok) - 1))], 4) for q in (0.25, 0.5, 0.75, 1.0)], fp=best[2]["fp"], old_fp=r["pick"]["fp"])
            if pool_read: judged["pool_reading"] = pool_read
    ns = [dict(on=n["on"], dur=n["dur"], midi=n["p"], sec=n["sec"], line=n["line"], text=n.get("text"), stress=n.get("stress")) for n in pick]
    import song_from_lyric as SL; by = collections.OrderedDict(); LN = dict((n_, ls_) for n_, ls_ in lyric["sections"])
    for n in ns: by.setdefault((n["sec"], n["line"]), []).append(n)
    for (sec, i), v in by.items():      # word_start: the first note of each sung word (the parts' side asks for it)
        k = 0
        for w in re.findall(r"[A-Za-z'’]+", LN[sec][i]):
            if k < len(v): v[k]["word_start"] = True
            k += len(SL.syllables(w, []))
    kinds = {f["section"]: f["kind"] for f in design["form"]}
    rec = dict(title=lyric["title"], metre=design["metre"], bar=E.BAR, beats=E.BEATS, tempo=design.get("tempo"), dynamics=design.get("dynamics"), form=[[n, len(b)] for n, b in spec["form"]], chords={n: b for n, b in spec["form"]},
                melody=dict(made=N, survivors=r["survivors"], deaths=r["deaths"], stats=r["stats"], notes=ns, stressed_on_beat=r["pick"].get("stressed_on_beat")), spec=spec)
    ks_ = (design.get("key") or {}).get("start"); st_ = next((t for t in (design.get("tempo") or []) if isinstance(t, dict) and t.get("from") == "start"), None)      # 749.308 (10 Dec): the record carries its own key and bpm (the printing tools and oh_measures read them), from the design, as marks_from_design.normalise fills them
    if ks_:
        m_ = re.match(r"^([A-G])(?:[- ]?(flat|sharp|b|#))?\s*(major|minor|m)?$", ks_.strip(), re.I)
        if m_:
            acc_ = {"flat": "b", "b": "b", "sharp": "#", "#": "#"}.get((m_.group(2) or "").lower(), ""); mn_ = (m_.group(3) or "").lower() in ("minor", "m"); nm_ = m_.group(1).upper() + acc_
            pc_ = ({"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[nm_[0]] + (1 if acc_ == "#" else -1 if acc_ == "b" else 0)) % 12
            rec["key"] = dict(key=nm_ + ("m" if mn_ else ""), tonic_midi=60 + pc_, mode="minor" if mn_ else "major", turns=(design.get("key") or {}).get("turns", []))
    if st_:
        bpm_ = (st_.get("dotted_quarter") or (round(st_["quarter"] * 2 / 3) if st_.get("quarter") else None)) if design["metre"] == "6/8" else (st_.get("quarter") or st_.get("bpm"))
        if bpm_: rec["bpm"] = bpm_
    rec["design_judge"] = judged; rec["pool"] = [dict(fp=c["fp"], charge=c["charge"], notes=[[n["on"], n["dur"], n["p"]] for n in c["notes"]]) for c in E._pool] if keep else None
    rec["form"] = [[n, kinds[n], len(b)] for n, b in spec["form"]]; rec["chords"] = {n: [c if isinstance(c, str) else " ".join(c) for c in b] for n, b in spec["form"]}
    if design.get("players"):
        import parts as PT; rec["parts"], rec["parts_honoured"] = PT.write(rec, design)
    return rec
if __name__ == "__main__":
    L = json.load(open(sys.argv[1])); D = json.load(open(sys.argv[2])); N_ = int(sys.argv[4]) if len(sys.argv) > 4 else 1000
    if len(sys.argv) > 5: D.update(json.load(open(sys.argv[5])))      # an overlay: entries the design's form does not yet carry
    rec = run(L, D, N_, judge=os.environ.get("DESIGN_JUDGE", "1") != "0", keep=os.environ.get("DESIGN_POOL", "0") == "1")
    if rec.get("pool"): json.dump(dict(bar=rec["bar"], lines=[[n["sec"], n["line"]] for n in rec["melody"]["notes"]], pool=rec.pop("pool")), open(sys.argv[3].replace(".song.json", "") + ".pool.json", "w"))
    rec.pop("pool", None)
    json.dump(rec, open(sys.argv[3], "w"), indent=1, default=float); print("survivors", rec.get("melody", rec).get("survivors"), "deaths", rec.get("melody", rec).get("deaths"))
