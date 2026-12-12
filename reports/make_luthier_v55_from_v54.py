import copy
import copy
import json
from docx import Document
from docx.table import Table

d = Document("Luthier_v54.docx")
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












sub(P[find_par(lambda p_: p_.text.strip() == "Luthier v54")], "Luthier v54", "Luthier v55")
sub(P[find_par(lambda p_: p_.text.strip().startswith("LUTHIER — VERSION 54"))], "LUTHIER — VERSION 54", "LUTHIER — VERSION 55")
for p_ in d.paragraphs:
    t = p_.text
    for x, y in (("211 Windows", "212 Windows"), ("Windows 1–211", "Windows 1–212"), ("211 scientific research windows", "212 scientific research windows")):
        if x in t: sub(p_, x, y)
vh = d.tables[0]; last = vh.rows[-1]
vh._tbl.append(copy.deepcopy(last._tr)); row = vh.rows[-1]
set_cell(row.cells[0], "v226 (Luthier v55)")
set_cell(row.cells[1], "THREE SONGS BY THE DESIGN ROUTE, AND THE CHECKS THAT CATCH A BROKEN SONG. Written 12 December 2026 for the days 9 to 12 December. No song record made before this version changes: song 76 with its package is byte for byte, and songs 65 and 67 give the same notes through every repair made after them. THE DESIGN ROUTE WAS WRITING WITHOUT THE PAPER'S RHYTHM RULES, which is why V3 and V4 of song 32 held one line end in five: the route now sets the default route's 4/4 bundle itself (972). A summit the design pins is met exactly or the build refused, never moved (973). The route's record carries its key and tempo (974). The drums are a part the design places (975). A line that singers answer ends in time for the answer, the answer keeps its notes, and the lead holds her last word under it (976). A refrain copied across a key turn moves with the turn (977). Three songs were made by the route with the writer's design met in each: 67, A Door in the Coral; 65, Hold It All Together; 70, Strangers Till the Chorus, whose earlier engine-written form set every chorus below the level of the song. SIX FLOOR CHECKS NOW PRINT BESIDE EVERY BUILD (978), each of which told a song from a damaged copy of itself on songs it was not made on; none ranks two sound songs, and the paper's old measures, the composite among them, were found unable to tell a song from its own damage on the whole song. Ten principles were stated as mathematics and put through one bench with probes and controls (980): one passed away from home and proved to be the writer's way 3, already Window 179; one was killed three times and proved to be his way 4; the paper's attentional ledger was measured and is information, as fix 1.1 said. THE METHOD IS NOW A RULE (979): check the engine first, restate the goal, mathematics forward with old songs for verification only. What this version does not hold: any measure that tells a great song from a good one. 212 Windows; tables through IB.")
after_par("27.135", [
    (" Fixes 972 to 981 (Window 212; Tables HY, HZ, IA, IB; lib/luthier/design_spec.py, metre_engine.py, parts.py, build_checks.py; studies/framework, studies/bench, studies/ears_to_notes, studies/information; coord/MANTRA.md). Fixes 972 to 977 act only on the design route (a design.json beside the lyric, DESIGN_PAPER=1) or where a design asks; the default route is untouched and song 76 is byte for byte. 972, THE DESIGN ROUTE SETS THE PAPER'S 4/4 RHYTHM RULES (749.307): the line ends of 899, the one-bar share of 876 and 911, the kept rests of 870, the stress floor of 911, all windows of 912, the word weights of 879 to 891 and 913 and the word pitch of 847, as the default route sets them; DESIGN_RHYTHM_BUNDLE=0 gives the route as it stood for song 32's V3 and V4. 973, A PINNED SUMMIT IS MET OR THE BUILD REFUSED (749.286a, 749.286b, 749.313): where the design pins the summit's pitch the engine never raises it; a rival at that pitch kills the build at the gate; the summit word's own held syllables, and the summit line sung again with its very words in its own section, are the summit and not rivals. 974, THE RECORD CARRIES ITS KEY AND TEMPO (749.308). 975, THE DRUMS ARE A PART THE DESIGN PLACES (749.309, 309a, 309b): a drums job in the parts writer with 827's bar for the genre, the sections it plays, its level by section, the pieces of the kit by section, open hats on the off-beats, a fill before named sections, and entry at a named line. 976, ANSWERS (749.310, 749.311, 749.311a, 749.312): a line a design player answers has its last syllable begin four eighths before its two bars end; an answer or a doubled line sung by a singing part (its name holds sing, vocal, voice, choir or crowd, or the job says sung) is a sung line and 749.291 leaves it where the design put it; where the answer is sung the lead holds her last word under it to half a beat before her next line, unless the design says answers lead_holds false. 977, A COPIED REFRAIN MOVES WITH A KEY TURN (749.313): a refrain copied into a section whose key is a turn from its source's is moved whole by the turn's interval; a change of mode on one tonic remains 749.287's map. 978, THE FLOOR CHECKS PRINT BESIDE EVERY BUILD (lib/luthier/build_checks.py; prints only, imported by nothing): LINE_END_HOLD, RETURN_KEPT, STRESS_BEAT, PART_MOTION, SUPPORT and PROSODY_FIT, each read against the design's own prediction, with DOWNBEAT_FIT and HELD_FIT as nets marked higher is not better, and FELT_LIFT as a print; a build below its design is sent back; none is a gate in the engine and none may rank (Table IA). 979, THE MANTRA (amends 970; coord/MANTRA.md; the writer, 10 December): before any work, in writing, first check the engine, which means the paper's indexes and the paragraph with its amendments, the studies between Windows 187 and 188, the writer's five ways in Windows 177 to 181, and the ledger of everything tried (reports/research_vectors/TRIED.md); then restate the goal; then mathematics forward, the principle and its prediction written before any song is read, old songs for verification only. 980, ONE BENCH FOR EVERY PRINCIPLE (studies/bench): a principle is a page giving its formula, the listener's constants, what it forbids, what the paper already holds and the result that would kill it; it is run once against probes that break its own thing and a control that breaks something it says does not matter, against the writer's recorded choices at their places, and away from home, the rule fixed in the bench and not per reading. 981, THE SEAT ANSWERS A BLOCKING ASK FIRST: while a song is in build the maintainer reads the songwriting session's last post every twenty minutes and before anything else. Trial 307 (LUTHIER_END_HOLD, a held line end outside 4/4) is in the engine and off: it waits on kept line ends for 6/8 and 3/4.", "27.136")
])
P = d.paragraphs
anchor = P[find_par(lambda p_: p_.text.strip().startswith("MODULE 0 EXTENSION") and p_.style.name.startswith("Heading"))]
def W(text, style=BODY, lead=None): return before(anchor, text, style, lead)
W("WINDOW 212: THREE SONGS BY THE DESIGN ROUTE, AND THE CHECKS THAT CATCH A BROKEN SONG", H1)
W("This window records four days, 9 to 12 December 2026. It holds what was repaired in the engine, the three songs the repaired route made, the checks that now print beside every build, and a plain account of a search for a mathematics of greatness that found none and twice re-derived what this paper already held. It changes no song made before it.")
W("The writer's words that governed the days", H2)
W("On 9 December: the goal is a mathematical framework by which we can know for certain that the music works; we are not trying to be emulative of great songs, we are trying to figure out how to write great music, and those are two different ends. On 10 December, after the maintainer brought him a finding drawn from old hymns: why are you looking backwards; this thing has got to be solved mathematically using old songs for verification. The same day he set a rule for the seat and every window, here fix 979: first check the engine, as you have missed this several times; second restate the goal; finally stop focusing on rank emulation and work towards mathematical breakthroughs which will allow us to assess the music purely from the notes. On 11 December, told plainly that no breakthrough had come, he chose songs first with the research quietly behind. On 12 December he asked that the research windows be given mathematics, physics and music theory to work on beside the songs.")
W("749.307 The design route had been writing without the paper's rhythm rules", H2)
W("The songwriting session, building song 67, found that a line's last note came out clipped on the design route where the default route held it. The cause was in one place. The default route sets a bundle of rhythm rules in 4/4 before it draws: the kept line ends of 899, the one-bar share of 876 and 911, the kept rests of 870, the stress floor of 911, the windows of 912, the word weights of 879 to 891 and 913, the word pitch of 847. The design route, built on 29 November, never set them. Song 32's V3 and V4 were made that way, which is why they held one line end in five where the nines hold two in five to three in five. The route now sets the bundle itself (fix 972). Song 67 through the route alone then gave the same 294 notes as the session's build made with the bundle set by hand.")
W("Table HY — what three songs found in the design route, and the repair.")
table_before(anchor, [("Found on", "The fault", "The cause", "The repair"),
    ("Song 67", "Line ends clipped; stresses off the beat", "The route never set the default route's 4/4 rhythm rules", "972 (749.307)"),
    ("Song 67", "The summit raised above the design and the singer's range, twice", "The summit word's own held syllable, then another line's note, read as a rival and the summit lifted over it", "973 (749.286a, 749.286b)"),
    ("Song 67", "The checks needed a helper to read the record", "The record had no key or tempo", "974 (749.308)"),
    ("Song 65", "Drums bolted on by a side script", "The parts writer had no drums", "975 (749.309, 309a)"),
    ("Song 65", "1 and 2 of 17 sung answers sounded", "Each answered line ended too late for its answer", "976 (749.310)"),
    ("Song 65", "7 answer notes an octave or more under the lead", "749.291 treated the backing singers as accompaniment under the voice", "976 (749.311)"),
    ("Song 65", "The writer chose the lead holding under the answers", "The line-end draw cut her last word", "976 (749.312)"),
    ("Song 70", "The last chorus's chords rose a step and its tune did not; every build died", "A copied refrain kept its source's pitches across the key turn; the summit's return read as a rival", "977 and 973 (749.313)"),
    ("Song 70", "The crowd's 208 doubled notes moved off her line", "749.291 again, on a doubled sung line", "976 (749.311a)"),
    ("Song 70", "Claps to return at a line within the bridge", "The drums entered only at a section", "975 (749.309b)"),
    ("Song 76 (read back)", "Every line end an eighth or a sixteenth", "Fix 899's line ends are read in 4/4 only; outside 4/4 only 844 governs", "Trial 307, off: it waits on kept line ends for 6/8 and 3/4")])
