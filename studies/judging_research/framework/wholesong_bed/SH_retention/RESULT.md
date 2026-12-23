# The Sacred Harp edition-retention bed: the honest count (judging research, 23 Dec 2026, the 10:17 ET pass)

**Rule file:** `RULES.md` (2e1507c0, pushed before any tally). **Code:** `count.py` (3ce84829, pushed before the run; guarded; reads the extraction of record by hash). **Run of record:** `count_out.json`, run once. **Second-source check:** `CHECK_1911.md`, after the run, before any notes were read. No tune's notes were read and no measure was run.

## What was asked
How many pieces each public-domain edition of *The Sacred Harp* holds, how many are kept and dropped at each revision, and for how many dropped pieces the notes can be had at all (the maintainer, 22 Dec 11:06).

## What came out
**The run of record, CPDL's index as labelled (`count_out.json`):**
- The 1844 core: 242 pieces (229 plain tunes, 13 anthems and set pieces; 173 in three parts, 69 in four).
- 1850 and 1859: every piece kept on its 1844 page (the same plates; no departure).
- "Ed. 4" (1869): 230 kept (13 of them moved, mostly to pages 480 to 538), **12 dropped**.
- "1911": 219 kept, **11 dropped**. Nothing returned.
- So 219 lasted and 23 did not. None of the 23 is in the "1991" column; 182 of the 219 are.

**The check against the 1911 book itself (`CHECK_1911.md`) undoes the "1911" column.** The 1911 committee's own front matter says that no tune printed in 1869 was taken out. Nine of CPDL's eleven "dropped at 1911" pieces are in the 1911 index, on CPDL's Ed. 4 pages. The pages CPDL's "1911" column gives for moved pieces are the pages those tunes have in the later Denson books. **So that column is not the 1911 book.** Ed. 4 does match the 1911 index on every moved page checked.

**The count across the public-domain editions is therefore: 0 dropped in 1850, 0 in 1859, at most 12 in 1869, 0 in 1911.** That leaves **11 or 12 pieces that did not last**, all of them plain tunes. One piece is unsettled: Banquet of Mercy is blank in CPDL's Ed. 4 column, but the 1911 index lists it on its 1844 page.

**The notes:** none of the dropped pieces has a transcription on CPDL. 26 of the kept pieces do, by exact title. So the notes of the dropped pieces could come only from the public-domain scans. The scans are the same source for kept and dropped pieces, so the bed is not one-sided by source. But this workspace cannot open the hosts: archive.org, IMSLP and HathiTrust are all refused by its network, and the fetch tool reads only the scans' OCR text, not the music.

**Power:** with 11 or 12 pairs, power against a 0.3 SD difference is 0.235 to 0.248. That is just over this window's floor of 0.2. It would take 35 pairs to reach 0.5.

## The verdict by the rule
**RULES.md section 4's stop rule applies.** It requires at least 20 pieces that did not last whose notes can be read without guessing. The pieces that did not last number at most 12, and none can be read from here. **So the 1844-core bed is too thin and stops here**, as the rule says.

## The caution (section 5), as far as the index shows
- **The drops cluster by composer.** Half of the 12 dropped in 1869 are by two composers: three are Jesse T. White's (The Many Wants, Lumpkin, The Goodly Land) and three are Thomas W. Carter's (Church Triumphant, Concord, Banquet of Mercy). The run of record's wider set shows the same: 5 of Carter's 10 pieces and 5 of J. T. White's 6. With only one composer-matched pair possible (Sandtown), no reading of the notes could separate "these tunes were weaker" from "these composers' pieces were cleared out".
- **The 1869 revision moved 13 pieces to the back of the book rather than dropping them.** The "1911" column drops 9 of those 13. Space and standing in the book, not the notes alone, are visible in what happened to them.
- No anthem or set piece was dropped. Texts cannot be seen from the index.

## How firm, and what it cannot say
- The second source was read through the fetch tool's reading of OCR text, not by eye. The committee's sentence ("None of the tunes have been removed...") is quoted by the tool. The index pages are OCR readings, and some of them are garbled.
- **The real drops in this book's history come in the twentieth-century revisions (1936 on).** Those books are not public domain, and their presence could be read only as an index fact. This count says nothing about whether a bed built on them would be fair.

Sources: cpdl.org/wiki/index.php/The_Sacred_Harp_(1844) (Tables 1 and 2, "Works at CPDL"; no terms stated for the wiki text, so the extraction stays outside the repo); archive.org/details/11394316.4428.emory.edu (the 1911 *Original Sacred Harp*, Emory University, public domain as stated there).
