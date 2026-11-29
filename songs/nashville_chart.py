"""nashville_chart.py: the general Nashville chart. A song record plus its approved arrangement plan in, a one-page
landscape chart out (PDF), to songs/STANDARD_finished_song.md: a row per section (name, bar count, metre and key,
first bar), the numbers bar by bar with small notes (who comes in, the silent bar, the top note), the band's notes for
the section, and a footer with the numbering key, the voice range and the anchors. Every number is read from the
record's chords; every note from the plan.

Usage: python3 songs/nashville_chart.py <record.song.json> <plan.json> <outdir> [--edition "label"] [--voice "Alto"]
"""
import json, os, re, sys, argparse, subprocess, html
ap = argparse.ArgumentParser()
ap.add_argument("record"); ap.add_argument("plan"); ap.add_argument("outdir"); ap.add_argument("--edition", default=""); ap.add_argument("--voice", default="Voice")
ap.add_argument("--editions", default="", help='voice editions, e.g. "lower voice:-3" (the numbers stay; 1 moves)')
ap.add_argument("--marks", help="marks.json if the record has no 'marks' yet")
ap.add_argument("--transpose", type=int, default=0, help="a voice edition: the whole record moved by N semitones (as engrave_song.py --transpose)")
ap.add_argument("--title", default="", help="the title to print in place of the record's (e.g. a version: \"... V3\")")
ap.add_argument("--design", help="the song's design.json (as engrave_song.py --design)")
A = ap.parse_args()
R = json.load(open(A.record))
if A.marks: R["marks"] = json.load(open(A.marks))
def _needs_norm(R):
    return ("key" not in R or "bpm" not in R or "parts" not in R or any(len(f) == 2 for f in R["form"])
            or isinstance(R.get("tempo"), list) or isinstance(R.get("dynamics"), list))
if A.design or _needs_norm(R):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from marks_from_design import normalise
    R = normalise(R, json.load(open(A.design)) if A.design else None)
if A.transpose:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from record_tools import transpose_record
    R = transpose_record(R, A.transpose)
P = json.load(open(A.plan)); os.makedirs(A.outdir, exist_ok=True)
TITLE = (A.title or R["title"]) + (f" ({A.edition})" if A.edition else "")
KEY = R["key"]["key"]; MINOR = KEY.endswith("m")
_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def pc(r): return (_PC[r[0]] + {"b": -1, "#": 1, "": 0}[r[1:2] if len(r) > 1 and r[1] in "b#" else ""]) % 12
TON = pc(KEY.rstrip("m"))
MARKS = R.get("marks") or {}
KEYS_AT = [(1, KEY)] + sorted((int(m["bar"]), m["key"]) for m in MARKS.get("key", []))
TEMPI = {int(t["bar"]): t for t in MARKS.get("tempo", [])}
def key_at_bar(b):
    k = KEY
    for bb, kk in KEYS_AT:
        if b >= bb: k = kk
    return k
def kname(k): return k.rstrip("m").replace("b", "♭").replace("#", "♯") + (" minor" if k.endswith("m") else " major")
NUM = {0: "1", 1: "♭2", 2: "2", 3: "♭3", 4: "3", 5: "4", 6: "♯4", 7: "5", 8: "♭6", 9: "6", 10: "♭7", 11: "7"}
def number(ch, bar=1):
    if ch.upper().replace(".", "") in ("NC", "N/C"): return "N.C."
    TON = pc(key_at_bar(bar).rstrip("m"))
    m = re.match(r"^([A-G][b#]?)(.*?)(?:/([A-G][b#]?))?$", ch); root, q, bass = m.group(1), m.group(2), m.group(3)
    n = NUM[(pc(root) - TON) % 12]
    q = {"m": "m", "": "", "7": "⁷", "maj7": "△7", "m7": "m⁷", "sus4": "sus", "sus2": "sus2", "dim": "°", "add9": "add9"}.get(q, q)
    return n + q + (f"/{NUM[(pc(bass) - TON) % 12]}" if bass else "")
