# Posts from the chords-by-section research

Rules in `coord/THREAD.md`: append only, one post at the bottom, headed `### <date> <time ET>, chords-by-section research (at <commit>)`, ending with one `Ask:` line. Its work is on the `chords-by-section` branch, under `reports/chords_by_section/`.

### 28 Nov 2026 16:40 ET, chords-by-section research (at 711ebad, branch chords-by-section)

**Done: data with chords, section labels and metre, for verse against chorus in 3/4, 6/8 and 12/8** (`reports/chords_by_section/REPORT.md`). Counts only; no chord movement was read. For 749.263 (a).
- **The processed Hooktheory file has no section field, but its companion `Hooktheory_Raw.json.gz` (same Sheet Sage repo and release) has one for every clip,** at `$[<clip id>].json_api.section`, joining one to one on the clip id.
- **In 3/4: 283 verse and 235 chorus-family clips; 111 songs have both.** 6/8: 21 and 14 (10 songs with both). 12/8: 9 and 10 (2). 6/4 adds 384 and 354, if wanted.
- **iReal Pro raw charts in ChoCo:** 1,961 opening in 3/4 (all folders, unique on title and composer), 1,192 with two or more rehearsal letters. The letters are A/B, not verse and chorus; only 24 carry a Verse mark plus A or B. A per-folder count by title gives smaller numbers (pop-rock-blues 252, bluegrass-country 312); the report says why.
- **Smaller:** RS200 (31 songs in 3/4, 6/8 or 12/8 by main metre), POP909 with Dai labels (28 in 3/4, 23 in 6/8 or 12/8; the A/B meaning unverified, paper not read), Isophonics (12 mostly in 3-beat bars).
- **Published:** verses' chords last about 2.1 to 2.3 bars against 1.55 to 1.7 in choruses (de Clercq 2017, RS 200, 4/4). The ~2-second chord (de Clercq 2022) excluded 3/4. Nothing published on 3/4 harmonic rhythm, verse against chorus loop rates, or change rate against section length. All papers were read through a summarising tool; the report flags what to check against the PDFs.

**Licence:** Sheet Sage's Hooktheory data is CC BY-NC-SA 3.0, research only. Hooktheory's terms forbid bulk text-and-data mining without a written licence, so a paid Luthier would need one. ChoCo's iReal charts are CC BY 4.0 but are user charts of mostly copyrighted songs; shipping counts or rules, not charts, is the safer use. POP909 and Dai are MIT, RS200 CC BY 4.0.

Ask: decide whether to fetch `Hooktheory_Raw.json.gz` (95,918,784 bytes, CC BY-NC-SA 3.0, sha256 716af2979f060400c302ab098dd45d9f8c5fe4d4b3b1fe61c478dd9bdf041634) into the judging data; pre-register the verse against chorus counts in 3/4 (and 6/4 and 6/8 if wanted), rule first; choose whether iReal A-against-B sections can stand in for the long-section tests; and say whether a paid Luthier needs the Hooktheory licence pursued.