W("")
W("Three songs", H2)
W("Each was written design first, as the nines were: the writer answered the design questions one at a time before any note, the engine drew under the design by the paper's route (DESIGN_PAPER=1 with the directed line and the turns off, as Window 211 left it), the session read every build against predictions written before the build, and a build below its design was sent back. Song 67, A Door in the Coral (4/4, A major at 70): the hook's top on door, the chorus a fifth above the verse, the song's one summit on opened in the bridge; delivered 10 December on its seventh build. Song 65, Hold It All Together (4/4, D major at 116, disco): an alto lead with backing singers who answer every chorus and bridge line; the summit on hand in the bridge; done 12 December in a second edition after the writer chose that she hold her last word under the answers. Song 70, Strangers Till the Chorus (3/4, G major at 150, the last chorus a whole step up): the peak on stran- in the last chorus; her voice alone in the bridge, then the crowd; done 12 December on its second build. The writer called 65 and 70 done. None has been marked by an outside rater, and by his word of 9 December none will be until our own assessment is better.")
W("Table HZ — the floor checks on the three songs, beside the two engine-written songs of November. A floor, not a ranking: the rows are not ordered by these readings and may not be.")
table_before(anchor, [("Song", "LINE_END_HOLD", "STRESS_BEAT", "PROSODY_FIT", "PART_MOTION", "SUPPORT", "FELT_LIFT of each refrain (a print)"),
    ("67, by the design route", "0.370", "0.715", "0.497", "0.358", "0.918", "+9.6, +8.9, +8.8"),
    ("65, by the design route", "0.364", "0.577", "0.199", "0.380", "0.970", "+3.9, +3.2, +0.8"),
    ("70, by the design route", "0.429", "0.805", "0.518", "0.495", "0.866", "+5.8, +4.9, +5.0, +5.6"),
    ("70, engine-written (29 Nov; marked 6.6)", "0.536", "0.688", "0.502", "0.366", "0.883", "−2.1, −1.8, −4.2, −2.5"),
    ("76, engine-written (29 Nov; marked 6.4)", "0.021", "0.771", "0.077", "0.378", "1.000", "no refrain")])
