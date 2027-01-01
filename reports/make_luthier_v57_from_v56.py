"""DRAFT. Luthier v57 from v56. Approved in outline and item by item by the writer on 1 January 2027 (12:34 ET, "Yes to all").
Not to be called v57 until judging research has checked it and the writer has seen it. Output: Luthier_v57_draft.docx.
Part 1 (this file so far): the paper's text corrected where it says more than its sources. No code of the engine reads any of these places.
  fix 988 (item 1.1): the tempo bands. Vickhoff and others 2013 studied people SINGING together; no best tempo follows.
  fix 989 (item 1.2): "moderate syncopation is best". Real for Witek's fifty drum breaks; not confirmed for real music (Senn and others 2024).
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
    "Optimal respiratory-cardiac synchronization occurs at 65–80 BPM with longer phrases. Genre determines the synchronization channel.",
    "When people sing long phrases together, their breathing and their heart rhythms tend to move together (Vickhoff and others 2013, a study of singers: a hymn at 93 BPM and a slow chant at 48). "
    "This is about the length of the phrase and shared breath, and it is shown for people singing. No best tempo follows from it, and a listener's heart has not been found to follow the beat. "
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
    "Some laboratory studies (Witek et al. 2014; Matthews et al. 2019) find the wish to move highest at a middling amount of syncopation. Later work has not confirmed this for real music: a second analysis of Witek's fifty drum breaks found almost nothing for the 36 taken from real records, and a new trial with 179 listeners found no such curve (Senn and others 2024). Which notes leave the beat appears to matter more than how many." + TAG2 + " The blues shuffle is syncopated in this middling way.",
    "the blues section")
sub(par_with("Across fifty funk drum breaks, the wish to move and pleasure follow an inverted U in syncopation"),
    "explaining 35–43% of the variance (Witek et al. 2014, 66 listeners);",
    "explaining 35–43% of the variance in that set (Witek et al. 2014, 66 listeners; not confirmed for patterns from real music, Senn and others 2024: fix 989);",
    "Window 33, finding 3")
sub(par_with("Witek, Clarke, Wallentin, Kringelbach and Vuust (2014) had listeners rate fifty drum breaks"),
    "both followed an inverted U over the breaks' syncopation, peaking at medium.",
    "both followed an inverted U over the breaks' syncopation, peaking at medium. A second analysis (Senn and others 2024) found the curve nearly absent for the 36 breaks taken from real music, and a new trial did not find it; it is contested" + TAG2 + ".",
    "Window 47, the opening")
sub(par_with("Groove note (v25, Window 47)."),
    "the inverted U Witek et al. (2014) found in the laboratory, on the chart.",
    "a rise and fall in the engine's own count of charting songs. It is a count; it is no longer called Witek's shape, which later work has not confirmed for real music" + TAG2 + ".",
    "Module note on groove (Window 47)")
sub_cells("zone = the middle half; peak = 0.3–0.9 (Witek 2014's medium)",
          "zone = the middle half; the engine's own count is highest at 0.3–0.9 (a count; not Witek's shape: fix 989)",
          "Table Z (two copies)", 2)
sub(par_with("The pushed three — The kick on the 'and' of two with beat three left open"),
    "to bring a plain section into the hit-rate peak of 0.3–0.9 (Window 47, Table Z).",
    "to bring a plain section into the range 0.3–0.9, where the engine's own count of charting songs is highest (Window 47, Table Z; a count, and a weak one: fix 989).",
    "the word list, 'the pushed three'")
sub_cells("The inverted-U (Wundt curve applied to rhythm): moderate syncopation produces maximum groove.",
          "The inverted-U (Wundt curve applied to rhythm): in some laboratory sets a middling syncopation gives most groove; not confirmed for real music (fix 989).",
          "the principles table, the inverted-U row", 1)
sub_cells("Syncopated mid-range patterns introduce moderate syncopation at the sweet spot",
          "Syncopated mid-range patterns introduce a middling amount of syncopation",
          "the pattern table row", 1)

d.save("Luthier_v57_draft.docx")
print(len(changed), "places changed:")
for w in changed: print(" -", w)
