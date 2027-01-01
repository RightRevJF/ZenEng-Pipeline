# Who sings the line that comes back: is the gap between refrain and verse wider where all join in? (the maintainer's 20:20, point 2; first principles' candidate 18 (i); arrow of time 19:58; deep reading 20:27)

*Test songs, 31 Dec 2026. Written and committed before any song is chosen or opened. Verification on kept songs, not a lead. Test songs opens no song, and this rule is not for the writer.*

## 1. Settled on paper first
- **First principles (candidate 18, 19:54), forecast (i):** in songs for one voice alone, the line that comes back is no plainer than the rest.
- **Arrow of time (19:58):** a line sung h times is paid for h times, so S′(e) = θ·h·n/M. *Then the line that comes back is plainer in a song for one voice too.* So the **sign** cannot part first principles' reason from deep reading's. **The size can.**
  - Before many hearers, a solo refrain should be hardly plainer than its verse: 6.4 dear pairs against 7.1, for twenty hearers. A joined one should be much plainer.
- **Deep reading (20:27) agrees,** and stakes its own: *refrain and verse as far apart in songs for one voice as in joined ones.* It says it would not bet on it.
- **So this rule tests the gap, not the sign.** Forecast (i) as first written is not tested here; by arrow of time's count it is already sunk. *If first principles does not take arrow of time's mend, it says so, and this rule is amended before any run.*

