import copy
import copy
import json
from docx import Document
from docx.table import Table

d = Document("Luthier_v53.docx")
P = d.paragraphs


def set_text(par, new):
    runs = par.runs
    if not runs: par.add_run(new); return
    runs[0].text = new
    for r in runs[1:]: r.text = ""


def sub(par, old, new):
    if old not in par.text: raise SystemExit(f"not found: {old!r} in {par.text[:60]!r}")
    for r in par.runs:
        if old in r.text: r.text = r.text.replace(old, new); return
    set_text(par, par.text.replace(old, new))


def set_cell(cell, new):
    set_text(cell.paragraphs[0], new)
    for extra in cell.paragraphs[1:]: set_text(extra, "")


def find_par(pred):
    for i, p in enumerate(d.paragraphs):
        if pred(p): return i
    raise SystemExit("paragraph not found")


def tbl_by_first(label):
    for t in d.tables:
        try:
            if t.rows[1].cells[0].text.strip() == label: return t
        except Exception: continue
    raise SystemExit(f"table not found: {label}")


H1 = next(p.style for p in P if p.style.name == "Heading 1")
H2 = next(p.style for p in P if p.style.name == "Heading 2")
BODY = P[find_par(lambda p: p.text.startswith("Information Content (IC) is how surprising"))].style


def before(anchor, text, style=BODY, lead=None):
    p = anchor.insert_paragraph_before("", style=style)
    if lead: p.add_run(lead).bold = True
    p.add_run(text); return p


def fill_table(T, rows):
    while len(T.rows) > 1: T._tbl.remove(T.rows[-1]._tr)
    hdr = T.rows[0]
    while len(hdr.cells) < len(rows[0]): hdr._tr.append(copy.deepcopy(hdr.cells[-1]._tc))
    while len(hdr.cells) > len(rows[0]): hdr._tr.remove(hdr.cells[-1]._tc)
    grid = T._tbl.tblGrid
    while len(grid) < len(rows[0]): grid.append(copy.deepcopy(grid[-1]))
    while len(grid) > len(rows[0]): grid.remove(grid[-1])
    for ci, v in enumerate(rows[0]): set_cell(hdr.cells[ci], v)
    for r in rows[1:]:
        T._tbl.append(copy.deepcopy(hdr._tr)); cells = T.rows[-1].cells
        for ci, v in enumerate(r):
            set_cell(cells[ci], v)
            for pp in cells[ci].paragraphs:
                for run in pp.runs: run.bold = False
                pp.style = BODY if ci else pp.style


def table_before(anchor, rows):
    src = tbl_by_first("β_pitch")
    tbl = copy.deepcopy(src._tbl); anchor._p.addprevious(tbl)
    fill_table(Table(tbl, anchor._parent), rows)


def after_par(prefix, paras):
    P_ = d.paragraphs
    i = next((k for k, p in enumerate(P_) if p.text.strip().startswith(prefix)), None)
    if i is None: raise SystemExit("after_par anchor missing: " + prefix)
    if P_[i].style.name.startswith("Heading"):
        j = i + 1
        while j < len(P_) and not P_[j].style.name.startswith("Heading"): j += 1
    else: j = i + 1
    anc = P_[j]
    for text, lead in paras: before(anc, text, BODY, lead)











sub(P[find_par(lambda p_: p_.text.strip() == "Luthier v53")], "Luthier v53", "Luthier v54")
sub(P[find_par(lambda p_: p_.text.strip().startswith("LUTHIER — VERSION 53"))], "LUTHIER — VERSION 53", "LUTHIER — VERSION 54")
for p_ in d.paragraphs:
    t = p_.text
    for x, y in (("210 Windows", "211 Windows"), ("Windows 1–210", "Windows 1–211"), ("210 scientific research windows", "211 scientific research windows")):
        if x in t: sub(p_, x, y)
