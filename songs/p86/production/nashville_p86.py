"""The Luthier Who Could Not Hear (song 76), full production -- the number chart: C major (1 = C), verse 6 and the outro in D (1 = D);
6/8, dotted quarter = 60; one cell a bar. HTML -> PDF, letter landscape. Adapted from song 52's nashville_p62.py."""
import asyncio, pickle, collections, os
H = os.path.dirname(os.path.abspath(__file__))
REC = pickle.load(open(H + "/out/song_record.pkl", "rb"))
BARS = REC["bars"]
RN_C = {"C": "1", "D": "2", "E": "3", "F": "4", "G": "5", "A": "6", "B": "7", "Bb": "♭7", "F#": "♯4", "C#": "♯1", "G#": "♯5"}
RN_D = {"D": "1", "E": "2", "F#": "3", "G": "4", "A": "5", "B": "6", "C#": "7", "C": "♭7"}
RN = RN_C
QN = {"": "", "m": "m", "7": "(7)", "m7": "m7", "add9": "add9", "sus4": "sus4", "maj7": "maj7", "m9": "m9", "7sus4": "(7sus4)"}
def num(c, rn=None):
    RN = rn or RN_C
    base, _, bs = c.partition("/"); rt_ = base[:2] if len(base) > 1 and base[1] in "#b" else base[:1]
    return RN[rt_] + QN[base[len(rt_):]] + (f"/{RN[bs]}" if bs else "")
def tq(s): return "♩. = 60" + (" · KEY D" if s in ("Verse 6", "Outro") else "")
FEEL = {"Intro": "Steel-string guitar alone, fingerpicked: bass note on the beat, the chord's upper notes between",
        "Verse 1": "Guitar and voice only. Two bars a line, eight lines",
        "Verse 2": "Double BASS in (root on 1, a step toward the next chord on 4). Guitar's picking climbs and turns",
        "Verse 3": "CELLO in, long notes every other bar. Colour: 3 becomes 3(7) (E7) where marked, 2m7, 5(7)",
        "Verse 4": "HUSH: guitar and bass OUT. Soft held piano and cello. Major sevenths (1maj7, 4maj7)",
        "Interlude": "FIDDLE plays verse 4's last four lines, an octave up. Guitar and bass back; piano high from bar 5",
        "Verse 5": "Guitar, bass, piano on the beats. Fiddle answers at the end of each line. Harmony \u201cooh\u201d on lines 5 to 8",
        "Turn": "5(7sus4) to 5(7) OF THE NEW KEY (A7sus4, A7): the lift's doorway. Strummed",
        "Verse 6": "UP A WHOLE STEP: NEW KEY D. Fullest. Strummed guitar, piano on the beats, bass, cello countermelody, fiddle long notes. Harmony on every line",
        "Outro": "In D. Fiddle plays the last line's tune; guitar softer each bar; last bar 1, let it ring"}
def rows(cells, w=8): return "".join("<tr>" + "".join(f"<td>{c}</td>" for c in cells[i:i + w]) + "</tr>" for i in range(0, len(cells), w))
body = ""; b = 0
for s, nb, st, mets, mv in REC["plan"]:
    rng = range(b, b + nb)
    cells = []
    for bi in rng:
        x = BARS[bi]; met = x["meter"]; tag = "" if met in ("4/4", "6/8") else f"<sup>{met}</sup>"
        rn = RN_D if s in ("Turn", "Verse 6", "Outro") else RN_C
        cells.append((num(x["chord"], rn) if x["chord"] == x["chord2"] else num(x["chord"], rn) + " " + num(x["chord2"], rn)) + tag)
    mc = collections.Counter(mets); mtxt = " · ".join(f"{v}×{k}" for k, v in mc.items())
    lab = f"""<div class="lab"><span class="name">{s.upper()}</span> <span class="bars">{nb}</span><div class="bar">bars {b + 1}–{b + nb} · {tq(s)}</div></div>"""
    body += f"""<div class="sec">{lab}<table class="nums">{rows(cells)}</table><div class="drum">{FEEL[s]}</div></div>"""
    b += nb
secs = REC["seconds"]
doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body {{ font-family: 'DejaVu Sans', Arial, sans-serif; color: #111; }}
.hdr {{ border-bottom: 2px solid #111; padding-bottom: 4px; margin-bottom: 8px; }}
.hdr h1 {{ font-size: 17pt; margin: 0; }} .hdr .meta {{ font-size: 9.5pt; font-weight: bold; }} .hdr .cred {{ font-size: 8.5pt; color: #444; }}
.sec {{ break-inside: avoid; margin-bottom: 5px; display: grid; grid-template-columns: 1.5in 6.1in 1fr; gap: 12px; border-bottom: 0.5px solid #bbb; padding-bottom: 5px; align-items: start; }}
.lab .name {{ font-weight: bold; font-size: 10pt; }} .lab .bars {{ display: inline-block; border: 1.5px solid #111; border-radius: 3px; padding: 0 4px; font-size: 8.5pt; }}
.lab .bar {{ font-size: 7.5pt; color: #555; }} .nums2 {{ font-size: 11pt; font-weight: bold; }}
table.nums {{ border-collapse: collapse; }} table.nums td {{ width: 0.74in; white-space: nowrap; height: 0.2in; border-left: 1.5px solid #111; padding-left: 5px; font-size: 10.5pt; font-weight: bold; }}
table.nums td sup {{ font-size: 6.5pt; font-weight: normal; color: #444; }}
table.nums tr td:last-child {{ border-right: 1.5px solid #111; }}
.drum {{ font-size: 7.8pt; line-height: 1.2; }} .foot {{ font-size: 8pt; border-top: 1px solid #555; margin-top: 6px; padding-top: 4px; line-height: 1.35; }}
</style></head><body>
<div class="hdr"><h1>The Luthier Who Could Not Hear</h1>
<div class="meta">♩. = 60 &nbsp;·&nbsp; KEY: C major, VERSE 6 IN D &nbsp;·&nbsp; 6/8, IN TWO &nbsp;·&nbsp; FEEL: folk story ballad, flowing &nbsp;·&nbsp; {int(secs // 60)}:{int(round(secs % 60)):02d}</div>
<div class="cred">Words and music: Jason Bryant · full production · 2026</div></div>
{body}
<div class="foot"><b>Numbers.</b> Verses 1 to 5 in C: 1 = C, 2m = Dm, 3m = Em, 3(7) = E7, 4 = F, 5 = G, 6m = Am; 1/3 = C/E. The turn is written in the new key (5 = A). Verse 6 and the outro in D: 1 = D, 2m = Em, 3m = F♯m, 4 = G, 5 = A, 6m = Bm; 1/3 = D/F♯. Two numbers in a cell split the bar: a beat each. One cell is one bar of 6/8: two beats. Every sung line is two bars.</div>
</body></html>"""
open(H + "/out/nashville.html", "w").write(doc)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b_ = await p.chromium.launch(); pg = await b_.new_page(); await pg.set_content(doc); await pg.wait_for_timeout(300)
        await pg.pdf(path=H + "/out/The Luthier Who Could Not Hear (full production) - Nashville chart.pdf", format="Letter", landscape=True, margin=dict(top="0.35in", bottom="0.3in", left="0.4in", right="0.4in"), scale=0.86, print_background=True)
        await b_.close()
asyncio.run(main()); print("ok")
