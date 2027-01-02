"""DRAFT. Luthier v57 from v56. Approved in outline and item by item by the writer on 1 January 2027 (12:34 ET, "Yes to all").
Not to be called v57 until judging research has checked it and the writer has seen it. Output: Luthier_v57_draft.docx.
Part 1 (this file so far): the paper's text corrected where it says more than its sources. No code of the engine reads any of these places.
  fix 988 (item 1.1): the tempo bands. Vickhoff and others 2013 studied people SINGING together; no best tempo follows.
  fix 989 (item 1.2): "moderate syncopation is best". Real for Witek's fifty drum breaks; contested for real music (Senn and others 2018, 2024 against; Benson 2024, Seeberg 2025 for).
Parts 2 and 3 (notices; intake) are engine work and will add their own paragraphs (Window 214) when written and checked."""
from docx import Document

d = Document("Luthier_v56.docx")
TAG1 = " (v228, Window 214, fix 988)"
TAG2 = " (v228, Window 214, fix 989)"
changed = []


def set_text(par, new):
    runs = par.runs
    if not runs: par.add_run(new); return
    runs[0].text = new
    for r in runs[1:]: r.text = ""


def sub(par, old, new, where):
    if old not in par.text: raise SystemExit(f"not found at {where}: {old!r}")
    done = False
    for r in par.runs:
        if old in r.text: r.text = r.text.replace(old, new); done = True; break
    if not done: set_text(par, par.text.replace(old, new))
    changed.append(where)


def par_with(start):
    hits = [p for p in d.paragraphs if p.text.startswith(start)]
    if len(hits) != 1: raise SystemExit(f"{len(hits)} paragraphs start with {start!r}")
    return hits[0]


def cells_with(text):
    out, seen = [], set()
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                if c._tc in seen: continue
                seen.add(c._tc)
                if text in c.text: out.append(c)
    return out


def sub_cells(old, new, where, expect):
    cs = cells_with(old)
    if len(cs) != expect: raise SystemExit(f"{where}: expected {expect} cells with {old!r}, found {len(cs)}")
    for c in cs:
        for p in c.paragraphs:
            if old in p.text: sub(p, old, new, where)


# ---------- fix 988, item 1.1: the tempo bands ----------
sub(par_with("Optimal rhythmic-motor entrainment occurs at 100–133 BPM."),
    "Optimal rhythmic-motor entrainment occurs at 100–133 BPM. Optimal respiratory-cardiac synchronization occurs at 65–80 BPM with longer phrases. Genre determines the synchronization channel.",
    "When people sing together their heart rhythms tend to move together, most clearly in a chant of long, regular phrases (Vickhoff and others 2013: eleven singers, five measured closely; the study compared no tempos and no phrase lengths). "
    "It is shown for people singing. No best tempo follows from it, and a listener's heart has not been found to follow the beat. The band 100–133 BPM for moving to the beat is likewise the engine's working convention here. "
    "The bands 65–80, 80–95 and 95–120 BPM used below are the engine's working convention for intimate, middle and dance songs, and are not a finding. Genre determines which is used." + TAG1,
    "Window 6, the sentence")
sub_cells("Design spec: 65–80 BPM for contemplative/intimate (cardiac). 95–120 BPM for energetic/dance (motor). 80–95 BPM for the transition zone.",
          "Design spec (a working convention, not a finding: fix 988): 65–80 BPM for contemplative/intimate. 95–120 BPM for energetic/dance. 80–95 BPM for the transition zone.",
          "Window 6, the design line", 1)
