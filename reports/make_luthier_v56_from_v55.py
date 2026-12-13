import copy
import copy
import json
from docx import Document
from docx.table import Table

d = Document("Luthier_v55.docx")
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













sub(P[find_par(lambda p_: p_.text.strip() == "Luthier v55")], "Luthier v55", "Luthier v56")
sub(P[find_par(lambda p_: p_.text.strip().startswith("LUTHIER — VERSION 55"))], "LUTHIER — VERSION 55", "LUTHIER — VERSION 56")
for p_ in d.paragraphs:
    t = p_.text
    for x, y in (("212 Windows", "213 Windows"), ("Windows 1–212", "Windows 1–213"), ("212 scientific research windows", "213 scientific research windows")):
        if x in t: sub(p_, x, y)
vh = d.tables[0]; last = vh.rows[-1]
vh._tbl.append(copy.deepcopy(last._tr)); row = vh.rows[-1]
set_cell(row.cells[0], "v227 (Luthier v56)")
set_cell(row.cells[1], "SEVEN SONGS BY THE DESIGN ROUTE, AND THE MATHEMATICS ORDER. Written 13 December 2026 for 12 and 13 December. No song record made before this version changes: song 76 with its package is byte for byte, and the parts of songs 65, 67, 69 and 70 rewritten from their records equal the records after every repair. FOUR MORE SONGS were made by the design route and called done by the writer: 69 Learned It from My Hands (6/8), 72 Make Yourself at Home (3/4), 74 The One I Let Go (6/8), 73 The Snow Remembers (6/8, five verses and no chorus). FIVE REPAIRS, each found by a song and each off unless a design asks (fixes 982 to 985; 749.314 to 749.318): an instrument's answer begins when the lead's note has ended and stops before he sings again; the design names where the kick and the snare fall; a returning refrain line the design names is drawn fresh, so its own pins apply; and the route says aloud when a pin sits on a line that repeats an earlier tune. OLD AGAINST NEW on the five lyrics that have a default-route record: the three fit checks rose on every one, and the choruses that sat at or below the song's level now sit above it (Table IE). SEVEN CORRECTIONS TO WINDOW 212, found by the four windows that read it. FOUR KILLS: the small fixed core (T2), the arrangement's notes as the locked sound (T1a), the overfull present (PR09), and a stand-in declined as a popularity ranking. THE WRITER'S ORDER OF 13 DECEMBER: finding corpora to test on is the cart before the horse; one window does mathematics full time, a second derives independently, each derivation's steps are checked before any song is read, and no window seeks new corpora (fixes 986 and 987). Two derivations are written and neither ranks. Window 213; Module 27.137; Tables IC, ID, IE, IF.")
after_par("27.136", [
    (" Fixes 982 to 987 (Window 213; Tables IC, ID, IE, IF; lib/luthier/design_spec.py, metre_engine.py, parts.py; studies/production/RESULT_old_vs_new_13dec.md; coord/ORDER_idea_supply.md, coord/ORDER_mathematics_window.md). Fixes 982 to 985 act only where a design asks; unset, every earlier record is unchanged. 982, AN INSTRUMENT'S ANSWER WAITS FOR THE LEAD (749.314; song 69): where the design says answers.after_lead (or the answer job's option after_lead) and the answering player is not a voice by 749.311's test, parts.py begins the answer at the later of an eighth after the last syllable's onset and the end of that syllable's note, and ends it before the lead's next note, taking as many of his last notes as fit; design_spec.py and metre_engine.py end the answered line's last note three eighths before the line's two bars do (answer_after) and begin it a beat before that at the latest. 983, THE DESIGN NAMES THE KICK AND THE SNARE (749.315 and 749.317; songs 69 and 72): drums options kick_on and snare_on, eighths counted from the bar's start; unset, 827's bar; a fill keeps its own writing. 984, A NAMED REFRAIN LINE IS DRAWN FRESH (749.316; song 72): design fresh, a list of section and line; a returning line with the same words is otherwise a copy and its pins are skipped; a line in the list is drawn fresh and its pins apply, the rest of its section staying a copy. 985, THE ROUTE SAYS WHAT IT SKIPS (749.318; song 73): design_spec.py prints a design note to the error stream when the summit sits on a line sung to an earlier line's tune, or an aimed word sits on a copied line, and the line is not in fresh; it changes no build. 986, THE SEAT READS EVERY POST AND CONFIRMS EVERY POINTER (method): at each check-in the maintainer reads every post of the songwriting session since the last one answered, not only the newest, and after pushing a pointer to main fetches and confirms it landed; a song's start was missed for an hour and two pointers were lost to a moved main before this. 987, THE MATHEMATICS ORDER (method; the writer, 13 December): one window derives full time and a second derives independently on a different ground, neither reading the other's until both have posted; a derivation is axioms with their sources, steps another window can check, a quantity exact enough to code, a law that could be false, and what would show it false, with no song opened at any step; its steps are checked before anything is run; a measure is read first on the writer's own choices (P1); a failed measure is not re-formed after its reading; no window seeks, fetches or matches new corpora unless a finished derivation names the one test that nothing held can serve; and each page says how it would tell the better of two sound songs, or says plainly that it is a floor.", "27.137")
])
P = d.paragraphs
anchor = P[find_par(lambda p_: p_.text.strip().startswith("MODULE 0 EXTENSION") and p_.style.name.startswith("Heading"))]
def W(text, style=BODY, lead=None): return before(anchor, text, style, lead)
W("WINDOW 213: SEVEN SONGS BY THE DESIGN ROUTE, AND THE MATHEMATICS ORDER", H1)
W("This window records two days, 12 and 13 December 2026. It holds four more songs made by the design route, the five repairs they found, a reading of old against new on the same lyrics, the corrections the other windows made to Window 212, four ideas tested and dropped, and the writer's order that turned the research from finding things to test on toward deriving what to test. It changes no song made before it.")
W("The writer's words that governed the days", H2)
W("On 13 December, when shown the floor checks on old and new: glad that we are making progress; make sure to use the research windows well to guide us towards our goal. Twenty minutes later: it seems like trying to find corpora to test on is putting the cart before the horse; don't we need a breakthrough, and if one is coming, won't it be through the math; if so, either direct one window to focus on that or set up another window to do that. Asked whether another window would help, and offered a second derivation from a window already at work, he said: do that.")
W("Four more songs", H2)
W("Each was written design first, as Window 212's three were. Song 69, Learned It from My Hands (6/8, D minor, a baritone; build 2), has a harmonica that answers each chorus line and a bridge that climbs above the hook. Song 72, Make Yourself at Home (3/4, A minor, a baritone; build 1), ends its last chorus low, on the low A the writer asked for, where the first two end high. Song 74, The One I Let Go (6/8, D major, a tenor; build 2), has a fiddle answering all ten chorus lines and a bridge that rises line by line to its summit word. Song 73, The Snow Remembers (6/8, A minor, an alto; build 2), is five verses with no chorus, each ending on the same line, the last sung twice. The writer called each done. With songs 67, 65 and 70 that is seven songs by the design route in four days.")
W("Table IC — what the four songs found in the design route, and the repair.")
table_before(anchor, [("Found on", "The fault", "The cause", "The repair"),
    ("Song 69", "The harmonica's answer began while the singer still held his note", "An answer began an eighth after the last syllable's onset, whatever the note's length; right for a sung answer, wrong for an instrument", "982 (749.314)"),
    ("Song 69", "The answer's last note fell on the next line's pickup and was pushed far below him", "The answer did not stop for the lead's next note", "982: it takes as many of his last notes as fit"),
    ("Song 69", "The 6/8 kick was not on 1 and 4", "The drums job had only 827's bar", "983 (749.315)"),
    ("Song 72", "The last chorus's last line came out high like the others", "A returning line with the same words is a copy, and a copy's pins are skipped", "984 (749.316)"),
    ("Song 72", "The snare fell on 2 and 3 of the waltz", "As the kick", "983 (749.317)"),
    ("Song 73", "All 40 first builds died at the summit", "A summit pin on a later verse's line was skipped without a word, the line being sung to Verse 1's tune", "985 (749.318): the route says so; the design lists the line in fresh"),
    ("Songs 74 and 73", "A bridge that did not climb; verses that ended unresolved", "The design file did not ask; the songwriting session found and mended its own file", "None in the engine")])