vh = d.tables[0]; last = vh.rows[-1]
vh._tbl.append(copy.deepcopy(last._tr)); row = vh.rows[-1]
set_cell(row.cells[0], "v225 (Luthier v54)")
set_cell(row.cells[1], "THE DESIGN ROUTE, A SETBACK, AND WHAT THE PAPER ALREADY KNEW. No change to the engine's notes: every song record is as v53 left it, and everything below is off unless a switch is set. Between 29 November and 9 December a design layer was built as a trial (a design beside the lyric, honoured entry by entry; song 32's design honoured in all 63 rows). On that route the maintainer then added, without reading what the paper already held, a line-writer of his own that took the tunes outside Module 0.4's bands (steps 0.61 to 0.71 of intervals and leaps 0.01 to 0.04, against 0.394 to 0.578 and 0.087 to 0.195), a private judge, two checklist items Window 196 had struck, and a pick of the build furthest from its pool. All four are withdrawn. The route was put back under the paper's judge (Module 0.4's bands, the old search's deaths, the composite ranking the survivors, as 27.22 amended has it) and wrote a reading the composite put at 0.896 against the original song 32's 0.880; an outside rater marked it 5.5. Read whole, with every verse and its refrain and with the parts, no measure the paper holds tells that reading from the original: their accompaniments are the same in 473 of 478 piano events and 46 of 46 string events, and the original was never rated. A known-answers table of the six songs with outside marks found 28 of 29 measures unable to order them. This is Windows 90, 101 and 177 and Module 27.36 found again, and the window says so. What is new: a reading of whole records with their parts; a set of named damages, the paper's three override faults among them; the songwriting session's judgement written as 52 rules with a reason each, ten of them corrected by the paper's own audits, the rules for the parts and the turn unaudited; and four fixes, 968 to 971, the third of which binds the maintainer's seat to search the paper, with its amendments, before anything is built. The writer's end is recorded as he gave it: the aim is to find how to write great music, not to be like kept songs. Window 211; 27.135; Tables HW, HX.")
after_par("27.134", [
    (" Fixes 968 to 971 (Window 211; Tables HW, HX; studies/production, studies/framework). No fix changes a note; all code named here is off unless its switch is set. 968, THE DESIGN ROUTE CALLS THE PAPER'S JUDGE: a build made from a design (design.json beside the lyric; lib/luthier/design_spec.py) is drawn by the engine's stock draw under the design's pins, plant, shapes, silences and declared summit, with the old search's per-line deaths applied where a line is drawn (no leap over a fifth and no tritone inside a line the design has not written; the peak not on an unstressed syllable; not within a tone); the finished build passes the design's ranges and declared clauses (27.22 amended again: a design clause binds when the design declares it), the old search's deaths and the composite's five gates; Module 0.4's four bands are read as a floor; and the composite ranks the survivors (27.22 amended, fix 118). Still to build on this route: fix 134's floor (key words on chord tones in at least 40% of lines), the flags printed beside the top twenty, and the top twenty kept (113). Withdrawn and not to be set: the directed line and its figure (749.301 to 749.304b), the design judge's scores as a ranking, Part XII's struck items 5 and 6 as rules (Window 196), the pick furthest from the pool. 969, A READING THAT DECIDES IS READ ON THE WHOLE SONG AND ITS PARTS, OR SAYS ITS SCOPE: lib/luthier/whole_song.py reads the composite's terms on every verse with its refrain, Module 0.4's readings by section and whole, and each part by section; a figure quoted for a song names the sections it read, as 27.36 does for Table B and the composite. 970, THE SEAT SEARCHES THE PAPER FIRST: before the maintainer or any window proposes a measure, a rule or a claim about what the paper says, the indexes are searched (studies/framework/INDEX_module27.md, INDEX_windows.md) and the paragraph is read with every later amendment; a part is never quoted without them. 971, THE THREE TESTS, AND LIKENESS AS A FLOOR: a measure ranks or shapes a song only when it covers what it claims to judge, is right on known answers out of sample by a rule written first, and orders the engine's own known songs; a reading of likeness to kept songs may stop what is not a song and ranks nothing; a rule that shapes a song states what the notes do for the listener or the words, and is tested on a kind of song it did not come from.", "27.135"),
])
P = d.paragraphs
anchor = P[find_par(lambda p_: p_.text.strip().startswith("MODULE 0 EXTENSION") and p_.style.name.startswith("Heading"))]
def W(text, style=BODY, lead=None): return before(anchor, text, style, lead)
W("WINDOW 211: THE DESIGN ROUTE, A SETBACK, AND WHAT THE PAPER ALREADY KNEW", H1)
W("This window records ten days in which the engine's maintainer built on a new route without reading what this paper already held, what that cost, what was put right, and what is new at the end of it. It changes no note of any song. It is written plainly because the fault it records is one of method, and the next person in the seat should not repeat it.")
W("749.283 to 749.289 The design layer, a trial", H2)
W("On 29 November two songs written from their lyrics alone by the route of Windows 171 on (songs 70 and 76) were marked 6.6 and 6.4 by outside raters, where the writer's hand-produced songs 52, 54 and 55 had been marked in the nines. Those songs were not the same kind of thing: the nines were full productions with designed lines and parts written song by song, and 70 and 76 were bare engine records with one chord part. The writer asked that the richer tune and the full production be the engine's own work, with the engine proposing an arrangement and a design and the writer approving. A design layer was built for that as a trial: a file beside the lyric (design.json; its form is songs/DESIGN_FORM.md, its proposer songs/DESIGN_PROPOSER.md) that names the song's key and turns, its ranges by section, its title cell and where that cell is planted (Module 11.21's plant), its declared summit, lines that are shaped or pinned, silences, the players and their jobs, and its departures in Window 19.9's own terms. lib/luthier/design_spec.py turns a design into a specification the metre engine honours entry by entry, and studies/production/check_design.py checks every row afterwards. Song 32, I Took Him for the Gardener, was the test of whether the engine could honour such a design at all: its design has 63 rows, and from the fifth reading on every reading honours all 63. Nothing in the design layer is on without a design, and the unset records of songs 54, 55, 52, 53, 76 and 77 are byte for byte unchanged.")
W("749.301 to 749.304b A line-writer of the maintainer's own, withdrawn", H2)
W("Reading the first tunes the design route wrote, the maintainer judged them aimless and built a directed line: goals on the scale's ladder for each line and a fill by step between them, then a judge of fifteen private scores to choose among builds, then a figure the build invents and restates. None of this was held against the paper first. Module 0.4 states what every melody measured does: steps 0.394 to 0.578 of intervals, leaps 0.087 to 0.195, and a melody outside them is outside melody. Window 196 had struck Part XII's items 5 and 6 (the verse mostly by step; the chorus a leap of a fourth or fifth) as rules of movement. The engine's own reading of motion (a step is one or two semitones, a leap five or more) was never called on the design route. Table HW gives song 32's readings by that reading. Everything written by the directed line is outside the bands: nearly all steps, almost no leaps. The readings before it, written by the engine's stock draw, are inside or near. 749.303 then enforced the two struck items as a checklist, and 749.305 at first chose the build furthest from its pool, where Module 0.4 as amended says typical, not minimal. The directed line, the figure, the private scores as a ranking, the struck items and the furthest pick are withdrawn; their code is left off and is not to be set.")
W("Table HW — song 32's readings by the engine's reading of motion (shares of the sung intervals).")
table_before(anchor, [("Reading", "How it was written", "Steps", "Leaps"),
    ("Module 0.4's band", "", "0.394 to 0.578", "0.087 to 0.195"),
    ("The original (9 Nov; all 33 lines)", "by the session and the old search", "0.47", "0.07"),
    ("First", "stock draw under the design", "0.433", "0.129"),
    ("Third (shown to the writer as V2)", "stock draw, the private judge", "0.336", "0.152"),
    ("Fifth", "the directed line (749.301, 749.302)", "0.631", "0.009"),
    ("Eighth", "the directed line and the figure (749.304b)", "0.714", "0.037"),
    ("Fourteenth (shown as V3)", "749.306c: stock draw, the paper's judge", "0.419", "0.134"),
    ("V4 (the session, the old method)", "designed lines and the old search", "0.55", "0.07")])
