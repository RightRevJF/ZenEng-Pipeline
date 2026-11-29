"""marks_from_design.py: the printed marks of a song, from its design entries, placed by lib/luthier/design.py's where().

The design file (songs/DESIGN_FORM.md) and the spec-route record place tempo, loud and soft, the key turn and the
silences by section, line and word. The engraver, songbook writer and number chart print by bar and tick. This module
turns the one into the other through design.where(), the one shared resolver, so the printed page and the engine
cannot disagree about where a thing falls. It writes nothing into the record; it returns a copy for printing.

    normalise(rec, design=None) -> a copy of rec with: form as [name, kind, bars]; key; bpm; parts (empty if none);
                                    marks {key, tempo, dynamics, silence, text} by bar (from 1) and "at" ticks
Explicit rec["marks"] entries are kept and win over the derived ones. Anything design.where() cannot place stops
with its DesignError: a mark is never dropped quietly.
"""
import copy, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib", "luthier"))
import design as D                                                     # noqa: E402

KIND = [("verse", "verse"), ("refrain", "chorus"), ("chorus", "chorus"), ("pre", "prechorus"), ("bridge", "bridge"),
        ("intro", "intro"), ("interlude", "instrumental"), ("break", "instrumental"), ("turn", "instrumental"),
        ("coda", "outro"), ("outro", "outro")]
def _kind(name):
    n = name.lower()
    return next((k for w, k in KIND if n.startswith(w)), "section")
def _keyname(words):
    """'D minor' -> 'Dm'; 'B-flat major' -> 'Bb'; 'Dm' and 'D' pass through"""
    w = words.strip()
    m = re.match(r"^([A-G])(?:[- ]?(flat|sharp|b|#|♭|♯))?\s*(major|minor|m)?$", w, re.I)
    if not m: raise D.DesignError(f"key not understood: {words!r}")
    acc = {"flat": "b", "b": "b", "♭": "b", "sharp": "#", "#": "#", "♯": "#"}.get((m.group(2) or "").lower(), "")
    return m.group(1).upper() + acc + ("m" if (m.group(3) or "").lower() in ("minor", "m") else "")

def _tempo_bpm(t, metre):
    """a design tempo entry's speed in the record's beat (the dotted quarter in 6/8, else the quarter)"""
    if metre == "6/8":
        if t.get("dotted_quarter"): return t["dotted_quarter"]
        if t.get("quarter"): return round(t["quarter"] * 2 / 3)
    return t.get("quarter") or t.get("bpm")