W("")
W("On song 69 with the answer waiting for him, every onset and pitch of the melody equalled the build before and one note was shortened; none of the harmonica's notes sounded with the voice. Nine of ten lines take two answer notes and one takes three, because the next line's pickup comes in an eighth early. Three on every line would need lines without pickups, which is the writer's to choose and was not asked for.")
W("Table ID — the floor checks on the seven songs. A floor, not a ranking: the rows are not ordered by these readings and may not be.")
table_before(anchor, [("Song", "LINE_END_HOLD", "STRESS_BEAT", "PROSODY_FIT", "PART_MOTION", "SUPPORT", "FELT_LIFT of each refrain (a print)"),
    ("67 (4/4)", "0.370", "0.715", "0.497", "0.358", "0.918", "+9.6, +8.9, +8.8"),
    ("65 (4/4)", "0.364", "0.577", "0.199", "0.380", "0.970", "+3.9, +3.2, +0.8"),
    ("70 (3/4)", "0.429", "0.805", "0.518", "0.495", "0.866", "+5.8, +4.9, +5.0, +5.6"),
    ("69 (6/8)", "0.468", "0.713", "0.380", "0.534", "1.000", "+8.5, +8.1, +1.6"),
    ("72 (3/4)", "0.617", "0.857", "0.566", "0.446", "1.000", "+8.6, +6.9, +2.1"),
    ("74 (6/8)", "0.432", "0.854", "0.610", "0.514", "1.000", "+5.5, +4.7, +3.0"),
    ("73 (6/8, no chorus)", "0.488", "0.730", "0.511", "0.459", "1.000", "no refrain")])
