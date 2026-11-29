"""arrange.py (749.283, a trial; nothing calls it unless asked): the arrangement plan, proposed in plain words for the writer to approve.

    import arrange; P = arrange.plan(rec, genre="folk", lead="guitar"); print(arrange.words(P))

The plan is reasoned from the song's own shape; no table of songs is read. Each sung section gets an energy from its kind, how many times
that kind has come before, and its place in the song. Each instrument has a threshold of energy at which it joins and a way of playing that
grows with the energy. The thresholds and palettes below are rules of this module, stated as rules, for the writer to change.
"""
KIND = dict(intro=0.45, verse=0.60, pre=0.72, chorus=0.85, bridge=0.55, solo=0.75, turn=0.65, outro=0.45)
RISE = 0.07          # each return of a kind sits this much higher than the last
PALETTE = {
    "folk": [("acoustic guitar", 0.0, "fingerpicked", "strummed"), ("bass", 0.62, "roots on the beat", "roots and walk-ups into the changes"),
             ("fiddle", 0.70, "long notes under the voice", "answers at the line ends"), ("harmony voice", 0.78, "on the last line", "on every line"),
             ("piano", 0.84, "chords at the bar's start", "chords and a moving right hand"), ("brushes", 0.74, "on the beats", "a full pattern with a fill into the next section")],
    "pop": [("piano", 0.0, "chords, one to a bar", "moving eighths"), ("bass", 0.62, "roots on the bar's start", "a moving line"),
            ("drums", 0.66, "cross-stick and kick", "full kit with a fill into the next section"), ("electric guitar", 0.76, "held chords", "a driving figure"),
            ("harmony voice", 0.82, "on the title line", "on every line"), ("strings", 0.90, "long notes", "a counter-line above the voice")],
}
PALETTE["rock"] = PALETTE["pop"]; PALETTE["country"] = PALETTE["folk"]
def plan(rec, genre="pop", lead=None):
    pal = PALETTE.get(genre, PALETTE["pop"]); form = rec["form"]; seen = {}; out = []; sung = [i for i, f in enumerate(form) if f[1] in ("verse", "chorus", "pre", "bridge")]
    only_verses = not any(f[1] == "chorus" for f in form); nv = sum(1 for f in form if f[1] == "verse"); bar0 = 0
    for i, (name, kind, bars) in enumerate(form):
        k = seen.get(kind, 0); seen[kind] = k + 1
        e = KIND.get(kind, 0.6) + (RISE * k if kind in ("verse", "chorus", "pre") else 0.0)
        if only_verses and kind == "verse":      # a song of verses alone: the build is the arrangement's. It climbs to the verse before the last, and the last verse is brought back down to the voice and one instrument
            e = 0.50 + 0.42 * k / max(1, nv - 2) if k < nv - 1 else 0.52
        if sung and i == sung[-1] and not only_verses: e += RISE
        e = round(min(1.0, e), 2); who = []
        for inst, th, low, high in pal:
            if kind in ("intro", "outro") and th > 0.0 and not (kind == "outro" and inst == pal[2][0]): continue
            if e >= th: who.append((inst, high if e >= (th + 0.16 if th > 0.0 else 0.72) else low))      # the lead instrument plays its fuller way from 0.72
        out.append(dict(section=name, kind=kind, bars=[bar0 + 1, bar0 + bars], energy=e, players=who)); bar0 += bars
    stop = None
    if sung:      # one stop: the band silent for the bar before the song's highest sung section, so its entry lands
        top = max((x for x in out if x["kind"] in ("verse", "chorus", "pre", "bridge")), key=lambda x: (x["energy"], x["bars"][0]))
        if top["bars"][0] > 1: stop = dict(bar=top["bars"][0] - 1, before=top["section"])
    return dict(title=rec["title"], genre=genre, sections=out, stop=stop)
def words(P):
    L = [f"{P['title']}: the arrangement proposed ({P['genre']})", ""]; prev = set()
    for s in P["sections"]:
        now = [a for a, _ in s["players"]]; new = [a for a in now if a not in prev]; gone = [a for a in prev if a not in now]
        t = f"{s['section']} (bars {s['bars'][0]} to {s['bars'][1]}; energy {s['energy']}): " + "; ".join(f"{a} {b}" for a, b in s["players"])
        if new and prev: t += ". In: " + ", ".join(new)
        if gone: t += ". Out: " + ", ".join(gone)
        L.append(t + "."); prev = set(now)
    if P["stop"]: L += ["", f"One stop: the band is silent for bar {P['stop']['bar']}, the bar before {P['stop']['before']}."]
    return "\n".join(L)
if __name__ == "__main__":
    import json, sys
    r = json.load(open(sys.argv[1])); print(words(plan(r, sys.argv[2] if len(sys.argv) > 2 else "pop")))