FORM = R["form"]; S0, t = {}, 0
for n, k, b in FORM: S0[n] = t; t += b
NB = t; BPM = R["bpm"]; MET = R["metre"]
secs = 2 * 60.0 / BPM * NB if MET == "6/8" else (3 if MET == "3/4" else 4) * 60.0 / BPM * NB
if TEMPI:
    _per, cur, secs = secs / NB, BPM, 0.0
    for b in range(1, NB + 1):
        if b in TEMPI and TEMPI[b].get("bpm"): cur = TEMPI[b]["bpm"]
        secs += _per * BPM / cur
mins = f"{int(secs // 60)}:{int(round(secs % 60)):02d}"
tempo = f"♩. = {BPM}" if MET == "6/8" else f"♩ = {BPM}"
if not P.get("sections") and A.design:          # no plan: each section's players and jobs from the design
    _D = json.load(open(A.design)); _ss = []
    for n_, k_, b_ in FORM:
        pl = []
        for pp_ in _D.get("players", []):
            w_ = list(dict.fromkeys(j.get("job", "").replace("_", " ") for j in pp_.get("jobs", [])
                                    if n_ in j.get("sections", []) and j.get("job") not in ("silent", "")))
            if w_: pl.append([pp_["name"], ", ".join(w_)])
        _ss.append({"section": n_, "players": pl})
    P = dict(P, sections=_ss)
PS = {s["section"]: s for s in P["sections"]}; order = [s["section"] for s in P["sections"]]; STOP = P.get("stop")
mel = R["melody"]["notes"]; hi = max(n["midi"] for n in mel); lo = min(n["midi"] for n in mel)
PN = ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"]
def nm(p): return f"{PN[p % 12]}{p // 12 - 1}"
top = next(n for n in mel if n["midi"] == hi); top_bar = top["on"] // R["bar"] + 1
def players(s): return [a for a, _ in PS.get(s, {}).get("players", [])]
def short(a): return {"acoustic guitar": "GTR", "electric guitar": "E.GTR", "harmony voice": "HARM", "brushes": "BRUSHES"}.get(a, a.upper())
rows = []
for i, (n, k, b) in enumerate(FORM):
    a = S0[n] + 1; now = players(n); prev = players(FORM[i - 1][0]) if i else []
    new = [x for x in now if x not in prev]; gone = [x for x in prev if x not in now]
    cells = []
    for j, c in enumerate(R["chords"][n]):
        bar = a + j; small = []
        if j == 0 and i == 0: small.append(" ".join(short(x) for x in now))
        elif j == 0 and new: small.append("+ " + " ".join(short(x) for x in new))
        elif j == 0 and gone and len(now) == 1: small.append(short(now[0]) + " ALONE")
        if STOP and bar == STOP["bar"]: small.append("SILENT")
        for x in MARKS.get("silence", []):
            if int(x["bar"]) == bar and not (STOP and bar == STOP["bar"]):
                who = x.get("who", "band"); small.append("SILENT" if who == "band" else who.upper().replace(" AND ", ", ") + " REST")
        if bar == top_bar: small.append(nm(hi))
        if j and any(bb == bar for bb, _ in KEYS_AT[1:]): small.append("→ " + kname(key_at_bar(bar)).upper())
        for d_ in MARKS.get("departures", []):
            if d_.get("kind") == "grid" and d_.get("bar") == bar: _m = re.search(r"(\d+)[- ]bar", d_["what"]); small.append(f"+{_m.group(1)} BAR{'S' if _m.group(1) != '1' else ''}" if _m else "GRID")
        if bar in TEMPI: small.append((TEMPI[bar].get("text") or "TEMPO").upper() + (f" {TEMPI[bar]['bpm']}" if TEMPI[bar].get("bpm") else ""))
        nums = " ".join(number(x, bar) for x in c.split())
        if any(x.get("nc") and int(x["bar"]) <= bar < int(x["bar"]) + int(x.get("bars", 1)) for x in MARKS.get("silence", [])):
            nums = "N.C."
        cells.append(f'<div class="bar">{html.escape(nums)}' + (f'<span class="sm">{html.escape(" ".join(small))}</span>' if small else "") + "</div>")
    ways = "; ".join(f"{x} {w}" for x, w in PS.get(n, {}).get("players", []))
    _dirs = [f"bar {x['bar']}: {x['text']}" for x in sorted(MARKS.get("silence", []) + MARKS.get("text", []), key=lambda x: int(x["bar"]))
             if x.get("text") and a <= int(x["bar"]) < a + b]
    if _dirs: ways = (ways + ". " if ways else "") + "; ".join(_dirs)
    rows.append(f'<tr><td class="sec"><b>{html.escape(n.upper())}</b> <span class="box">{b}</span><br><i>{MET} · {html.escape(kname(key_at_bar(a)))}</i><br><span class="bn">bar {a}</span></td>'
                f'<td class="bars"><div class="grid">{"".join(cells)}</div></td><td class="note">{html.escape(ways[:1].upper() + ways[1:])}</td></tr>')