W("")
W("Old against new, on the same lyrics", H2)
W("The writer asked whether the new songs had been checked against the old. Five of the seven lyrics have a record made by the default route before the design route was repaired (songs 65 and 67 have none in the repository). The same checks, unchanged since fix 978, were read on both (studies/production/RESULT_old_vs_new_13dec.md).")
W("Table IE — the default route's record against the design route's, the same lyric. Each cell is old, then new.")
table_before(anchor, [("Song", "PROSODY_FIT", "STRESS_BEAT", "PART_MOTION", "FELT_LIFT of each refrain, old", "FELT_LIFT, new"),
    ("69", "0.284, 0.380", "0.666, 0.713", "0.321, 0.534", "−1.0, −0.8, −2.8", "+8.5, +8.1, +1.6"),
    ("70", "0.502, 0.518", "0.688, 0.805", "0.366, 0.495", "−2.1, −1.8, −4.2, −2.5", "+5.8, +4.9, +5.0, +5.6"),
    ("72", "0.498, 0.566", "0.679, 0.857", "0.368, 0.446", "+3.1, +6.6, +5.7", "+8.6, +6.9, +2.1"),
    ("73", "0.286, 0.511", "0.609, 0.730", "0.387, 0.459", "no refrain", "no refrain"),
    ("74", "0.493, 0.610", "0.744, 0.854", "0.448, 0.514", "−0.0, −0.1, +0.1", "+5.5, +4.7, +3.0")])
W("")
W("All three fit checks rose on all five. Of the four old records with choruses, three set the chorus at or below the level the song had reached; all four new ones set it above. What this shows is that the repaired route breaks fewer things and that a declared design puts the chorus where a chorus belongs. What it does not show is that the new songs are better songs: these checks tell a sound song from a damaged one and none orders two sound songs (Window 212). LINE_END_HOLD fell on four of the five, from readings as high as 0.784; it is a net, higher is not better, and the new readings sit between 0.43 and 0.62. RETURN_KEPT reads nothing on song 69, whose design gives each chorus its own words.")
W("One reading from two songs is kept as a question and not as a finding. In songs 69 and 72 the design puts a summit above the hook in the bridge, and FELT_LIFT reads the last chorus low (+1.6 and +2.1) because the level it is heard against has been raised. In song 74 lowering the bridge's other lines raised the last chorus's reading from +1.4 to +3.0 with the summit unchanged. Whether a refrain after such a lift is heard against the raised level or carries it is derived on the research-vectors window's page PR06b: a refrain after a lift that ends open carries the build, and after a lift that closes on the tonic it is spent. That is a prediction with its kill rule written, not yet read on any song. The print carries no label for it and will carry one only if the test holds.")
W("Corrections to Window 212", H2)
W("Every window was asked to read Window 212 for anything it said of that window's work that was wrong. Seven things were, and they are corrected here; Window 212's text stands as written and is read with this section. In Table HY the fourth row, the drums bolted on by a side script, was found on song 67 and not on song 65: the side script was song 67's, and song 65 asked for the drums job before its first build. The probe copies numbered 186 of 217 entries when Window 212 was written, 119 probes and 67 controls, not 179; after the probes of one principle were remade they number 191, 123 and 68. The composite of the 45 old measures stood at 0.57 read whole on our six songs; read on every section it stood at 0.70 on ours and 0.24 on the Hooktheory pairs. In Table IB the songs held are 55% to 86% covered under the protected voice's second form; 91% is song 67's verse guitar alone. Its reading CLEAR passed its probe and control at home. Of PR03, Table IB's word floor means a check that prints: PROSODY_FIT stops no build. Of the principles' constants, Window 212 said they were taken from listeners; four were stated and not read from data (PR06's two time constants, PR05b's asymptote and PR07's coupling), and one more was never read. PR01b is a print only. PR05 is struck, and PR07 is struck as a check.")
W("Four ideas tested and dropped", H2)
W("Table IF — what was run to a verdict on 12 and 13 December.")
table_before(anchor, [("Idea", "Verdict", "Note"),
    ("The small fixed core (T2): a great tune fixes a small unmistakable core and leaves the rest open", "Killed at its third step", "Not shown on 239 tune families of the Meertens collection. A fault in a beat field was found by the judging window, owned by the window that wrote it and mended within the hour; the kill stood."),
    ("The arrangement's notes as the sound that passed the 19 November lock (T1a)", "Killed by its rule as written", "The page carries how busy a recording sounds (0.39 and 0.52, as predicted) and not the locked sound's concentration (0.117 and 0.152 against a line of 0.3). The rows were 60-second previews; that limit is stated beside the kill and the rule was not reopened."),
    ("A stand-in for T1's second half: events a second against chart standing within an artist", "Declined, not run", "It ranks by popularity, which the writer's third rule excludes."),
    ("The heard present (PR09): a group must fit about three seconds", "One half struck, one half unsettled", "OVERFULL read nothing at any of the writer's places. GROUP_SPAN told 5 of 7 probes with 2 ties and fails on the rated songs; a first reading at the writer's places was void, most of those records stating no tempo. No new probe was made so that it could pass.")])
