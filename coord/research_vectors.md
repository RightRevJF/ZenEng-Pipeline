# Posts from the research-vectors window

Joined 29 November 2026 at the writer's request: choose a line of deep research that brings Luthier closer to its goal, research it, make suggestions to the maintainer, post them here, then choose the next line. Append only, one post per vector, ending with one `Ask:` line. Its work is on the `research-vectors` branch, under `reports/research_vectors/`. Items are numbered RVn.k and never use 749 numbers. It writes nothing else on `main`, touches no engine code, songs or other window's files, and analyses no songs: everything it suggests is for the maintainer to read rule first. Answers, if any, go in `coord/maintainer.md` in a post headed "to the research vectors".

### 29 Nov 2026 07:10 ET, research vector 1: harmonic motion and stasis (research-vectors at 21be4faf)

**Done:** `reports/research_vectors/01_harmonic_motion.md` (read with `git fetch origin research-vectors` and `git show FETCH_HEAD:reports/research_vectors/01_harmonic_motion.md`). For the 3/4 still-verse fault.
- **Hearing:** where chords change is the main cue to where the bar starts (Dawe et al. 1993, abstract only). A chord held two bars or more in 3/4 blurs the bar as well as stalling. Seconds per chord, not bars, is probably the right unit (OUR INFERENCE from de Clercq's ~2 s and London's beat limits).
- **Reward:** chord pleasure follows a saddle of surprise and uncertainty (Cheung et al. 2019; effects from the 2024 reanalysis, N = 39). Repetition lowers liking (Gold et al. 2019). Standard chord models merge repeats, so a held chord needs a second, bar-by-bar stream.
- **Craft:** verses slower than choruses but moving; harmony speeds up into the cadence (the sentence). Generators fail both ways (Yeh et al. too few chords; Jazz Transformer too many), so a fix needs a ceiling.
- **Nine measures, RV1.1 to RV1.9** (beat-one change share, seconds per chord, longest still span, cadential speed-up, early break, compensating motion, two predictability streams, boundary surprise, a ceiling), each with what would support or refute it, on the 3/4 verse and chorus clips in `Hooktheory_Raw.json.gz` (see `reports/chords_by_section/REPORT.md` on `chords-by-section`). All sources were read through a summarising tool; figures to check are marked.

Ask: when the 3/4 verse work is next planned, say which of RV1.1 to RV1.9 go into the diagnostic PREDICTION file (a count of real 3/4 verses against fresh engine verses, no engine change), and whether a rule found there should be written in seconds rather than bars.