W("")
W("The table also shows what it should: the original itself reads 0.07 for leaps, under the band. Module 0.4's bands are a floor that most songs clear on most readings, as Window 108's back-test found of the kept bands (186 of 196 readings inside); they are not a judge, and a hand-written song the writer holds as his standard sits outside one of them.")
W("749.305 to 749.306c The route under the paper's judge", H2)
W("The route was then put under what the paper and the song scripts already held. Lines are drawn by the stock draw under the design's pins, plant, shapes, silences and summit. The old search's deaths (songs/p32/melody_p32.py, evaluate; the account in studies/production/song32/HOW_SONG_32_WAS_MADE.md) apply: no leap over a fifth and no tritone in a line the design has not written, the peak not on an unstressed syllable, a line not within a tone, a walked refrain line reaching within a step of a designed title's top, the refrain's second line left open. The composite (Modules 1 to 8 as that script calls them; now callable for any design as lib/luthier/old_composite.py) gates on its five floors and ranks the survivors, which is 27.22 as amended (fix 118). Applied only to finished builds, the deaths left no build alive in 4,000; the original's generator had written inside its leap limit, and with the per-line deaths applied where a line is drawn, 155 builds in 1,000 pass everything. Of 16,000 builds the pick reads 0.896 on the composite (the original after its two hand edits, 0.880), inside the steps, leaps and gap-fill bands, tessitura 0.368 (the cost of the single declared A5), every design row honoured, with no line written by hand. It was printed with its parts and given to the writer as V3.")
W("The outside mark, and what it can carry", H2)
W("An outside rater, given a blunt prompt, marked V3 5.5: melody 5.5 (square and repetitive), harmony 5, arrangement 5 (the piano's figure almost non-stop, the strings on block triads, the cello generic), and the turn at Mary a mechanical gear change. The mezzo score had gone to the rater with the soprano songbook, and the rater marked the two keys as a fault. Two facts found afterwards bound what the mark says. The parts of V3 were written by lib/luthier/parts.py from the jobs of the original's own part-writer, and they are the original's parts: 473 of 478 piano events, 46 of 46 string events and 58 of 78 cello events are the same in onset, length and pitch; the chords are the same. So the marks for arrangement and harmony were marks on the original's arrangement and harmony. And the original of song 32 has never been rated: the nines were songs 52, 54 and 55, under a prompt that is not on record (studies/production/OUTSIDE_MARKS.md). The 5.5 is therefore no evidence that the engine fell from a nine to a five on this song. It is evidence that a blunt reader finds this song's arrangement plain, and finds the automatic tune square.")
W("The song read whole", H2)
W("Module 27.36 says that Table B and the composite read verse 1 and chorus 1 and that every other section only has to pass the gates. lib/luthier/whole_song.py reads the composite on every verse with its refrain, Module 0.4's readings by section, and each part by section. The original's voice was transcribed from its printed lead sheet for this (the fifteen designed lines agree with the notes on file in 53 of 53 places, and the composite on verse 1 and refrain 1 comes out at the test report's own figures: 0.880, realness 0.50, surprise 0.70, CMP 0.57, memory 0.76). Table HX gives the three versions. No pair separates the original from V3, and later pairs of all three are dropped by the composite's own gates, which the one-pair reading never saw.")
W("Table HX — the composite on each verse with its refrain: song 32's original, the automatic V3 and the session's V4.")
table_before(anchor, [("Verse with refrain", "Original", "V3", "V4"),
    ("Verse 1, refrain 1", "0.880", "0.896", "0.895"),
    ("Verse 2, refrain 2", "0.847", "0.864", "0.864"),
    ("Verse 3, refrain 3", "0.760", "dropped (spectral, 1.65)", "dropped (spectral, 1.59)"),
    ("The Name, refrain 3", "0.801", "0.718", "0.830"),
    ("Verse 4, refrain 3", "dropped (surprise, 0.29)", "0.742", "0.781"),
    ("Piano, onsets a bar (mean)", "5.0", "5.0", "3.1")])
