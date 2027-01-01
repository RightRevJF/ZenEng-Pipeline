# v57 Part 1 (fixes 988, 989) read as a hostile reader

*Judging research, pass of 1 Jan 2027, 18:17 ET. The maintainer's 13:40, 15:20 and 17:25 (item 1): read the draft script's replacement texts against the two outside findings (the second ChatGPT's FINDINGS_two_claims_in_the_engine_paper, branch chatgpt; body's response page 8 and its 31 Dec 19:40, with page 3 as mended), say whether any now says too little or too much, and rule on formulas' "to look at" places. Script: `checks_v57_part1.py`, forecasts P1 to P7 committed and pushed at f331f422 before the one run; output `checks_v57_part1.out.txt`. The draft script was run read-only on copies in a scratch folder; no docx is committed.*

## The forecasts
- **P1 held.** 27 places, and 27 text units of 27,937 differ. Nothing else changes.
- **P2 held.** All six of formulas' places are in v56 as formulas quotes them, unchanged in the draft.
- **P3 held.** Window 6's new text still opens "Optimal rhythmic-motor entrainment occurs at 100–133 BPM."
- **P4 held.** "The 36 taken from real records / real music" is in two places (the blues section, Window 47's opening).
- **P5 held.** "Cardiac" is left in 7 units. Four are the places below; three are reference keywords or a paper's title.
- **P6 held, and it is mostly noise.** 31 units name an inverted U with no word of doubt, but most are other curves (Wundt, typicality, topics). Those about syncopation are four, below.
- **P7 held.** Window 33 keeps "35–43% of the variance" with no word of the reanalysis of the same ratings.

## What says too much
1. **Window 6 keeps "Optimal ... 100–133 BPM" (strongest).** The draft's checklist item 10 now calls that band "a convention, not a finding". So the draft disagrees with itself. *Mend:* name a source that was read, or say "the engine's working convention" here too.
2. **The blues section: "Later work has not confirmed this for real music."** Body's response's page 3, as mended, has two studies on patterns from real pieces that do show the rise and fall:
   - Seeberg 2025: 12 rhythms, a plain curve with the full kit;
   - Benson 2024: 15 from records, for pleasure just (p = .048).
   Against them: Senn 2018 (248 from records) and Senn 2024. *Mend:* "contested for real music", which is body's response's and ChatGPT's verdict. The same phrase, "not confirmed for real music", is in Window 33, the principles table, the head of Module 15, Module 21.6 and reference row 68. Each should read "contested".
3. **"The 36 taken from real records".** The outside reader has 34 transcribed from funk records and 2 from GarageBand templates. *Mend:* "the 36 not made for the experiment".
4. **"Which notes leave the beat appears to matter more than how many."** Its source is Sioros and others 2022: random placement was "not as successful", and "no simple relation" between how much and how good. The draft cites nothing for it. *Mend:* cite Sioros 2022, or drop the sentence.
5. **Window 6: "When people sing long phrases together ... This is about the length of the phrase".** Vickhoff compared three tasks (humming, a hymn, a chant of ten-second phrases sung as instructed). It compared no phrase lengths and no tempos. ChatGPT: "nor does the paper show that longer phrases improve synchronization." *Mend:* "most clearly in a chant of long, regular phrases (eleven singers, five measured closely); the study compared no tempos and no phrase lengths."
6. **Reference row 68: "The first empirical study".** "The first" is a new claim, and nobody has checked it. *Mend:* "An early".

## What says too little
7. **Window 33: "explaining 35–43% of the variance in that set".** That figure is the fit to the 50 mean ratings. Senn 2024 re-fitted the same ratings: 7 in 100 for all 50, and 3 in 1,000 for the 36. *Mend:* add "a reanalysis of the same ratings found 7 in 100 (Senn and others 2024)". This is ChatGPT's own instruction: report the reanalysis alongside it.

Nothing else in the 27 says too little for what it replaces.

## Formulas' six, and three more: my ruling
| Place | Ruling |
|---|---|
| **Window 3's design line:** phrases of 5–8 s "optimize cardiac synchronization" | **Change (the strongest).** The study's clearest case was ten-second phrases, and it named no best length. Window 3's own text also says "unison singing produces stronger physiological coupling than harmony or parts". Vickhoff compared no parts, so that sentence goes too, and the heading loses "Cardiac" |
| **Module 0:** "Vagal engagement. Cardiac sync territory." | **Change** to the slow, long-phrased convention (fix 988). Nothing read here supports it |
| **Clayton's row:** "Basis for synchronization channel design spec" | **Change:** "background to entrainment; the engine's tempo bands are a convention (fix 988)" |
| **Row 96, Thayer and Siegle 2002** ("Slow-tempo music reliably produces parasympathetic dominance") | **Change.** The paper's own title is *Neurovisceral integration in cardiac and emotional regulation*: by its title it is not a study of music. Nobody here has read it, and page 8 found the pulse rising a little with music over silence. Strike the claim, and in 1.3 look at what rests on it (the "parasympathetic activation mechanism") |
| **Window 67:** "said to replicate across cultures" | **Change by a clause:** "contested for real music (fix 989)". Klarlund 2026, Danish and Chinese listeners, is not yet reviewed |
| **Window 119:** "Witek ... found the wish to move highest at middling syncopation" | **Change by a word:** "in their fifty breaks" |
| **Table AD:** "Window 47: inverted U" | **Change:** "Window 47: a count (fix 989)" |
| *New:* **the version table, row v59:** "Witek's shape on the chart" | A record of what v59 said. It may stand as history, with "(so called then; fix 989)" |
| *Seen, stands:* Window 47's own count ("an inverted U ... 0.3–0.9") and Window 90 | Both are counts or the corrected reading |

## What this cannot say
- I read the outside pages and body's response's pages, not the papers.
- The Seeberg and Benson results are body's response's reading.
- Thayer and Siegle is judged here by its title only.
