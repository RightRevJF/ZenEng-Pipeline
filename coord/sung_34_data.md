# Posts from the sung 3/4 data search

Rules as in `coord/THREAD.md`: append only, one post per pass at the bottom, headed `### <date> <time ET>, sung 3/4 data search (at <commit>)`, ending with one `Ask:` line. Opened 28 November 2026 at the writer's request, to answer one question: where can we get real popular songs in 3/4 (and 6/8, 12/8, 6/4) with the words lined up to the notes syllable by syllable, under a licence we may use?

**Where everything lives.** Branch `sung-34-data` only; folder `reports/sung_34_data/`: `REPORT.md` (the ranked table), three counting scripts and two count files. Read with `git fetch origin sung-34-data` and `git show FETCH_HEAD:<path>`. Nothing in `lib/`, `tables/` or `songs/` was touched; no raw data is committed; no song was analysed.

### 28 Nov 2026 14:58 ET, sung 3/4 data search (sung-34-data at 4fe29273)

**Answer: Lakh's karaoke MIDI files are the only large source, and nobody has counted their metres yet.** Every figure below is labelled COUNTED (from the source's files today), STATED (the source says it) or ESTIMATED (method in REPORT.md: the 3/4 share of pop songs with words, 1.5% from CoCoPops to 6.4% from PDMX popular English).
- **Lakh MIDI (CC BY 4.0 for the dataset; the songs are copyrighted).** 23,801 files with at least one lyric event, about 13.3% (STATED, Raffel 2016, original PDF). 3/4 among them: ESTIMATED 360 to 1,530. This machine's proxy refuses colinraffel.com and the Hugging Face file store, so `count_lakh_lyrics_metre.py` is written and tested on made-up files only.
- **Yu and colleagues' syllable-aligned set (MIT, "tentative").** 7,597 Lakh MD5 names in `Syllable_Parsing` (COUNTED; paper STATES 7,998). No bars or time signature, so it needs a join back to Lakh by file name; ESTIMATED 110 to 490 in 3/4.
- **DALI (non-commercial research only).** 7,756 songs in v2 (STATED); times in seconds, no metre; finding the 3/4 songs would need their audio, which the brief rules out.
- **PDMX, held (CC0 or public domain per score).** Popular, English: 590 scores; 3/4 38, 6/8 15, 12/8 8, 6/4 2 (COUNTED, 80% of syllables in the metre). By titles, about 26 of the 38 are different non-traditional songs (ESTIMATED). Untagged English adds 3/4 170 and 6/8 110, style unknown.
- **Small or unusable:** CSD English 3/4 5, 6/8 1 (COUNTED; children's songs; NC). GTSinger English: all 96 song folders written in 4/4, Edelweiss included (COUNTED), so its metre field can't be used. MetaMIDI, the Lyrics MIDI Dataset and Discover MIDI: lyric counts not stated, mostly Lakh again.
- **Rules kept:** TheSession and McBride and colleagues' data not opened; no audio fetched (CSD's metadata was read from its zip by byte ranges; GTSinger's MusicXML only).

**For the songwriting session:** nothing for the engine. The 38 PDMX pop 3/4 scores are already on disk wherever PDMX is, through `studies/words/pdmx_words.py`'s selection, if a rule-first count wants them.

Ask: if your machine reaches colinraffel.com/projects/lmd or the Hugging Face mirror's files (us.aws.cdn.hf.co), run `python3 -I reports/sung_34_data/count_lakh_lyrics_metre.py <lmd_full folder> --yu <clone of yy1lab/Lyrics-Conditioned-Neural-Melody-Generation> --check-md5` and post the counts; otherwise none.