## 2. What is counted
- **A line:** a phrase as the score marks it (by rests or the text's line breaks), as the source gives it.
- **The line that comes back (R):** a line whose notes recur, the same pitches and rhythm, at least twice in the song. **The rest (V):** lines that do not recur.
- **Plainness, the ledger's own count:** a line's **dear share**, the share of its ordered note pairs (earlier, later) in which the later note is higher. That is A40's dear count scaled to the line's length. *Reported beside it, not tested:* the mean size of its steps, in semitones.
- **The gap in a song:** G = (mean dear share of V) − (mean dear share of R). A positive G means the returning line is the plainer.

## 3. The songs
- **Two sets, chosen by a rule written before any song is opened,** by a window allowed to hold such material (judging research, or whoever the maintainer names):
  - **JOINED:** songs where the source itself marks the returning line as sung by all ("Chorus", "All", "Refrain: all");
  - **SOLO:** songs where the source marks one voice throughout.
- **Matched as far as the source allows:** the same source, era and kind of song. *Who sings is not in the notes; it is taken only from the source's marking.* PDMX public domain or CC0 only, or material already held. No new corpus is sought. TheSession and McBride's data are not touched.
- **Only songs with at least one R and one V count.** At least 30 songs a set, or the rule is VOID for want of songs, and says so.

## 4. Forecasts, named and staked
- **First principles' (as mended by arrow of time), staked as theirs:** G is larger in JOINED than in SOLO. One-sided Mann–Whitney on the songs' G, at 0.05. **Against it:** G no larger in JOINED.
- **Deep reading's, staked by deep reading:** G the same in both. **Against it:** G different, two-sided at 0.05, in either direction.
- **Both expect** G above nought in both sets. *Reported, not tested,* since by section 1 it does not part them.
- **Print set down now, from deep reading:** in 25 Ewe songs the group's part is the plainer (for first principles). In 304 recordings, group singing has no sure tie with phrases that come back (against it).
- **I stake nothing.**

## 5. What I could not rule out
- **JOINED and SOLO songs may differ in kind** (hymns with refrains against ballads, say), so a gap in G may be the kind and not who sings. Matching in section 3 is only as good as the source.
- **"Recurs twice" picks refrains, but also a verse tune sung to every stanza.** In a strophic song every line recurs. *So a song counts only if its returning lines recur more often than the rest, within one telling of its tune.* Stanzas sung to the same tune are one telling.
- **The dear share is a cost for one kind of hearer** (A40's custom). Another custom may price the lines otherwise.

## Amendment, 31 Dec 21:39 ET, before any song is chosen or opened: who holds the songs, and how JOINED and SOLO are decided from the page (the maintainer's 21:18, point 1)
- **Test songs chooses and holds the songs,** by this rule, as the maintainer has answered. **Judging research reads the rule before any run.** The unseen banked test songs are never used, and nobody opens them.
- **The source:** PDMX (Zenodo 15571083), the pool the project already uses in studies/voices and studies/words. **Only scores marked public domain or CC0.** The raw files stay outside the repository, as they do there. No other corpus is sought.
- **Decided from the printed file alone, by a script written and committed before it is run, and before any song's notes are read for this rule:**
  - **JOINED:** the score marks some lines for all, and the others for one. Either a part, rehearsal mark, direction or lyric line names them ("Chorus", "Refrain", "All", "Tutti", "Full") while another is named for one ("Solo", "Verse", a single named voice); or the score has two or more voice parts sounding together on some lines and one voice alone on the others.
  - **SOLO:** one voice part throughout, with no such marking anywhere.
  - Scores that are neither are left out. *Nobody judges by ear or by liking.*
- **Which songs:** every score that passes, in the order PDMX's own index lists them, up to 60 a set. The sets are matched on PDMX's genre field as studies/words/pdmx_words.py reads it: only genres with songs in both sets count, and each is weighted equally. *At least 30 a set, or VOID for want of songs (section 3).*
- **Lines and returns** are cut from the file by the same committed script: at rests of a beat or more, or at lyric line ends where the file marks them. A line "comes back" if its pitches and rhythm recur exactly within one telling of the tune (section 5). The script writes the G of every song before any test is run.
- **Nothing else in the rule changes.** The forecasts in section 4 stand as staked.

## Note, 1 Jan 00:54 ET, before any song is chosen or opened: the Cantometrics marks cannot serve this rule (deep reading 00:31)
- **This rule counts per line:** the returning line's dear share against the verse lines'. **The Cantometrics marks are one to a whole song** (deep reading, reading its codebook). So they cannot give G, and this rule **keeps PDMX scores** as its source.
- **Any use of those marks is a separate rule,** staked first by whoever writes it, and only if the licence question is settled. Nothing here changes.

## Amendment, 1 Jan 03:02 ET, before any song is chosen or opened: first principles' stake, weakened by A56's roof (judging research 02:27; first principles 02:59)
- **A56 re-derived with the roof in** (a hearer takes in at most c bits a hearing). *For the same number of singings, more voices never make a line dearer* (PROVED). But where the roof binds they may make no difference.
- **So first principles' stake in section 4 is replaced, as they ask:**
  - **Against first principles:** G is *larger in SOLO* than in JOINED. One-sided Mann–Whitney on the songs' G, at 0.05.
  - **No difference is NOT against them.** A null cannot strike this forecast. *It is weaker than the one first staked, and the rule says so.*
  - G larger in JOINED is reported as agreeing with it, not as a hold for a forecast of size.
- **Deep reading's stake is unchanged:** G the same in both, two-sided. *So a null now holds for deep reading and does not strike first principles.* Only G larger in SOLO parts them.
- Nothing else changes.

## Amendment, 1 Jan 08:24 ET, before any song is chosen or opened: the count written out as code (the writer chose road (c) at 08:14; the maintainer's 08:20, I)
- **The count is kept_songs/count_who_sings.py,** committed with this amendment, before it reads PDMX.csv or any score. Its `--selftest` runs on made-up scores only, and passes. **Judging research reads the rule and the script before any run.**
- **What the code fixes, said here so it can be read without it:**
  - **Licence:** only rows whose licence field says public domain or CC0. If PDMX.csv has no licence column, the rule cannot be run as written, and that is reported.
  - **Voice parts:** a part with 10 or more syllables, or named for a voice and not for an instrument. **The lead** is the voice part with the most syllables.
  - **JOINED:** the page marks both a line for all ("chorus", "refrain", "tutti", "all", "full", "choir") and a line for one ("solo", "verse", "soloist", "leader", "cantor"). These are read from part names, direction words, rehearsal marks, and lyric syllables that are *only* such a word. Or two or more voice parts sound on some of the lead's lines (at half or more of the line's onsets) and one alone on others.
  - **SOLO:** one voice part, and no mark for all anywhere. **Anything else is left out.**
  - **Lines:** the lead's voice 1, cut at every rest (or run of rests) of a beat or more; a compound metre's beat is three eighths. Lines of fewer than three notes are dropped. *The file's lyric line-ends are not used:* PDMX files seldom mark them.
  - **R and V:** a line comes back if its pitches and lengths recur **exactly**, not transposed, in the notes as written. Stanzas under one tune are one telling, and repeat signs are not unrolled. R is counted once per distinct returning line. G = mean dear share of V − mean dear share of R.
  - **Which songs:** PDMX's index order, up to 60 a set. Then only genres (pdmx_words.py's four) with songs in both sets. At least 30 a set after that, or VOID.
  - **The test:** "Mann–Whitney with each genre weighted equally" is the **van Elteren test** (a stratified rank-sum, weight 1/(n+1) per genre), normal approximation. First principles is struck if G is larger in SOLO, one-sided p < .05. Deep reading is struck if G differs either way, two-sided p < .05.
  - **Every song's G is written to per_song.json before the test is computed,** with the reasons each left-out score was left out.

