# Outcome data for testing whether song shapes predict lasting

Scope note for the report writer. Read first: the data sections of the 15 Nov report (`/home/claude/zeneng-pipeline/reports/Shapes of music like story arcs.md`, lines 90 to 136) and the two earlier notes (`Grammar of great music/survival_spread.md`, `popularity_survivorship.md`). Labels: **MEASURED** = this researcher or a cited source counted or read it; **THEORY ONLY** = a claim from method or theory, not observed in these data; **OUR INFERENCE** = this researcher's reasoning from the cited findings. No TheSession.org data were opened or downloaded. No large raw data were downloaded. Nothing from the withdrawn studies is used.

Access log (MEASURED, this session, 28 Nov 2026). Direct `curl` to hymnary.org returned `robots.txt` (200), but every other page (`/terms`, `/info/terms`, `/copyright`, `/api`, `/node/42829`) returned HTTP 403 with a Bunny.net bot-challenge page that reads "This website is using a security service to protect itself from online attacks. We are checking your browser to establish a secure connection." No attempt was made to get past the challenge. The WebFetch tool could read several Hymnary pages (FAQ, copyright, forum threads, `/tunes`), and those readings are quoted below. The session proxy blocked direct connections to `www.hymnary.org`, `hymntune.library.illinois.edu`, `liederenbank.nl`, `pvankranenburg.github.io` and `archive.org`, so those were read through WebFetch only, or not at all. The 15 Nov report's `tunes_top5000.csv` is **not on disk**: a full-filesystem search for `*hymnary*`, `*openhymnal*` and `tunes_top5000*` found nothing except this session's own temporary fetches (MEASURED).

## 1. Hymnary.org: terms of use, copyright, robots.txt, API and export

### Takeaway
Hymnary.org has **no terms-of-use page, no data licence and no API statement that could be found**. Its copyright page claims copyright in the "website and special contents" and says nothing about downloading, automated access or AI. Its robots.txt allows the tune listings with a 5-second crawl delay, but the site sits behind an anti-bot shield and its robots.txt warns that "most bots will be blocked". The position is **ambiguous**. Do not fetch the full tune export or process it with AI until Hymnary's director has given written permission. Hymnary has helped academic researchers with data before, so the request is a reasonable one.