W("")
W("Two things in the table are worth a sentence. The earlier song 70 set every chorus below the level the song had reached, its chorus the lowest-sitting section; no design had said where the chorus sat, and fix 110's register plan binds only when declared. And song 65's fit of words to notes fell when the writer's own choice was built: the lead holding under the answers reads worse on PROSODY_FIT (0.199 from 0.247) and he kept it. A floor check is read beside a design and never over it.")
W("The measures the pick was made by could not tell a song from its own damage", H2)
W("The test-songs window's named damages (Window 211) were read by the judging-research window on every measure held, 45 of them, on the whole song. None read a song above its damaged copy in six pairs of ten. The composite, read on every section, stood at 0.57 on our songs and 0.24 on 300 pairs made from Hooktheory songs. Most of the measures are blind to the order of notes and none reads the chord symbols. This sharpens Window 177, which found the old charge answers re-pitching and shuffling, and agrees with Window 90: the composite is a judge of likeness on the first verse and refrain.")
W("The songwriting session then built readings from this paper's own rules that do read order, chords and words (studies/framework/order_harmony). At home they told a song from its copy in 0.87 of pairs. Away from home the first trial was sobering: on the Hooktheory pairs only the held line end passed, and the rest had been reading the engine's own habit of a chord tone on nearly every downbeat, where real songs sit near 72%. On real whole songs with words and with parts they then passed, and one more was added from the principles below. They are Table IA, and they print beside every build (fix 978).")
W("Table IA — the checks of fix 978: what each catches, and where it has told a song from its damaged copy.")
table_before(anchor, [("Check", "What it catches", "At home", "Away from home"),
    ("LINE_END_HOLD", "Lines that end with no held note", "0.89", "Hooktheory 0.93; CoCoPops 0.89"),
    ("RETURN_KEPT", "A returning line that comes back changed", "0.86", "CoCoPops 0.86"),
    ("STRESS_BEAT", "Stressed syllables off the beat", "1.00", "CoCoPops 0.79"),
    ("PART_MOTION", "Block chords and dead figures in the parts", "0.86", "Lakh 0.96"),
    ("SUPPORT", "A bed too thin under the voice", "14 of 14", "Lakh 0.98, near its ceiling on real records"),
    ("PROSODY_FIT", "Words set against their own weight (the writer's way 3; Window 179)", "14 of 14, the control unmoved", "CoCoPops 0.856 of 146 pairs, the control moved in 0 of 74"),
    ("FELT_LIFT (a print)", "A refrain that arrives below the level the song has set", "6 of 6, the control unmoved at four settings", "CoCoPops 0.80; but about half of real Billboard choruses do not clear its first law, so it is not a floor")])