sub_cells("Cardiac/respiratory sync", "Slow, long-phrased (convention; fix 988)", "Window 7, the table row", 1)
sub_cells("Mode A = cardiac; Mode B = motor", "Mode A = slow, long-phrased; Mode B = motor (names of tempo conventions; fix 988)", "Module 10.1, question 6", 1)
sub_cells("tempo channel (cardiac 65–80 BPM for R/S;", "tempo convention (slow 65–80 BPM for R/S;", "workflow step 55 (rock)", 1)
sub_cells("Tempo set for target synchronization channel (cardiac: 65–80 BPM; motor: 100–133 BPM).",
          "Tempo set by the engine's convention for the kind of song (slow, long-phrased: 65–80 BPM; motor: 100–133 BPM). A convention, not a finding (fix 988).",
          "checklist item 10", 1)
sub_cells("Synchronization channel identified: cardiac (65–80 BPM) or motor (100–133 BPM) or hybrid.",
          "Tempo convention identified: slow, long-phrased (65–80 BPM) or motor (100–133 BPM) or hybrid.",
          "checklist item 87", 1)

# ---------- fix 989, item 1.2: moderate syncopation ----------
sub(par_with("Research by Witek et al. (2014) and Matthews et al. (2019) establishes that groove is maximized by moderate syncopation"),
    "Research by Witek et al. (2014) and Matthews et al. (2019) establishes that groove is maximized by moderate syncopation — the inverted-U relationship between rhythmic complexity and the pleasurable urge to move. The blues shuffle sits at this peak.",
    "Some laboratory studies (Witek et al. 2014; Matthews et al. 2019) find the wish to move highest at a middling amount of syncopation. For real music this is contested: a second analysis of Witek's fifty drum breaks found almost nothing for the 36 not made for the experiment, and a new trial with 179 listeners found no such curve (Senn and others 2024; small and linear in 248 patterns from records, Senn and others 2018), while two smaller studies of rhythms from real pieces do find a rise and fall (Benson 2024; Seeberg 2025)." + TAG2 + " The blues shuffle is syncopated in this middling way.",
    "the blues section")
sub(par_with("Across fifty funk drum breaks, the wish to move and pleasure follow an inverted U in syncopation"),
    "explaining 35–43% of the variance (Witek et al. 2014, 66 listeners);",
    "explaining 35–43% of the variance in that set (Witek et al. 2014, 66 listeners; a reanalysis of the same ratings found 7 in 100, Senn and others 2024; contested for real music: fix 989);",
    "Window 33, finding 3")
sub(par_with("Witek, Clarke, Wallentin, Kringelbach and Vuust (2014) had listeners rate fifty drum breaks"),
    "both followed an inverted U over the breaks' syncopation, peaking at medium.",
    "both followed an inverted U over the breaks' syncopation, peaking at medium. A second analysis (Senn and others 2024) found the curve nearly absent for the 36 breaks not made for the experiment, and a new trial did not find it; it is contested" + TAG2 + ".",
    "Window 47, the opening")
sub(par_with("Groove note (v25, Window 47)."),
    "the inverted U Witek et al. (2014) found in the laboratory, on the chart.",
    "a rise and fall in the engine's own count of charting songs. It is a count; it is no longer called Witek's shape, which is contested for real music" + TAG2 + ".",
    "Module note on groove (Window 47)")
sub_cells("zone = the middle half; peak = 0.3–0.9 (Witek 2014's medium)",
          "zone = the middle half; the engine's own count is highest at 0.3–0.9 (a count; not Witek's shape: fix 989)",
          "Table Z (two copies)", 2)
sub(par_with("The pushed three — The kick on the 'and' of two with beat three left open"),
    "to bring a plain section into the hit-rate peak of 0.3–0.9 (Window 47, Table Z).",
    "to bring a plain section into the range 0.3–0.9, where the engine's own count of charting songs is highest (Window 47, Table Z; a count, and a weak one: fix 989).",
    "the word list, 'the pushed three'")
sub_cells("The inverted-U (Wundt curve applied to rhythm): moderate syncopation produces maximum groove.",
          "The inverted-U (Wundt curve applied to rhythm): in some laboratory sets a middling syncopation gives most groove; contested for real music (fix 989).",
          "the principles table, the inverted-U row", 1)