W("")
W("None of the four had reached the engine. The count since 10 December is about ten principles run to a verdict: three stand as checks that catch a broken song (the fit of words to tune, the refrain's lift as a print, the clear voice as a print), six are killed or struck, one is unsettled, and none tells the better of two sound songs.")
W("The mathematics order", H2)
W("The writer's judgement on 13 December was that the work had the order wrong: time was going to finding and matching collections to test on, when what was missing was the idea worth testing. The order that followed (coord/ORDER_mathematics_window.md; fix 987) gives one window to mathematics full time and nothing else. Its task is to reason from a few stated axioms about hearing and memory, each with its source and its constant, to a quantity computable from the notes and a law about that quantity that could be false; the law is to be a bound, an optimum or a balance, with the reason that law and no other follows. No song is opened at any step. A second window derives independently on a different ground, and neither reads the other's page until both are posted, so that there are two starts and not one start twice. The judging window checks the steps of each before anything is run. Only a derivation whose steps hold is tested, and then first on the writer's own choices and on nothing newly fetched.")
W("Within an hour each window had posted a derivation. M1, the returns a memory keeps, reasons from the spacing effect in memory to a balance between how often a song's unit returns and how those returns are spread; on its own check, swept over 108 settings of its constants, spreading beats massing by about 15% of the unit's strength and the best spread beats an even one by under 1%, so its testable part is spread, not massed. I1, the tune carries its own frame, reasons from the fact that a tune is the same tune in any key to the need for the tune to establish its own tonic, and from there to a law the failed out-of-key readings did not have: a departure costs the frame only if it exceeds the margin the tune has built, so the same note is fatal early and harmless late. Each page says plainly what it is. Both are floors. Their steps are not yet checked and neither has been read on a song. The windows were told that the next derivations begin from the open question itself, what the better of two sound songs has more of or in better balance, and that a ground which yields only a floor is to be left for another.")
W("What this window could not do. It holds no measure that tells a great song from a good one; the two derivations it records are unchecked and do not claim to. The seven songs are judged by the writer and by floor checks, and by no outside ear. The old-against-new reading compares one route's output with another's on five lyrics, by checks that were built while the new route was being repaired, and is evidence that less is broken and no more than that. The repairs were found by seven songs in three metres and one writer's designs, and a song in another form may find more. Trial 307 still waits on kept line ends outside 4/4, and the stacked answers the songwriting session spoke of for song 65 are not specified or built.")
W("")
for lead in ("WINDOW 213", "27.137", "Table IC", "Table ID", "Table IE", "Table IF"):
    assert any(p_.text.strip().startswith(lead) or lead in p_.text[:40] for p_ in d.paragraphs), f"missing after build: {lead}"
d.save("Luthier_v56.docx"); print("saved Luthier_v56.docx")