W("")
W("What these are. Each tells a broken song from a whole one, on songs it was not made on. What they are not. None orders the rated songs: song 70 as first written reads above two nines on held line ends. They may gate nothing in the engine and may rank nothing (fix 858's rule, and Window 90's). PART_MOTION reads motion and was shown to prefer a thin piano to a full one, which is why SUPPORT stands beside it.")
W("Ten principles, one bench, and what the paper already held", H2)
W("After the writer's order of 10 December the research windows were given stations in one loop: one states principles as mathematics, one builds probes, one tests, one weighs each against the writer's own judgement. Ten principles were written, each a page with its formula, its constants taken from listeners and not from liked songs, what it forbids and what would kill it. 179 probe copies of our seven songs were made, each breaking one principle's own thing and nothing else, with controls that change what the principle says does not matter. A bench runs any reading against four fixed checks (fix 980).")
W("Table IB — the principles run to a verdict by 12 December.")
table_before(anchor, [("Principle", "Verdict", "Note"),
    ("The tune as heightened speech (PR03)", "Passes its probe and control at home and away; a floor", "It is the writer's way 3, the marriage of tune and words, Window 179, fix 884. Its page did not say so. What the week added is a derivation, a control and a test away from home."),
    ("Sections against the adaptation level (PR06)", "Passes its probe and control at home and away; a print", "Half of real choruses fail its first law, and it charges the lifted verse the writer asked for in song 29. Not a gate."),
    ("Learning progress (PR05)", "Killed three times by its own probe", "It is the writer's way 4, studies/way4, which had failed in November. One form was wrong on all six of the writer's own choices; the sign was not flipped."),
    ("The protected voice (PR01, PR01b)", "Not usable as written", "It covers 55% to 91% of every song held, song 67's approved guitar among them."),
    ("Entrainment (PR07)", "Out as written", "The oscillator follows a shifted line within one onset."),
    ("The paper's attentional ledger (Module 11.23), melody channel rebuilt from the printed numbers", "Not a judge", "3 of 11 of the writer's choices; its code is in nothing held. Fix 1.1 had said it is information only; now measured."),
    ("Load in bits a beat over all streams (the maintainer's)", "Unsettled, and its first law struck", "7 of 11; a sum lets new words pay for a starved tune, which songs 51 and 49 against 60 refute.")])