def normalise(rec, design=None):
    R = copy.deepcopy(rec); design = design or {}
    R["form"] = [list(f) if len(f) == 3 else [f[0], _kind(f[0]), f[1]] for f in R["form"]]
    R.setdefault("parts", {})
    tempo = R.get("tempo") if isinstance(R.get("tempo"), list) else design.get("tempo", [])
    if "bpm" not in R:
        st = next((t for t in tempo if t.get("from") == "start"), None)
        if not st: raise D.DesignError("no tempo: the record has no bpm and no tempo entry from the start")
        R["bpm"] = _tempo_bpm(st, R["metre"])
    if "key" not in R:
        ks = (design.get("key") or {}).get("start")
        if not ks: raise D.DesignError("no key: the record has none and the design names no starting key")
        R["key"] = {"key": _keyname(ks)}
    B = R["bar"]
    M = {"key": [], "tempo": [], "dynamics": [], "silence": [], "text": []}   # (+ departures, departure_budget)
    def bar_of(pos): return D.where(pos, R)["bar"] + 1
    # the key turns
    for tn in (design.get("key") or {}).get("turns", []):
        M["key"].append({"bar": bar_of(tn["at"]), "key": _keyname(tn["to"])})
    # tempo after the start
    for t in tempo:
        if t.get("from") == "start": continue
        M["tempo"].append({"bar": bar_of(t["from"]), "bpm": _tempo_bpm(t, R["metre"]), "text": (t.get("mark") or "")[:1].upper() + (t.get("mark") or "")[1:]})
    # the last tempo mark, in the last section, that slows ("slower", "rit.", "rall."): a final slowing, shaped by F1
    if M["tempo"]:
        last = M["tempo"][-1]; last_sec_bar = sum(f[2] for f in R["form"][:-1]) + 1
        if last["bar"] >= last_sec_bar and re.search(r"slow|rit|rall", last.get("text", ""), re.I) and t.get("shape") != "step":
            last["shape"] = "rit"
    # loud and soft
    dyn = R.get("dynamics") if isinstance(R.get("dynamics"), list) else design.get("dynamics", [])
    for d in dyn:
        if d.get("mark") and "section" in d and "lines" not in d and "at" not in d:
            M["dynamics"].append({"bar": bar_of({"section": d["section"]}), "part": d.get("part", "all"), "mark": d["mark"]})
        elif "lines" in d and "section" in d:
            ch = d.get("change", "")
            a = D.where({"section": d["section"], "line": min(d["lines"])}, R)
            z = D.where({"section": d["section"], "line": max(d["lines"])}, R)
            hp = "cresc" if "cresc" in ch else ("dim" if ("dim" in ch or "fade" in ch) else None)
            if hp: M["dynamics"].append({"bar": a["bar"] + 1, "part": d.get("part", "all"), "hairpin": hp, "to_bar": (z["end"] - 1) // B + 1})
            else: M["text"].append({"bar": a["bar"] + 1, "text": ch})
        elif "at" in d and d.get("change"):
            M["text"].append({"bar": bar_of(d["at"]), "text": d["change"]})
    # silences
    for s in design.get("silences", []):
        if "at" in s: pos = s["at"]
        elif "between" in s: pos = {k: s["between"][k] for k in ("section", "line", "after_word") if k in s["between"]}
        else: raise D.DesignError(f"a silence with no place: {s!r}")
        w = D.where(pos, R); who = s.get("who", "band")
        ent = {"bar": w["bar"] + 1, "at": w["tick"] - w["bar"] * B, "bars": s.get("bars", 1), "who": who}
        if who == "band" and str(s.get("chord", "")).upper().replace(".", "").startswith("NC"):
            ent["nc"] = True                              # the band silent: the bar is printed N.C. over the record's (implied) chord
        if who != "band":
            names = [x.strip() for x in re.split(r",| and ", who) if x.strip()]
            lead = (", ".join(names[:-1]) + " and " + names[-1]) if len(names) > 1 else names[0]
            txt = (s.get("band") or "").strip()
            if txt and not txt.lower().startswith("the "): txt = "the band " + txt
            ent["text"] = (f"{lead} rest" + ("s" if len(names) == 1 else "")) + (f"; {txt}" if txt else "")
        M["silence"].append(ent)
    # departures (songs/DESIGN_FORM.md `departures`, the Departure Cost Framework's terms): placed for printing
    dep = design.get("departures") or {}
    DP = []
    for kind, key in (("chosen", "chosen"), ("grid", "grid_breaks")):
        for d in dep.get(key, []):
            ent = {"kind": kind, "id": d.get("id", ""), "dimension": d.get("dimension", "structural" if kind == "grid" else ""),
                   "what": d.get("what") or d.get("menu", ""), "why": d.get("why", ""), "price": d.get("price"), "row": d.get("row", "")}
            if d.get("at"):
                w = D.where(d["at"], R); ent["bar"] = w["bar"] + 1
                if d["at"].get("word"): ent["word"] = d["at"]["word"]
            DP.append(ent)
    if dep:
        M["departures"] = DP
        ty = dep.get("type") or {}; bu = dep.get("budget") or {}; sp = dep.get("spent") or {}
        tr = ty.get("transition") or (bu.get("transition") if isinstance(bu.get("transition"), dict) else None)
        M["departure_budget"] = {"type": ty.get("primary"), "secondary": ty.get("secondary"), "architecture": ty.get("architecture"),
                                 "transition_bar": (D.where(tr, R)["bar"] + 1) if tr else None,
                                 "transition_word": tr.get("word") if tr else None,
                                 "before": bu.get("before"), "after": bu.get("after"),
                                 "total": bu.get("total"), "per_moment": bu.get("per_moment"),
                                 "spent": sp.get("total"), "left": sp.get("left"), "spent_by_part": sp.get("by_draft") or sp.get("by_part"),
                                 "profile": [{"feature": x.get("feature"), "end": x.get("end"), "why": x.get("why", "")} for x in dep.get("profile_departures", [])]}
    old = R.get("marks") or {}
    R["marks"] = {k: (old.get(k) if old.get(k) else v) for k, v in M.items()}
    return R

if __name__ == "__main__":
    import json
    rec = json.load(open(sys.argv[1])); des = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
    print(json.dumps(normalise(rec, des)["marks"], indent=1, ensure_ascii=False))