keyname = KEY.rstrip("m").replace("b", "♭").replace("#", "♯") + (" minor" if MINOR else " major")
foot = (f"<b>Numbers.</b> {keyname} (1 = {KEY.rstrip('m').replace('b', '♭')}): m = minor, a space between two numbers splits the bar. "
        f"<b>Voice.</b> {A.voice}, {nm(lo)}–{nm(hi)}; the top note on “{top['text']}” (bar {top_bar}). "
        + (f"<b>Anchors:</b> bar {STOP['bar']} the band silent, before {STOP['before']}. " if STOP else ""))
if A.editions:
    _N = ["C", "D♭", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"]
    _kr = KEY.rstrip("m"); _kpc = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[_kr[0]] + {"b": -1, "#": 1, "": 0}[_kr[1:]]
    eds = []
    for ed in A.editions.split(","):
        lab, n_ = ed.rsplit(":", 1); n_ = int(n_)
        k2 = _N[(_kpc + n_) % 12]
        pn = (["C", "D♭", "D", "E♭", "E", "F", "G♭", "G", "A♭", "A", "B♭", "B"] if ("♭" in k2 or k2 == "F")
              else ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"])
        en = lambda p: f"{pn[p % 12]}{p // 12 - 1}"
        eds.append(f"{lab}, 1 = {k2} ({en(lo + n_)}–{en(hi + n_)})")
    foot += "<b>Editions</b> (the same numbers): " + "; ".join(eds) + "."
ZOOM = 1.0 if NB <= 112 else round(max(0.62, 112 / NB), 2)
doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@page {{ size: letter landscape; margin: 0.45in; }}
body {{ zoom: {ZOOM}; font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 8.5pt; color: #111; }}
h1 {{ font-size: 17pt; margin: 0; }} .sub {{ font-size: 9pt; margin: 2px 0 6px; }}
table {{ border-collapse: collapse; width: 100%; border-top: 2px solid #111; }}
td {{ border-bottom: 0.5px solid #999; vertical-align: top; padding: 3px 4px; }}
td.sec {{ width: 15%; }} td.bars {{ width: 55%; }} td.note {{ width: 30%; font-size: 7.5pt; }}
.box {{ border: 1px solid #111; border-radius: 3px; padding: 0 3px; font-size: 8pt; }}
.bn {{ color: #555; font-size: 7.5pt; }}
.grid {{ display: grid; grid-template-columns: repeat(8, 1fr); }} .bar {{ border-left: 1.5px solid #111; padding: 0 4px; margin: 1px 0; font-weight: bold; }}
.sm {{ font-size: 6pt; font-weight: normal; margin-left: 3px; letter-spacing: 0.3px; }}
.foot {{ margin-top: 6px; font-size: 7.5pt; }}
</style></head><body>
<h1>{html.escape(TITLE)}</h1>
<div class="sub"><b>{MET}, {tempo}</b> · KEY: {html.escape("; ".join([keyname] + [f"{kname(k)} from bar {b}" for b, k in KEYS_AT[1:]]))} · {NB} bars · {mins}<br>Words and music: Jason Bryant</div>
<table>{''.join(rows)}</table><div class="foot">{foot}</div></body></html>"""
slug = re.sub(r"[^A-Za-z0-9]+", "_", TITLE).strip("_")
hp = os.path.join(A.outdir, slug + "_nashville.html"); open(hp, "w").write(doc)
pdf = os.path.join(A.outdir, slug + "_Nashville_chart.pdf")
code = f"""
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://{os.path.abspath(hp)}'); pg.pdf(path='{os.path.abspath(pdf)}', format='Letter', landscape=True, print_background=True, prefer_css_page_size=True); b.close()
"""
subprocess.run([sys.executable, "-c", code], check=True)
n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
print("written", pdf, f"({n} page{'s' if n != 1 else ''})")
