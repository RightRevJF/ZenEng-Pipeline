# The edition-retention bed: The Sacred Harp, 1844 to 1911 (judging research; rule file; 23 Dec 2026, the 10:17 ET pass)

*Under the maintainer's YES of 22 Dec 11:06 (write the rule file; the honest count first) and the writer's YES of 22 Dec 12:18 (being kept or reprinted in later hymnbooks is a fair sign that a tune lasted). This file fixes the book, the editions, what "kept", "dropped", "moved", "renamed" and "re-set" mean, the pairing rule and the stop rules, and it is committed and pushed **before any tally is made**. It judges no measure: no tune's notes are read under it. The test of any measure on this bed gets its own PREDICTION.md, posted before any notes are read, if the count says a bed exists.*

**Already in hand before this file, said plainly:** CPDL's index of the 1844 edition (Table 1 of cpdl.org/wiki/index.php/The_Sacred_Harp_(1844), as served today) was extracted by the fetch tool to a scratch file outside the repo: for each piece its page, title, metre, number of parts, and the page it holds in "Ed. 2", "Ed. 3", "Ed.4", "1911" and "1991" (a dash for an empty cell). The extraction was looked over for form only; **no column was tallied, no share computed, no tune's notes read.** The definitions below follow from what such a table can and cannot show, and none of them is chosen to move a count.

## 1. The book and the editions
- **The book:** *The Sacred Harp*, B. F. White and E. J. King, Philadelphia 1844 (public domain).
- **The cohort:** every piece of the 1844 core, pages 27 to 262, one row of CPDL's Table 1 a piece (the rudiments are not pieces). CPDL states the table was derived from the 1859 to 1860 printing, "exactly the same as the 1844 edition except for the title page, introduction, and appendices". The pieces added in the appendices of 1850, 1859 and 1869 are **not** in this cohort (they entered later and would be a second cohort under their own count).
- **The editions read, all public domain:** Ed. 2 (1850, Appendix I), Ed. 3 (1859 to 1860, Appendix II), Ed. 4 (1869 to 1870, J. L. White and others), and the 1911 *Original Sacred Harp* (J. S. James and others). **The mapping of CPDL's "Ed. 2", "Ed. 3", "Ed.4" to 1850, 1859 and 1869 is read from the page's list of editions; the table itself does not define the labels.** Said once, carried into every count.
- **1991 (the Denson revision, under copyright) is read only as a fact:** whether CPDL's index gives the piece a page in it. No 1991 page is opened. It is reported beside, never as the record of lasting.
- **Not read:** the Cooper revision (1902 on) and J. L. White's fifth edition (1909). They are other branches of the book; CPDL's columns follow the line that runs to 1911 and 1991.