sub_cells("Syncopated mid-range patterns introduce moderate syncopation at the sweet spot",
          "Syncopated mid-range patterns introduce a middling amount of syncopation",
          "the pattern table row", 1)

# ---------- nine more places, found by formulas (V57_PART1_places_missed.md, 1 Jan 14:57) ----------
# fix 988
sub_cells("Design spec: Identify the synchronization channel the song targets before setting tempo. Songs at hybrid tempo (80–100 BPM) must make a structural commitment: cardiac channel or motor channel takes priority. Serving both simultaneously produces a song that satisfies neither.",
          "Design spec: Decide which tempo convention the song follows before setting tempo. Songs at a middle tempo (80–100 BPM) should commit to one: slow and long-phrased, or motor. This is the engine's working convention and a craft judgement, not a finding about the heart (fix 988).",
          "Window 7, the design line", 1)
sub_cells("70–100 BPM cardiac", "70–100 BPM slow convention", "the anthem types table", 1)
sub_cells("65–90 BPM cardiac channel", "65–90 BPM slow convention", "the love subtypes table (a)", 1)
sub_cells("65–85 BPM cardiac channel", "65–85 BPM slow convention", "the love subtypes table (b)", 1)
sub_cells("Which synchronization channel?", "Which tempo convention?", "workflow step 5", 1)
# fix 989
sub(par_with("The shuffle rhythm activates the basal ganglia, dorsal striatum, and motor cortex"),
    "The blues shuffle is precisely calibrated medium syncopation: the long-short division creates the prediction error density that maximizes motor reward without disrupting",
    "The blues shuffle is syncopated in a middling way: the long-short division is said to create a prediction error density that gives motor reward (whether a middling amount gives the most is contested for real music: fix 989) without disrupting",
    "Window 15, the neurochemistry")
sub_cells("NEW IN V18 — Grounded in Witek et al. (2014, PLOS ONE). The Wundt curve applied to rhythm.",
          "NEW IN V18 — Drawn from Witek et al. (2014, PLOS ONE): a curve found for fifty laboratory drum breaks and contested for real music (this paper's own Window 90; Senn and others 2024; fix 989).",
          "Module 15, its head", 1)
sub(par_with("The groove song's primary payload is the pleasurable urge to move."),
    "The relationship between syncopation and groove follows an inverted-U curve (Witek et al., 2014)",
    "In some laboratory sets the relationship between syncopation and groove follows an inverted-U curve (Witek et al., 2014); it is small and linear in real drum patterns (Window 90) and contested (fix 989)",
    "Module 15, the groove song")
sub_cells("positions the blues at the medium-syncopation groove peak (Witek 2014)",
          "gives the blues a middling amount of syncopation (whether that is a peak is contested: fix 989)",
          "Module 21.6, the blues template", 1)
sub_cells("Definitive empirical study of inverted-U between syncopation and groove. Direct basis for Module 15 Groove and Groove Sweet Spot.",
          "An early empirical study of an inverted U between syncopation and groove, on fifty drum breaks; contested for real music (fix 989). Source for Module 15 Groove.",
          "the reference list, row 68", 1)
sub_cells("Establishes the inverted-U relationship between syncopation and groove; grounds the blues shuffle’s position at the medium-syncopation peak. Window 15.",
          "Reports an inverted-U relationship between syncopation and groove in a laboratory set; contested for real music (fix 989). Window 15.",
          "the blues citations", 1)

# ---------- nine further places, ruled by judging research (HOSTILE_v57_part1, 1 Jan 18:31) ----------
# fix 988
sub(par_with("When singers perform together, their heart rates synchronize through shared breathing imposed by phrase structure."),
    "When singers perform together, their heart rates synchronize through shared breathing imposed by phrase structure. Unison singing produces stronger physiological coupling than harmony or parts. The simpler the music, the stronger the synchronization.",
    "When singers perform together, their heart rhythms tend to move together, most clearly in a chant of long, regular phrases (Vickhoff and others 2013: eleven singers, five measured closely). The study compared no parts against unison, no tempos and no phrase lengths, so nothing here says which of those is best (fix 988).",
    "Window 3, the text")