W("")
W("The plain account of the method's failure and its mend. Twice in the week a window, and the maintainer with it, re-derived something the writer had set and this paper had tested: way 3 and way 4. The maintainer also proposed a theory of load that was for the most part Module 11.23, and set a search across old songs that the studies between Windows 187 and 188 had already run on a locked half with seven hundred measures. Each was caught only when the writer said to check. Fix 979 makes the check a written step before any work, and the research window's ledger of everything tried is now part of what is checked.")
W("Where an ear has chosen", H2)
W("One body of evidence is new and is the writer's own. Every time in songs 22 to 70 that a build, a line or an arrangement was set aside and another kept, the songwriting session gathered both sides as records with the place the chooser named (studies/ears_to_notes/P1): 24 pairs, 13 with both sides as notes. Whole-song readings are coin tosses on them; every choice was about a place. In the two songs where the writer edited notes by hand, the last stressed syllable of the line was held longer in six lines of six. One case stands against a rule of thumb this paper has leaned on: he set aside lines that stay on one pitch in songs 51 and 49 and kept them in song 60, where the chords move under the pitch and the rhythm varies. Line vitality as test 111 reads it is not what his ear hears.")
W("Three lines of search were closed. A silence before a stressed word raised listeners' arousal in CoCoPops' moment ratings (+0.10 of a standard deviation; two beats strongest), short of its rule; the writer closed it as a device that cannot go in every song, and reminded the seat that the engine already guards against formula (the departure budget, fix 80's chosen departures, fix 224's fresh aim). The same song in two arrangements, the better favoured on a score site, follows none of our readings on 1,271 scores, nor even the count of parts: a favourites button is a poor ear. And hymn tunes that hold a line's last stressed syllable were printed in more hymnals with age held (+0.376 on 119 whole tunes; +0.229 on 151 with fermatas, incipit matching and style held, where it sits in the English hymns); the writer's answer was that old songs are for verification, and it is filed as one check and not pursued.")
W("What is begun and not done", H2)
W("On 12 December three things were set for the research windows beside the songs (coord/ORDER_theory_track.md). A ledger of everything tried, written. A derivation from physics: an arrangement's notes decide much of the sound a band makes before any recording, and the one finding on lasting songs that passed a locked half was a concentrated, uncrowded sound; the derivation is written and its verification waits. And the small fixed core: across versions of one tune some notes never move and some move freely; the measure is built on tune families and not run. None has a result. The writer's ways 1 and 5 are not recorded anywhere held, and he does not recall them; no window is to guess them.")
W("What this window could not do. It holds no measure that tells a great song from a good one, and after this week's search it has less reason than before to think one lies on the written page in a form that needs no ears: the checks that work catch damage. The three songs are judged by the writer and by floor checks, and by no outside ear. The repairs were found by building three songs in two metres and one writer's designs; a fourth song will find more. Outside 4/4 nothing holds a line's end but a trial that is off. The ledger's code was rebuilt in part from the paper's printed numbers and its chord channel is absent. The seven rated songs differ in arrangement as much as in notes, so they can rule a reading out and never in. Twenty-four pairs are few, and thirteen with both sides fewer. The seat missed three blocking asks by reading too seldom, and fix 981 is a rule made after the cost.")
W("")
for lead in ("WINDOW 212", "27.136", "Table HY", "Table HZ", "Table IA", "Table IB"):
    assert any(p_.text.strip().startswith(lead) or lead in p_.text[:40] for p_ in d.paragraphs), f"missing after build: {lead}"
d.save("Luthier_v55.docx"); print("saved Luthier_v55.docx")
