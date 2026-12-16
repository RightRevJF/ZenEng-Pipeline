# The Open Hymnal Project's own public-domain statement (recorded 16 Dec 2026, 02:3x ET, before any span is read)

The maintainer's condition (22:00, 15 Dec): before fetching, confirm and record the Open Hymnal Project's own statement that its tunes are public domain; raw files outside the repository; never Hymnary's downloads, never TheSession.

**Source.** The project's files as mirrored at github.com/mzealey/openhymnal (commit d35811b2, 21 Jan 2017; "This repository is clone of all the data that is found on the Open Hymnal project (http://openhymnal.org/)"), cloned to `/home/claude/corp/openhymnal`, outside the repository. The site itself (openhymnal.org) could not be fetched from here this pass. **Said plainly:** the clone was made in order to read the statement, which is carried in each score's own header; only headers were read before this file and the rule mapping were committed.

**The project's words, in every score's preamble (301 of 305 files):** "% 1) It must be in the public domain or freely distributable" (the maintainer Brian J. Dumont's first criterion for adding a hymn), and "I have gone through serious efforts to make sure that no copyright mistakes make it into this database."

**The statement per score, in its own header.** 284 of 305 scores carry the line `C: copyright: public domain.  This score is a part of the Open Hymnal Project, <year> Revision.` Of the other 21, the header names the tune as public domain in 17 (for example "Music and Setting: public domain", "Tune public domain", "Melody, public domain", "Music copyright: public domain"), with copyrighted words or setting, which this test does not read (it reads the tune's pitches only). Two say the tune is **not** public domain ("Sondance", Kenneth W. Paxton 1998; "Christ My King on High", Jay C. Wingard 2011: "may be freely reproduced ... for Christian worship"), and one of these also sits in the Choir folder.

**What is used.** Only scores whose own header states the tune is public domain (`range_law.py`'s `PD_TUNE`, and the two named exclusions). The general criterion "public domain **or freely distributable**" is not enough by itself, so the two freely-distributable-but-copyright tunes are left out by licence, decided from headers alone, before any note was read. Nothing from the hymnal is copied into the repository: only file names, counts and spans.

**Credit.** The Open Hymnal Project (Brian J. Dumont, maintainer), openhymnal.org.