sub_cells("Design spec: Phrase lengths of 5–8 seconds at performance tempo optimize cardiac synchronization. The convergence tone (sustained vowel) is a breathing synchronization tool.",
          "Design spec (a working convention, not a finding: fix 988): long, regular phrases where the song is for singing together. The study named no best length. The convergence tone (sustained vowel) is kept as a craft device.",
          "Window 3, the design line", 1)
sub_cells("Vagal engagement. Cardiac sync territory. Emotional arrival.",
          "The slow, long-phrased convention (fix 988). Emotional arrival.",
          "Module 0, the body question", 1)
sub_cells("Three synchronization channels (motor, cardiac, social-neural). Basis for synchronization channel design spec.",
          "Three synchronization channels (motor, cardiac, social-neural). Background to entrainment; the engine's tempo bands are a convention (fix 988).",
          "the reference list, Clayton", 1)
sub_cells("Slow-tempo music reliably produces parasympathetic dominance: heart rate deceleration, increased HRV, reduced cortisol. Grounding for parasympathetic activation mechanism.",
          "By its title (Neurovisceral integration in cardiac and emotional regulation) not a study of music, and not read for this paper; the claim once entered here, that slow music reliably slows the heart, is struck (fix 988).",
          "the reference list, row 96", 1)
# fix 989
sub(par_with("The Koelsch–Vuust–Friston framework defines precision as the inverse variance of a prediction"),
    "(an inverted U for syncopation, said to replicate across cultures)",
    "(an inverted U for syncopation, said to replicate across cultures; contested for real music: fix 989)",
    "Window 67")
sub(par_with("Geary (2024) transcribed the drums of 100 top-ten pop songs"),
    "found the wish to move highest at middling syncopation.",
    "found the wish to move highest at middling syncopation in their fifty breaks.",
    "Window 119")
sub_cells("Window 47: inverted U", "Window 47: a count (fix 989)", "Module 27.10, Table AD", 1)
# ---------- three places that still cited the struck or the corrected source (formulas, 1 Jan 20:30) ----------
sub_cells("3. Parasympathetic Activation by Slow Music (Thayer & Siegle, 2002)",
          "3. Calm with slow music (a working convention; its source, Thayer & Siegle 2002, is by its title not a study of music and was not read: fix 988)",
          "Window 13, row 3", 1)
sub(par_with("A sustained vowel on an emotionally weighted word. Forces shared breathing, synchronizing heart rates via the vagus nerve."),
    "Forces shared breathing, synchronizing heart rates via the vagus nerve. Open-voweled words: \"rise,\" \"free,\" \"now,\" \"hold.\" At least two beats at tempo. Sustained tone of 3–5 seconds triggers the vagal response.",
    "A craft device for a room singing together (that a tone of a given length does a given thing to the heart is not shown: fix 988). Open-voweled words: \"rise,\" \"free,\" \"now,\" \"hold.\" At least two beats at tempo.",
    "the Room Engineering Toolkit, the convergence tone")
sub(par_with("For the collaborating musician after chord structure and lyric are frozen."),
    "(11) Chorus phrases allow 3–5 second exhale (Vickhoff vagal sync).",
    "(11) Chorus phrases are long and regular where the song is for singing together (a convention: fix 988).",
    "Part XII, the melody checklist, item 11")

sub(par_with("Window 3: Cardiac Synchronization (Vickhoff)"), "Window 3: Cardiac Synchronization (Vickhoff)", "Window 3: Singing Together (Vickhoff)", "Window 3, the heading")

d.save("Luthier_v57_draft.docx")
print(len(changed), "places changed:")
for w in changed: print(" -", w)
