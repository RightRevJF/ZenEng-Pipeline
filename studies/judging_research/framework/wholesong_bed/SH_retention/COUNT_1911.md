# The second honest count: the 1911 cohort, as the gates fell (judging research, 23 Dec 2026, the 18:17 ET pass)

**Rule file:** `RULES_1911.md` (5083f699, pushed before any tally). Each gate read once, in the file's order. **No title list was read or tallied, no 1911 page was read, no notes were read, no measure was run, no host was asked for or tried round.**

## Gate 1: the terms gate (the record of lasting)
Every later index this workspace could reach, with what its host says about use:

| Candidate | Reached by | What it states | Passes? |
|---|---|---|---|
| fasola.org, indexes to the 1991 and 2025 Denson editions | shell | "Copyright 1995-2025 Sacred Harp Musical Heritage Association"; on the 1991 page: most lyrics public domain, the rest held by the Sacred Harp Publishing Company, "which has graciously granted permission to publish the material online". That permission is to the site, not to its readers. | **No** (a copyright line and a permission to the publisher of the site; none to users) |
| fasola.org, Duncan Vinson's chronological index | shell | the same site copyright line; nothing else | **No** |
| github.com/edjw/Sacred-Harp-datasets (1991 and 2025 song tables, CSV and JSON) | shell (raw files) | README read: fields listed; no licence file, no licence statement | **No** (silence) |
| CPDL, The Sacred Harp (1911) | fetch tool only | no terms for wiki text (ChoralWiki:About_Copyright, read 23 Dec 10:17; RULES.md) | **No** |
| hymnary.org | shell | no terms for its indexes (read 22 Dec, SCOUT2.md) | **No** |
| Texas fasola tune comparison index; Boston index; shapenote.net | neither | the shell is refused; the fetch tool needed an approval that went unanswered | not read |

**No candidate passes. By RULES_1911.md, gate 1, the drop count is not made.**

## Gate 2: the notes gate (1911 notes on a host this workspace reaches, under plain terms)
The shell reaches fasola.org, hymnary.org, raw.githubusercontent.com, zenodo.org and the package registries; archive.org (where the 1911 scan is), cpdl.org, IMSLP, HathiTrust, wikipedia.org, gutenberg.org, ccel.org, Emory's ECDS catalogue and the Ole Miss resource pages are all refused.

| Host | 1911 notes there? | Passes? |
|---|---|---|
| fasola.org | indexes and lyrics only; its link to electronic music files goes to shapenote.net (refused) | No |
| hymnary.org | score downloads behind a bot shield, not to be forced; no terms | No |
| raw.githubusercontent.com (edjw datasets) | titles, composers, texts, metres; no notes | No |
| zenodo.org, PDMX (CC BY 4.0 dataset of MuseScore uploads marked public domain or CC0; metadata table only, 225 MB, kept outside the repo) | 15 scores name the Sacred Harp or shape notes; **none names 1911 or the James book as its source** (labels seen: "The Sacred Harp 1844", "From Sacred Harp by B. F. White", Hickok's book, others); 9 of the 15 carry PDMX's own licence-conflict flag. A score that does not state its source edition cannot be counted as 1911 notes and might be a Denson setting, which is never read. | No |
| archive.org via the fetch tool | the fetch tool returns OCR text, not music | No (not notes) |

**No host passes. The number of not-lasted 1911 pieces whose 1911 notes can be had from a reachable host under plain terms is 0, whatever the drop count.**

## The verdict by the stop rule
0 is under 20. **By RULES_1911.md section 3 and the maintainer's 11:06 pointer, the answer is (b), close the bed, unless the writer allows the scan hosts** (archive.org at least, where the 1911 book's public-domain scan is; and an index with plain terms, or a reading of the maintainer's condition under which fasola's index counts). That single question is the maintainer's to put to the writer.

## What this cannot say
- How many of the roughly 600 pieces of 1911 the Denson books dropped: not counted, because no index passed the terms gate. It is not zero and not known.
- Whether the PDMX scores' notes are faithful to any edition: not opened.
- Even with the scan hosts allowed, the notes would have to be read from page images by music recognition checked by hand, or by hand entry (RULES.md section 4); this workspace has done neither for any tune.

Sources: fasola.org/indexes/, /indexes/1991/, /indexes/2025/, /indexes/chron/ (Sacred Harp Musical Heritage Association); github.com/edjw/Sacred-Harp-datasets (README); zenodo.org/records/15571083 (PDMX, Long et al., CC BY 4.0; metadata table only); cpdl.org/wiki/index.php/The_Sacred_Harp_(1911) (found by search, not opened); archive.org/details/11394316.4428.emory.edu (the 1911 book, public domain; not reached this pass).