W("")
W("What the paper already knew", H2)
W("On 9 December the writer set the end again: a mathematical framework by which it can be known that the music works. The maintainer set the other windows to build one (coord/PLAN_the_framework.md): a known-answers table, whole-song forms of the measures, measures of the parts, a set of damaged songs. Only when he came to write this version did he search the paper, and found the same question, asked by the writer on 9 November, already worked through. Window 90: the notes explain about 1% to 25% of any human outcome measured; no published study validates a notes-only measure against preference for whole songs; a hymn benchmark built here picks the more-printed of two tunes 52.4% of the time; and in fourteen overrides nothing was overridden for its averages, the composite seeing none of what was. Module 27.22, as amended by Windows 92 and 94: the register plan is a gate, design clauses bind only when declared, the composite ranks the survivors, key-word landing and dull lines are flags. Window 101: all 58 saved measures together predict neither peak nor weeks out of sample. Window 177: a bench with no listener, on which the old judge answers damage and says nothing of which kept song is better; a judge of likeness. Module 27.36: the scope of Table B and the composite. Module 27.39: a kept song is not at the centre of kept music. The maintainer also quoted 27.22 to the writer and the windows in its first form, without its amendments, and had to withdraw it. Fix 970 exists because of this paragraph.")
W("So the framework work of 9 December is, for the most part, an independent confirmation, by another window on whole songs, of what Windows 90, 101 and 177 found. Judging research's known-answers table (J1): of 29 measures read on the six songs with outside marks, 28 do not order them as the marks do; the composite on verse 1 and refrain 1 gets none of seven pairs right and ranks V3 above every nine; Module 0.4's bands get from none to six of eleven; and the marks themselves can rule a measure out and can rule none in, since the nines are hand productions and the lower marks are bare records. Its whole-song forms (J2), proved on 5,735 whole songs against covers by other artists: how far stretches of a song differ in register passed as a lead on seen songs and failed on ours; density contrast and windows returning unchanged were killed. Its reading of the parts (J3): with the voice separated from the band, the voice's own register movement is killed, so the register lead belongs to the band or the mix; instruments entering and leaving orders every nine above every lower song of ours, which is confounded with hand production and unproved on the corpus; and every song of ours, the nines included, keeps its parts on the voice's rhythm far more than the corpus does (2nd to 22nd percentile).")
W("What is new", H2)
W("Four things were not in the paper. First, records are read with their parts (fix 969), and the first facts about our part-writing came of it. Second, the test-songs window built a set of named damages (studies/framework/degrade.py): each takes a record and changes one thing, checked so that nothing else differs. It extends Window 177's bench from re-pitching, shuffling and flattening to fifteen named kinds (thirty copies a song at two strengths), among them the three faults Window 90's overrides were about (a key word made a passing note; a later refrain lowered under an earlier one; a refrain or title line flattened to two pitches) and a return removed (fix 181). Following Window 94 it marks a pair as a known answer only where the song's design declares the feature damaged. A first look by the maintainer, on one song and under no rule file (coord/maintainer.md, 9 December), agrees with Window 177: read on every verse with its refrain, the composite puts the original of song 32 above its own damaged copy in 11 of the 14 copies of the seven voice kinds first made, level in 1 and below in 2, and cannot tell the original from V3. The counted test is judging research's and is not yet run. Third, the songwriting session wrote its judgement down (studies/framework/JUDGEMENT_RULES.md): 52 rules, each with a recipe on a record and a line saying what the notes do for the listener or the words: 50 state a mechanism, and two are readings of likeness on their own and stay floors (fix 971). Held against the paper, ten were already ruled on and are corrected to the paper's verdicts (two-pitch lines flagged only in refrains and title lines, fix 120; a pushed and held last stress counts as landed, 119; the summit once is a design clause, 133, and the summit's place at 0.65 to 0.85 of the song is withdrawn, the corpus pass having refused the late high point twice; the engine repeats too little and is too predictable, Window 108, not the reverse). The rules for the parts and for the song's turn are new and unaudited, and they are where J3's leads point. Fourth, the session wrote song 32 again by the old method as V4. Read on the page beside the original it is close to the same song, about half its lines note for note; its piano is thinner than the original's, an over-correction to the rater's remark. The old method reproduces the original's standard and has not passed it.")
W("The end this serves", H2)
W("The writer, 9 December: we are not just trying to be emulative of great songs, we are trying to figure out how to write great music; those are two different ends. Five things follow and bind the work (fix 971). Likeness to kept songs is a floor and never the aim: it may stop what is not a song, and nothing is written toward it. A rule that shapes a song says why: what the notes do for the listener or for the words at that moment. A rule is tested away from where it was found: on another metre, another tradition, the damaged copies. Departures are where the writing is: Window 19.9's framework stays the engine's way of doing, on purpose and priced, what no kept song did. And kept songs are evidence, not models: they are read to learn what works and why, and their notes, figures and averages are not copied. This is Core Principles 2 and 7 and Module 27.39 said again in the writer's words.")
W("What this window could not do. It has no measure that passes the three tests of fix 971, and by the paper's own evidence a mathematics of greatness that needs no ears is not to be had in that form; what can be had is rules that ears taught, written down and tested, and that work is begun and not done. The damaged pairs prove that a judge sees damage, which is the floor, and prove no ranking of two sound songs. The 52 rules were made mostly on one song by one session. A blind test of whether a session's judgement sees what the measures do not is made and not answered: studies/framework/BLIND_LINES.md holds the 33 lines in which the original of song 32 and V3 differ, shuffled, the key kept outside the repository; no window that has not seen the songs has yet answered it. The design route has run in one metre on one song, and the types and departures of songs 32, 70 and 76 are the writer's to choose and are not yet chosen. Fix 134's floor, the flags and the kept top twenty are not on the design route. The original of song 32 is unrated, and V4 was not rated, by the writer's choice. The research window had not reported when this was written, so a second outcome to prove measures against (collections with human judgements; body responses tied to the notes, which the writer proposed) is asked for and not in hand.")
W("")
for lead in ("WINDOW 211", "27.135", "Table HW", "Table HX", "The end this serves"):
    assert any(p_.text.strip().startswith(lead) or lead in p_.text[:40] for p_ in d.paragraphs), f"missing after build: {lead}"
d.save("Luthier_v54.docx"); print("saved Luthier_v54.docx")