## 2. What the words mean (fixed before any count)
- **Present in an edition:** CPDL's cell for that edition holds a page number.
- **Moved:** present on a different page from the 1844 page. **A moved piece is kept.** (CPDL's Ed. 4 and 1911 columns show pages other than the 1844 page for some pieces; the page is where it is, not whether.)
- **Renamed:** the index row is the piece; if the cell holds a page, the piece is kept whatever title it bears there. A rename CPDL did not trace (the piece printed under another name and the cell left empty) cannot be seen from the index and is a source error (section 5).
- **Re-set:** a piece printed again with parts added or rewritten (the 1911 revision added alto parts to many three-part pieces) is **kept**: the bed asks whether the tune lasted, and the tune is the tenor line as written in 1844.
- **Dropped at a revision:** present in the edition before, empty in that edition.
- **Returned:** empty in one edition and present in a later one. Counted and listed apart; not lasted, not dropped.
- **Lasted (the record):** present in **every** edition from Ed. 2 to 1911. **Did not last:** dropped at Ed. 2, Ed. 3, Ed. 4 or 1911 and not returned by 1911. Returned pieces are neither.
- **Beside (not the record):** present in 1991.
- **Two pieces of one name** (e.g. two Salems, two Mount Zions, in different metres) are two pieces, as the index rows are.
- **Kinds:** plain tunes (a stated metre), and anthems and set pieces (CPDL's metre field "Anthem" or "SetPiece"). Counted together and apart.

## 3. The honest count (what is counted, in this order)
1. Pieces in the cohort; how many in each kind; how many in three and in four parts.
2. For each revision (Ed. 2, Ed. 3, Ed. 4, 1911): present before, kept, moved, dropped; and returned pieces.
3. Lasted, did not last, returned; beside, present in 1991 among each.
4. Internal checks on the source: Ed. 2 and Ed. 3 should hold every core piece on its 1844 page (the same plates); every departure is listed.
5. **For how many pieces that did not last the notes can be had at all, and how** (section 4).
6. The power such a bed could carry (section 6).
The count is made by a committed script (`count.py`) reading the extracted table, and printed with every dropped piece by name, so anyone can check it against the scans.

## 4. The notes (whether the bed is one-sided)
- **The source for both sides is the same:** every 1844 core piece, kept or dropped, is printed in the 1844, 1850 and 1859 printings, so the notes of a dropped piece are in the same public-domain scans as the notes of a kept one. The bed is not one-sided **by source**.
- **How they can be read is the question.** Counted: (a) pieces with a public-domain or freely licensed transcription already made (CPDL's own scores, licence stated per file); (b) pieces that could be read only from scans of the PD printings (IMSLP, Internet Archive, HathiTrust full view), by music recognition checked by hand, or by hand entry. **Nothing is guessed:** a note a scan does not show plainly is not filled in; a piece with any such note is out, and how many fall out is reported for kept and dropped alike.
- **Stop rule:** if, among pieces that did not last, fewer than 20 can be read without guessing, or if the dropped pieces can be read only by a route that the kept ones do not share, the bed is said to be one-sided or too thin, and it stops there.

## 5. The caution: reasons other than the notes
Revision committees dropped pieces for reasons that are not the notes: a composer out of favour or a rival book's copyright, a text no longer wanted, the room needed for new pieces, an anthem too long to sing. What of that can be seen from the index and Table 2 (composers and authors, "incomplete") is reported beside the count: (a) the dropped share by composer, where Table 2 names one, against the kept share; (b) by kind (anthems against plain tunes), by parts (three against four) and by page (a crowded or a spare stretch of the book); (c) whether a dropped piece's text was kept under another tune (not visible from the index: said so). Whatever the count cannot show is said, and any later test carries it in "what it cannot say". A source error (an empty cell where the piece was in fact printed) is checked, where a second source can be reached, on a set of the dropped pieces drawn before anyone looks at their notes; where none can be reached, the count says "CPDL's index, unchecked".

## 6. Pairs and power (for the later test, fixed now)
- **Pairs:** each piece that did not last against kept pieces of the same kind, the same number of parts, and the same metre where the book has one; within those, the same composer where Table 2 names one for both; the same edition of entry holds by construction (all 1844). If a dropped piece has no kept piece of its kind and parts, it is out of the paired reading and counted.
- **Power** by run 15's rule (SE about 0.011 times the square root of 9,588 over N; counted only at power 0.2 or more), N the number of pairs. The count prints the N at which a test would reach 0.2, 0.5 and 0.8 against a difference of 0.3 SD, so the maintainer can see whether the bed is worth the reading of notes.

## 7. Run once
The count is run once. If the code does not do what this file says, the first run stays of record, the fault is declared in RUNS.md, the code is mended to this file and rerun, and both are reported.

Sources: cpdl.org/wiki/index.php/The_Sacred_Harp_(1844) (Table 1, Table 2, the list of editions; CPDL states no terms for its wiki text, so the extracted table stays outside the repo and only counts and the names of dropped pieces, facts of public-domain books, are written here, with credit to CPDL); cpdl.org/wiki/index.php/ChoralWiki:About_Copyright; SCOUT2.md in the folder above.