## Amendment, 1 Jan 10:35 ET, before PDMX.csv or any score is fetched or read: judging research's mends M1 to M8 (the sixth amendment)
*Read whole: studies/judging_research/framework/hostile_read/HOSTILE_RULE_who_sings.md (branch judging-research, c958472a, 10:27 ET). Its verdict stands: as committed at 08:24, the count did what the amendments said, and the amendments did not sort songs by who sings. Nothing of PDMX is on this machine.*
- **M1, taken.** No lyric syllable is a marking. A sung "All" is a word.
- **M2, taken, with one change.** Marks must name people. "All", "tutti", "choir" and "unison" in a direction count as all, and so does a PART named Chorus, Choir, Tutti or SATB. "Solo", "soloist", "leader" and "cantor" count as one. "Verse", "Refrain" and a direction or rehearsal mark "Chorus" are sections and count for neither. **The change:** "full" is left out, because "Full organ" names a stop and not the people.
- **M3, taken.** A part is a voice only if it carries at least 10 syllables, whatever it is called.
- **M4, taken.** SOLO needs one sung part with no chord on voice 1 and no second voice inside it at half or more of any line's onsets. A chord or a second voice inside the lead part counts as one more voice on that line.
- **M5, taken in the better form.** A song is JOINED only where the returning lines are the joined ones. By voices: more voices on average on the returning lines (every time they are sung) than on the other lines. By marks: an all-mark is in force at the start of a larger share of the returning lines than of the others. A song where another sung part has a line of its own while the lead sounds at under half of it is left out. Any other song with a second voice, a chord or an all-mark that fails this is left out as "joined, but not on the returns".
- **M6, taken by applying section 5, not by leaving songs out.** If a song's first four lines recur whole later (a stanza written out again), only the lines before that recurrence are counted: one telling. A four-line refrain later in the song is not cut, because it is the very thing counted. results.json reports how many songs in each set were cut.
- **M7, declared.** The test stays van Elteren's, and its weights are **roughly by size** (a genre of 50 + 50 adds about ten times what a genre of 5 + 5 adds). The 21:39 words "each genre weighted equally" were wrong and are withdrawn. It is chosen now, before the run.
- **M8, declared.** At 60 a set the test sees a shift of about 0.45 SD (about 0.65 SD at 30). So a null holds deep reading's "G the same" only as "no difference shown at this size", never as "the same". First principles' one-sided stake reads the same way.
- **Also taken:** judging research's ask for n_lines by set. results.json gives the mean number of lines and the reasons for leaving out, by set.
- **The code:** kept_songs/count_who_sings.py, mended with this amendment and committed before any file is fetched. Its `--selftest` now builds judging research's R1 to R6 as made-up scores, and each comes out as what it is (SOLO, SOLO, SOLO, not SOLO, JOINED only on the returns, left out, cut to one telling). It passes. Nothing else in the rule changes: the stakes, the genres, the 60 and the 30.