### Cited Findings
- MEASURED. The copyright page reads, verbatim: "Hymnary.org website and special contents copyright 2007-present Harry Plantinga." "Some texts, tunes, images, and other resources are in the public domain and some are copyrighted with rights reserved." "Look for a copyright notice on each hymn tune, text, or other resource for more information on usage restrictions." Asked directly, the fetch tool reported that the page contains no terms-of-use statement, no licence and no permission language. — [Hymnary copyright](https://www.hymnary.org/copyright)
- MEASURED. No terms page exists at the obvious addresses. `hymnary.org/terms` and `hymnary.org/info/terms` both returned the 403 bot challenge to curl, and WebFetch on `/info/terms` failed at the site with a client error. The FAQ and the footer link only to "Copyright", "Contact Us", "Publisher Partnerships" and "Privacy". — [Hymnary FAQ](https://www.hymnary.org/faq)
- MEASURED. The FAQ covers copying *songs*, not data: "If the song is in the public domain you are free to reprint it." "If the song is under copyright, you may purchase the song as a product from Hymnary's store." It says nothing about databases, CSV, API, bots, scraping or AI. — [Hymnary FAQ](https://www.hymnary.org/faq)
- MEASURED. robots.txt (fetched directly) contains, verbatim:
  - `User-agent: meta-externalagent` / `Disallow: /` (Meta's AI crawler is banned from the whole site).
  - For all other agents (`User-agent: *`): `Crawl-delay: 5`, plus `Disallow: /melody/search*`, `Disallow: /result/*`, `Disallow: /search/` and others.
  - A comment: "# These are technically allowed, but most bots will be blocked from accessing them via Bunny rules", followed by commented-out lines for `/*?cat=*` and `/*&cat=*`.
  - No line disallows `/tunes`.
  - [hymnary.org/robots.txt](https://hymnary.org/robots.txt)
- MEASURED. The tune listing has an "Export as CSV" link. Its URL carries `limit=170587`, and the page reads "Showing 1 - 50 of 170,587". The available columns include Tune Title, Composers, Tune Key, **Incipit**, Meter, Tune Sources, Tune Place Of Origin, Texts, **Total Instances**, Tune Is Public Domain and Id. — [Hymnary tunes](https://hymnary.org/tunes)
- MEASURED. A Hymnary contributor (Dianne Shapiro, writing for the site team) explained the CSV export in a 2020 forum thread: "The CSV gives the information from the hymnal page database table". The thread does not discuss terms. — [Hymnary forum, node 42065](https://hymnary.org/node/42065)
- MEASURED. Hymnary has supplied data for academic research before. Researcher Monty Lynn asked whether he could "download a .csv file of lyrics for academic research purposes". Harry Plantinga, "Hymnary's director", judged it "worth pursuing", and the team "couldn't have completed this research without the data and assistance of Hymnary.org". No terms or delivery method are stated. — [Hymnary node 63931](https://hymnary.org/node/63931)
- MEASURED. Contact routes: [Contact Us](https://www.hymnary.org/info/email.html?to=feedback) and [Publisher Partnerships](https://www.hymnary.org/info/email.html?to=publisher). The footer credits CCEL, the Calvin Institute of Christian Worship, Calvin University, The Hymn Society and the NEH. — [Hymnary copyright](https://www.hymnary.org/copyright)
- MEASURED. A 2015 forum reply by Dianne Shapiro says "We are allowed to create an index of the contents of a hymnal". This is about hymnal compilation copyright. It is a forum comment, not site policy. — [Hymnary node 31198](https://hymnary.org/node/31198)
- MEASURED. Hymnary defines an "instance" as "a hymn or 'number' in a hymnal or other collection". — [Definition of terms](https://hymnary.org/wiki/definition_of_terms) (cited in the earlier note, `survival_spread.md`)
- MEASURED. A University of Illinois guide says Hymnary "indexes almost 5,000 hymnals and over 1 million hymn instances". — [Illinois library guide](https://guides.library.illinois.edu/hymns/hymnindexes)

### Inferences
- OUR INFERENCE. Nothing found **permits** bulk download or machine processing of Hymnary's index, and nothing found **forbids** it either. Three things, taken together, signal that the owners do not welcome unannounced bulk automated access: the claimed copyright in "special contents" (which plausibly covers the compiled index, including Total Instances and incipit codes), the Bunny bot shield, and the robots comment that bots are blocked. The Meta AI-crawler ban is a specific signal about AI crawling, though it names only one company's crawler.
- OUR INFERENCE. The project's earlier use of a Hymnary export (`tunes_top5000.csv`, 15 Nov report) took place before the terms were read. Since that file is no longer on disk, the cleanest course is a fresh, permissioned export.
- OUR INFERENCE. Recommended action: email Hymnary through Contact Us, addressed to Harry Plantinga as director. Ask permission to export the full tune list (about 170,587 rows, with Incipit, Meter, Total Instances, Composers, Id and first-publication date if available), to analyse it with software including AI tools for non-commercial research, and to publish aggregate results. Ask also whether a per-instance table with hymnal publication years can be supplied, since that would give a dated outcome. Jason should send the email or approve it, because he is the rights-relevant party for the project.
- OUR INFERENCE. `/melody/search*` (Hymnary's melodic search) is disallowed to bots, so incipit-based scraping is off-limits in any case.

### Gaps
- No terms-of-use document was found. One may exist behind the bot shield at an address not tried. Hymnary should be asked whether one exists.
- It is unknown how many of the 170,587 tunes carry a non-empty incipit, and what the distribution of Total Instances is below 15. The earlier team count applies only to the top 5,000.
- It is unknown whether Total Instances can be split by hymnal date (needed for a survival-over-time outcome).

## 2. Hymn Tune Index (Temperley; University of Illinois)

### Takeaway
The HTI is the best survivorship design found. It is a census of every hymn tune printed with English texts up to 1820. Each tune has a 15-note scale-degree incipit (no rhythm) and a count of citations (printings). Tune codes are ordered by date of first printing, so a date control comes free. There is **no download or export**, and **no licence or terms statement** beyond "© University of Illinois Board of Trustees", so getting the data needs a request to the University of Illinois Library.

### Cited Findings
- MEASURED. Scope: "The time span of the Index runs from 1535 to 1820". It covers printed sources only, with manuscripts and organ barrels excluded. — [HTI scope](https://hymntune.library.illinois.edu/about/scope/)
- MEASURED. Incipit definition: "The tune incipit consists of the first fifteen notes of the tune", entered "numerically by scale degree (use "1" as first note of the scale in both major and minor)". "Ignore rhythm and accidentals." — [HTI definitions](https://hymntune.library.illinois.edu/about/definitions/)
- MEASURED. Tune code: "The higher the number, the later the tune first appeared in print". "Letters designate variants of a single tune." A chronological list "of all tune codes up to 17424 may be found in the printed edition". — [HTI definitions](https://hymntune.library.illinois.edu/about/definitions/)
- MEASURED. Search results per tune show the numerical music code (rhythm omitted), meter, mode (major or minor), **a count of citations and a count of prototype sources**, and an optional footnote with composer. A "Find Citations" form returns a chronological list of printings. No export or download is mentioned. Incipit search ignores "rhythm, accidentals, grace notes, and octave registers". — [HTI tune search](https://hymntune.library.illinois.edu/search/tunes/)
- MEASURED. Sources: the printed edition indexes "1744" sources plus 800 subordinates, and the web edition indexes "1773" plus 810 subordinates. The web edition gives the "Complete tune" and the printed edition the "First two lines for most tunes". The four-volume OUP printed edition (1998) costs $450 for website users. — [HTI printed index](https://hymntune.library.illinois.edu/printedindex/printedindex)
- MEASURED. History: the OUP printed edition came out in 1998, and the online interface in 2000. Management passed to the University of Illinois Library on 30 June 2007. No data files are mentioned. Footer: "© 2026 University of Illinois Board of Trustees". — [HTI history](https://hymntune.library.illinois.edu/about/history/)
- MEASURED. A third-party catalogue (musoW) lists the HTI's data licence as "Open Access" and says it "Shares data in open data formats". No licence document is cited, and no bulk download is described. — [musoW entry](https://projects.dharc.unibo.it/musow/view-1635268063-595473)
- MEASURED. The Illinois guide describes the HTI as containing "all hymn tunes printed anywhere in the world with English-language texts up to 1820". — [Illinois library guide](https://guides.library.illinois.edu/hymns/hymnindexes)

### Inferences
- OUR INFERENCE. The musoW "Open Access" label is a cataloguer's description, not a licence from the rights holder. Treat the HTI as all rights reserved until the Library says otherwise.
- OUR INFERENCE. The HTI's citations-per-tune is the cleanest "lasting vs forgotten" outcome available. It is a full census, so one-printing tunes are included. The tune code gives first-print order, so exposure time can be controlled. A two-stage design is possible. HTI tunes first printed before about 1780 would take HTI citations (within-period uptake) as one outcome, and Hymnary Total Instances after a join by tune name (survival past 1820) as a second.
- OUR INFERENCE. HTI and Hymnary use the same 15-note scale-degree, no-rhythm incipit convention. That suggests Hymnary adopted the HTI code, and incipit features would then transfer across the two sources.
- OUR INFERENCE. The incipit convention ignores octave and accidentals, so any contour feature needs a nearest-step pitch reconstruction (the same assumption flagged in the 15 Nov report). Rhythm-based "shape" rules cannot be tested on HTI data.

### Gaps
- Total tune count not confirmed. The pages read confirm codes "up to 17424" in the printed edition. The brief's figure of "18,000-plus" was not found on any page read and is **unverified**.
- The distribution of citation counts (how many tunes were printed once, and the maximum) was not found.
- The University of Illinois copyright page linked from the footer was not read (direct connection blocked).
- The contact page exists ([HTI contact](https://hymntune.library.illinois.edu/contact/temperley)) but was not read. Who now answers data requests is unknown.

## 3. Other candidate sources

### Takeaway
Only three candidates have **verified, explicit permissions**: the **Open Hymnal**, whose own data files are public domain; **CCEH**, whose music is public domain and free "in any manner"; and **MTC**, under CC BY-NC-SA 3.0. Of these, only MTC carries a built-in spread measure (tune-family size). The **music21** Bach chorales and Essen are usable for non-commercial research but carry no outcome. **PDMX** is CC-BY 4.0 with weak, survivor-selected ratings. The **Sacred Harp** minutes offer a good use-count outcome (raw data "on request"), but no open note encodings were found. **Roud, Bronson and SecondHandSongs** lack usable notes or terms.

### Cited Findings

**Open Hymnal**
- MEASURED. The Copying page says, verbatim: "All content produced specifically by the Open Hymnal which is not a part of a hymn is placed into the public domain. This includes compilation, indices, web pages (or parts thereof), scripts used to assemble the hymnal, and all other data files." "Most of the hymns in the Open Hymnal are in the public domain in all four of these parts. Some are not. Specific copyright terms are listed on each score sheet and in each abc file." A typical licence on the non-public-domain hymns allows reproduction "for Christian worship, provided they are not altered". — [Open Hymnal copying](https://openhymnal.org/copying.html)
- MEASURED. Downloads (edition 2026.11): "All ABC (source) files as a zip" (1.1 MB) and "Big, single ABC (source) file" (2.2 MB). — [Open Hymnal](https://openhymnal.org/copying.html)
- MEASURED. The GitHub mirror README calls it a "clone of all the data that is found on the Open Hymnal project". The repository has no LICENSE file (README 200; LICENSE, LICENSE.md and COPYING all 404). — [mzealey/openhymnal README](https://raw.githubusercontent.com/mzealey/openhymnal/master/README.md)
- MEASURED (team count, 15 Nov report). The collection has 305 ABC files with 272 distinct tune names. 134 names matched the Hymnary top 5,000, with a median of 301 instances against Hymnary's 33. — report lines 92 to 93.

**CCEL / Christian Classics Ethereal Hymnary and Cyber Hymnal**
- MEASURED. CCEH: "This music is in the public domain." The files "are free to use in any manner: download, copy, modify, use, distribute, publish, and perform." "There is no cost, obligation or limitations on these rights." Automated use is not addressed. — [CCEH copyrights](https://ccel.org/cceh/cceh_cpr.htm)
- MEASURED. The NetHymnal download page says: "Please do not download copyrighted material unless there is a notice giving permission to do so." It offers "compressed ZIP archives with our public domain MIDI files" and score files in NoteWorthy format, and adds: "Please don't ask us for scores with these changes removed". Its exact relationship to the Cyber Hymnal was not verified. — [NetHymnal download](https://nethymnal.org/misc/download.htm)
- MEASURED. The Cyber Hymnal has "over 15,600 Christian hymns and Gospel songs". — [Illinois library guide](https://guides.library.illinois.edu/hymns/hymnindexes). Hymnary indexes the Cyber Hymnal as a hymnal. — [Hymnary: Cyber Hymnal](https://hymnary.org/hymnal/cyber)

**Bach chorales and Essen in music21**
- MEASURED (local). music21 10.5.2 is installed with BSD-3-Clause. The corpus `bach/` directory holds 414 files. The corpus licence reads: "distributed with the permission of the encoders ... Some encodings included in the corpus may not be used for commercial uses or have other restrictions: please see the licenses embedded in individual compositions or directories". The Bach directory has no separate licence file. — `/usr/local/lib/python3.13/site-packages/music21/corpus/license.txt`
- MEASURED (local). Essen: "The legal status of the Essen folksong database is unclear ... Prof. AMU Dr. Habil. Ewa Dahlig-Turek ... has given permission for non-commercial distribution and use of these files in music21". The ABC files are Seymour Schlien's, used by his permission. — `music21/corpus/essenFolksong/license.txt`
- MEASURED. Essen has "more than 8 thousand folk song melodies mainly from Germany". MTCFeatures' `origin` field gives "The path of the **kern file in the ESSEN collection, mostly indicating the geographic origin". — [Zenodo MTCFeatures](https://zenodo.org/records/3551003); [MTCFeatures melody representation](https://pvankranenburg.github.io/MTCFeatures/melodyrepresentation.html)

**Meertens Tune Collections**
- MEASURED. The MTCFeatures record licence is "Creative Commons Attribution Non Commercial Share Alike 3.0 Unported". Files: `MTC-FS-INST-2.0_sequences-1.1.jsonl.gz` 61.3 MB, `essen_sequences-1.1.jsonl.gz` 19.4 MB, `MTC-ANN-2.0.1` 916.8 kB, 81.6 MB in total. MTC-FS-INST-2.0 is "A large set of c. 18 thousand melodies from Dutch sources". — [Zenodo 3551003](https://zenodo.org/records/3551003)
- MEASURED. The per-melody metadata in MTCFeatures comprises `id`, `type` ("vocal: has lyrics, instrumental: has no lyrics"), `year` ("Year of publication of the song"), `tunefamily` ("Tune family identifier"), `tunefamily_full`, `freemeter`, `ann_bgcorpus` and `origin` (Essen only). There is **no place or region field** for MTC melodies. — [MTCFeatures melody representation](https://pvankranenburg.github.io/MTCFeatures/melodyrepresentation.html)
- MEASURED (earlier note). MTC-FS-INST-2.0 holds 18,618 pieces, and the MTC page licence is "Creative Commons Attribution-NonCommercial-ShareAlike 3.0 Unported", with no AI clause. — [`survival_spread.md`, citing liederenbank.nl/mtc](https://www.liederenbank.nl/mtc/). The MTC page itself could not be re-read this session (proxy block; WebFetch returned a different page).
- MEASURED (earlier note). Janssen's thesis used MTC to study "a melody's resistance to change in transmission". — [ILLC eprints](https://eprints.illc.uva.nl/id/eprint/2150/)

**PDMX**
- MEASURED. The Zenodo v9 record licence is "Creative Commons Attribution 4.0 International", and CC0 is not mentioned. The record has "over 250K public domain MusicXML scores". 31,221 songs (12.29%) have a licence conflict, and a "no_license_conflict" subset is recommended. Metadata fields: `rating` ("A rating of zero indicates that a song is unrated"), `n_ratings`, `n_views`, `n_favorites`, `n_comments`. Total size 14.4 GB; `PDMX.csv` is 225.4 MB. — [Zenodo PDMX v9](https://zenodo.org/records/15571083)
- MEASURED (earlier note). Only 14,182 of about 254,077 scores (5.6%) are rated. — [PDMX arXiv](https://arxiv.org/html/2409.10831v2)

**Sacred Harp minutes**
- MEASURED. "Between 1995 and 2025, we tracked use of songs from The Sacred Harp, 1991 Denson edition". The count covers singings "large enough to keep minutes". Raw data: "We will be happy to make the raw data available to you so you can produce your own analysis" (on request). Copyright line: "Copyright © 1995-2025" with a link to the Sacred Harp Musical Heritage Association. No licence is given. Listed biases include ambiguous entries split by overall usage, so some counts are estimates, and no statistics for the Cooper Book. — [Fasola song use statistics](https://fasola.org/minutes/details/)
- MEASURED. "The scores of all 554 songs were entirely retypeset" (1991 edition). The edition includes new songs by living composers. — [Sacred Harp 1991 edition](https://home.olemiss.edu/~mudws/edition.html)
- MEASURED. One study used 4,173 singings from January 1995 to December 2014, with data from Mark T. Godfrey's FaSoLa Minutes app and SHMHA. — [Southern Spaces 2017](https://southernspaces.org/2017/mapping-big-minutes-visualizing-sacred-harps-geographic-coalescence-and-expansion-1995-2014)

**Roud, Bronson, SecondHandSongs, other**
- MEASURED. VWML (EFDSS/Folk England) says: "Licences must be signed by both parties (us and you) before they come into effect", and permission fees may apply. The services page does not address reuse of index data, research data supply or automated access. Its "Terms of Use & Cookies" page was not read. — [VWML services](https://www.folkengland.org/vwml-about-us/services)
- MEASURED (earlier note). Roud has about 250,000 references to about 25,000 songs. It is a song index with no tune notation. — [Wikipedia](https://en.wikipedia.org/wiki/Roud_Folk_Song_Index)
- MEASURED. Searches found only library catalogue records for Bronson's *Traditional Tunes of the Child Ballads* (Princeton UP; reissued, e.g. [De Gruyter](https://www.degruyterbrill.com/document/doi/10.1515/9781400867523/html)) and **no digitised, encoded tune set**. — search results this session
- MEASURED (earlier note). The SecondHandSongs ToS "contain no clauses on scraping, data mining, AI". It has no notes data. — [SHS ToS](https://secondhandsongs.com/page/TermsOfService)
- MEASURED. An arXiv paper (2607.12673) analyses "40000 Irish dance tune variants". The abstract does not name the source. — [arXiv 2607.12673](https://arxiv.org/abs/2607.12673)

### Inferences
- OUR INFERENCE. The Open Hymnal, CCEH and Cyber Hymnal supply **full tunes with rhythm** but **no outcome**. Their value is as note sources joined to an outcome (Hymnary instances). Any such join inherits Hymnary's permission requirement. They are also survivor-selected: editors chose known tunes, so the forgotten tail is thin. The Cyber Hymnal is the largest (15,600+), and the most likely of the three to reach low-instance tunes.
- OUR INFERENCE. For MTC, the outcome must be *derived*: family size is the count of melodies sharing a `tunefamily` id. Year span and the vocal/instrumental mix per family are also derivable from `year` and `type`. Geographic spread is **not** available from MTCFeatures. Two serious confounds apply. First, tune families were assigned by experts on melodic similarity, so a melody of "typical" shape may be more easily placed in a large family. That is a circularity risk for any shape-to-family-size test. Second, family size reflects collecting effort (fieldwork in particular villages, particular songbooks) as well as transmission. Singletons give a "forgotten" class, but their count is unknown.
- OUR INFERENCE. The NC-SA licence fits non-commercial research. If ZenEng or the Luthier web app is, or becomes, commercial, then rules *derived* from MTC and built into it may need Meertens' permission. Jason should say whether the project is commercial.
- OUR INFERENCE. The Bach chorale melodies (414 files in music21, fewer distinct melodies) joined to Hymnary instances form a small, range-restricted sample, since Bach set tunes that were already established. Their main use is as a full-notation check that incipit features track whole-tune features.
- OUR INFERENCE. Sacred Harp gives a clean modern "use" outcome (times led over 30 years), and every song in the book is included, so rarely led songs serve as the within-book "forgotten". Songs dropped from earlier editions are not included. N = 554 caps power. No open encodings of the 1991 edition were found, and that edition contains in-copyright songs by living composers, so the notes would need hand encoding of the public-domain tunes or a source to be identified.
- OUR INFERENCE. PDMX views, favourites and ratings measure present-day MuseScore user interest in pieces someone chose to transcribe. That is not long-run uptake, and the forgotten items are absent.
- OUR INFERENCE. The 40,000-Irish-tune arXiv dataset should not be touched until its source is confirmed not to be TheSession.org. It was not opened.

### Gaps
- Not checked this session: EBBA (English Broadside Ballad Archive) tune names and licences; *American Sacred Music Imprints* (Britton, Lowens and Crawford); Zahn's chorale-melody catalogue (any digitised form); and the licence of the Savage et al. 2022 English/Japanese corpus.
- MTC: the number of tune families, the number of singletons, and the share of the 18,618 pieces with a `tunefamily` label were not counted (that would need the 61 MB download).
- Sacred Harp: no copyright holder is stated for the 1991 edition on the page read, no openly licensed encodings were found, and the raw minutes data's terms are unknown until the data are requested.
- VWML terms of use and the Roud index's data-reuse terms are still unread.

## 4. Per-source profile: size, notes, outcome and skew, forgotten items, confounds, licence, download, power

### Takeaway
At r = 0.1, about 783 independent units are needed for 80% power. Only the Hymnary full list, the HTI, MTC (if families are numerous) and PDMX clear that number. At r = 0.05 (Toubia-sized), about 3,137 units are needed, which only the Hymnary full list and the HTI clearly reach. Sacred Harp (554) and the Open Hymnal (272, or 134 matched) can detect only r ≈ 0.2.

### Cited Findings
- MEASURED (this researcher's computation, Fisher z, two-sided α = .05). Ns needed for 80% power: **3,137 at r = 0.05; 783 at r = 0.10; 194 at r = 0.20.** Power at the sizes below:

| N | r = 0.05 | r = 0.10 | r = 0.20 |
|---|---|---|---|
| 134 | 0.09 | 0.21 | 0.64 |
| 272 | 0.13 | 0.38 | 0.91 |
| 554 | 0.22 | 0.65 | 1.00 |
| 1,000 | 0.35 | 0.89 | 1.00 |
| 4,996 | 0.94 | 1.00 | 1.00 |
| 14,182 | 1.00 | 1.00 | 1.00 |
| 17,424 | 1.00 | 1.00 | 1.00 |

- **Hymnary full tune list.**
  - Size: 170,587 tunes ([Hymnary tunes](https://hymnary.org/tunes)).
  - Notes: a 15- or 20-digit scale-degree incipit, with no rhythm and no octave (team check, 15 Nov report).
  - Outcome: Total Instances. In the top 5,000 it runs from 2,430 down to 15, with quartiles 20 / 33 / 72 (team count). Heavily right-skewed. MEASURED.
  - Forgotten items: yes, in the full list, which reaches low counts. OUR INFERENCE: the exact floor and tail shape are unknown.
  - Confounds: age, poetic metre, denomination, the hymnal mix (American Protestant weighting) and cumulative advantage (report line 134).
  - Licence: "website and special contents copyright 2007-present Harry Plantinga"; no data licence.
  - Download: one CSV of about 170k rows. OUR INFERENCE: tens of MB; not fetched.
- **HTI.** About 17,424+ tune codes. Notes: a 15-note incipit without rhythm. Outcome: citations (printings) and prototype sources per tune, to 1820. Forgotten items: yes (census). Date: first-print order built into the code. Confounds: metre and the denomination or region of the source (English vs American, Anglican vs dissenting). OUR INFERENCE. Licence: © University of Illinois Board of Trustees; no export ([HTI](https://hymntune.library.illinois.edu/search/tunes/)).
- **MTC-FS-INST-2.0.** About 18,000 melodies, full and with rhythm (kern-derived feature sequences). Outcome: derived family size and year span. Forgotten items: singletons, number unknown. Licence: CC BY-NC-SA 3.0. Download: 61.3 MB ([Zenodo](https://zenodo.org/records/3551003)). OUR INFERENCE: the unit of analysis for "lasting" is arguably the family, not the melody, and the effective N is the number of families (unknown).
- **Sacred Harp.** 554 songs, with full notes but no open encoding found. Outcome: times led 1995 to 2025. Forgotten items: only within the book. Licence: no licence stated; raw data on request ([Fasola](https://fasola.org/minutes/details/)).
- **PDMX.** 14,182 rated scores (from 254k), full notes. Outcome: ratings, views and favourites. Forgotten items: no. Licence: CC-BY 4.0 (record). Size: 14.4 GB in total, of which the CSV is 225 MB ([Zenodo](https://zenodo.org/records/15571083)).
- **Open Hymnal.** 272 tunes, full SATB with rhythm. No outcome of its own. Licence: compilation and data files PD; per-hymn terms in ABC. 1.1 MB ([Open Hymnal](https://openhymnal.org/copying.html)).

### Inferences
- OUR INFERENCE. The outcome counts are heavily skewed and clustered (by composer, by tunebook, by family). The Fisher-z figures are therefore optimistic. Analyses should use rank correlation or negative-binomial models, and effective N falls when observations cluster by composer or hymnal. THEORY ONLY: with design effects of about 1.5 to 2, the r = 0.1 threshold rises to roughly 1,200 to 1,600 units.
- OUR INFERENCE. Because incipits lack rhythm, a "shape" test on Hymnary or HTI is a test of **opening-line pitch contour only**. Whole-song or stanza shape needs full notation (Open Hymnal, CCEH, Cyber Hymnal, MTC, Bach).

### Gaps
- The Total Instances distribution below 15, the HTI citation distribution, the MTC family-size distribution and Sacred Harp leads per song were not counted this session. Each needs data that are not yet permitted or not yet downloaded.

## 5. Ranking for a first rule-first test, and what must be fetched or permitted

### Takeaway
There are two parallel first steps. (a) Send **one permission email to Hymnary** now, since Hymnary's full list is scientifically the best "lasting vs forgotten" source with the power to detect r = 0.05. (b) While waiting, run the pre-registered rules on **MTC-FS-INST-2.0**, which needs no permission for non-commercial research, after first checking the circularity risk. The **HTI** is third. It is the ideal survivorship census, but it needs a data request to the University of Illinois Library.

### Cited Findings
- See sections 1 to 4 for every licence quote and size. Key quotes: Hymnary "website and special contents copyright 2007-present Harry Plantinga" ([copyright](https://www.hymnary.org/copyright)); robots "most bots will be blocked ... via Bunny rules" ([robots.txt](https://hymnary.org/robots.txt)); MTC "Creative Commons Attribution Non Commercial Share Alike 3.0 Unported" ([Zenodo](https://zenodo.org/records/3551003)); Fasola "We will be happy to make the raw data available to you" ([Fasola](https://fasola.org/minutes/details/)).

### Inferences
- OUR INFERENCE. Exactly what to fetch:
  1. **Hymnary**: after written permission, one "Export as CSV" of `/tunes` with the columns Id, Tune Title, Composers, Incipit, Meter, Tune Key, Tune Place Of Origin, Total Instances and Tune Is Public Domain, at the 5-second crawl delay. Ideally Hymnary sends the file instead. Ask too for per-instance hymnal years.
  2. **MTC**: `MTC-FS-INST-2.0_sequences-1.1.jsonl.gz` (61.3 MB) and `LICENCE_Data` from Zenodo 3551003. This is above the "small file" threshold, so Jason should approve the download. The licence itself permits it.
  3. **HTI**: request from the University of Illinois Library (contact via the HTI site) a table of tune code, incipit, meter, mode, citation count and prototype count.
  4. **Note sources for full-stanza checks**: the Open Hymnal ABC zip (1.1 MB, PD data files); the CCEH or NetHymnal PD MIDI zips (permission language quoted above); the music21 Bach chorales (already installed).
  5. **Sacred Harp**: request the raw minutes from the Fasola Minutes team, and ask about terms.
- OUR INFERENCE. Permission needed first: Hymnary (yes, from Hymnary), HTI (yes, from the University of Illinois Library), Sacred Harp (yes, data on request), MTC (none for non-commercial research; Jason should confirm the non-commercial status), Open Hymnal, CCEH and music21 (none for research), PDMX (none, CC-BY attribution). Jason's approval is also needed for any download over the project's small-file limit (MTC 61 MB; PDMX 225 MB CSV).
- OUR INFERENCE. Rule-first discipline: fix the shape features and the decision rule, including the surrogate-null battery from the 15 Nov report (lines 128 to 130), before any outcome column is opened. On MTC, first test whether tune-family assignment is predicted by "typicality" of contour, which would make family size circular. On Hymnary, split by metre class and by tune-date proxy before pooling.

### Gaps
- Response times and the conditions Hymnary, the University of Illinois and Fasola would attach are unknown until asked.
- Whether ZenEng or Luthier is commercial (relevant to MTC NC-SA and Essen non-commercial permission) is not known to this researcher.

### Ranked table of outcome sources

| Rank | Source | Notes content | Outcome | N | Includes forgotten items? | Licence/terms verdict (quoted) | Power at r = 0.1 | What's needed to start | Permission needed? |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Hymnary.org full tune list | 15/20-note scale-degree incipit; no rhythm or octave | Total Instances (text-tune pairings across about 5,000 hymnals); heavily right-skewed | 170,587 tunes (incipit coverage unknown) | Yes (full list reaches low counts) | AMBIGUOUS: "website and special contents copyright 2007-present Harry Plantinga"; no terms or data licence found; robots: "most bots will be blocked ... via Bunny rules"; Meta AI crawler disallowed | about 1.00 (if 5,000 or more usable incipits) | One CSV export of `/tunes` (or a file sent by Hymnary); per-instance years if possible | **Yes**: written permission from Hymnary (Harry Plantinga, director) for export and AI-assisted analysis |
| 2 | Meertens MTC-FS-INST-2.0 (MTCFeatures) | Full melodies with rhythm (feature sequences); year; tune family id | Derived tune-family size; year span | c. 18,000 melodies (18,618 per MTC); number of families unknown | Yes (singletons; count unknown) | CLEAR: "Creative Commons Attribution Non Commercial Share Alike 3.0 Unported"; no AI clause seen | 1.00 per melody; depends on number of families if analysed per family | `MTC-FS-INST-2.0_sequences-1.1.jsonl.gz` (61.3 MB) from Zenodo 3551003 | No for non-commercial research; Jason to approve download size and confirm non-commercial status |
| 3 | Hymn Tune Index (Temperley, University of Illinois) | 15-note scale-degree incipit; "Ignore rhythm and accidentals"; complete tunes viewable online | Citations (printings) and prototype sources per tune, 1535 to 1820; first-print order in code | Codes "up to 17424" (printed ed.); "18,000-plus" unverified | Yes (full census) | UNCLEAR: only "© 2026 University of Illinois Board of Trustees"; no export or licence; musoW's "Open Access" label is third-party | about 1.00 | Data table from the Library (code, incipit, meter, mode, citations, prototypes) | **Yes**: University of Illinois Library |
| 4 | Hymnary instances × full-notation hymnals (Cyber Hymnal / CCEH / Open Hymnal) | Full tunes with rhythm | Hymnary Total Instances | Open Hymnal 272 (134 matched); Cyber Hymnal 15,600+ (match rate unknown) | Partly (editors chose known tunes) | Notes CLEAR: Open Hymnal "all other data files" PD; CCEH "free to use in any manner"; outcome inherits Hymnary's AMBIGUOUS terms | 0.21 at 134; about 1.00 if several thousand Cyber Hymnal tunes match | Open Hymnal ABC zip (1.1 MB); CCEH or NetHymnal PD MIDI zips; Hymnary export | Yes (Hymnary, for the outcome) |
| 5 | Sacred Harp minutes (1991 Denson) | Full four-part tunes, but no open encoding found | Times led at minuted singings, 1995 to 2025 | 554 songs | Within-book only (rarely led songs); dropped songs absent | UNCLEAR: "Copyright © 1995-2025" SHMHA; "We will be happy to make the raw data available to you" | 0.65 | Raw minutes data; hand encoding of PD tunes | **Yes**: Fasola Minutes team / SHMHA |
| 6 | Bach chorale melodies (music21) × Hymnary | Full SATB with rhythm | Hymnary instances per chorale tune | 414 files (fewer distinct melodies) | No (Bach chose established tunes) | Notes OK: corpus "distributed with the permission of the encoders"; outcome AMBIGUOUS (Hymnary) | below 0.4 (N < 300 distinct tunes, OUR INFERENCE) | Already installed; needs Hymnary export | Yes (Hymnary) |
| 7 | PDMX | Full MusicXML with rhythm | MuseScore rating, views, favourites (present-day interest) | 14,182 rated of about 254k | No (survivor-selected) | CLEAR: Zenodo "Creative Commons Attribution 4.0 International"; 12.29% licence conflicts, use "no_license_conflict" | 1.00 | `PDMX.csv` (225.4 MB) plus MXL subset | No; Jason to approve download size |
| 8 | Essen Folksong Collection | Full melodies with rhythm; origin path | No uptake measure (variants only) | 8,000+ | n/a | Non-commercial: "permission for non-commercial distribution and use of these files in music21"; "legal status ... is unclear" | n/a (no outcome) | Already installed | No for research |
| 9 | Roud index / Bronson / SecondHandSongs | No tune notes (Roud, SHS); Bronson not digitised | Reference or cover counts | Roud about 25,000 songs | Yes (Roud) | VWML: "Licences must be signed by both parties"; SHS ToS silent; Bronson in copyright | n/a without notes | Not viable for a notes-based test now | Yes (VWML / Princeton UP / SHS) |
