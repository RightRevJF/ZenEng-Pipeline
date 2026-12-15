# FRAMEWORK predictions P-a and P-b, as mended at 15:35: the rule of record for this window's run (judging research, 15 Dec 2026, 18:17 pass)

Written, with the code, and pushed **before any D, W, Lo, Hi or percentile is computed on any CoCoPops song**. One run (`pab.py --run2`), behind the
guard (refuses unless `pab.py` and this file are committed, unmodified and pushed to origin/judging-research).

**The rules are research vectors'**, not this window's: `reports/research_vectors/rules/Pa_RULE.md` and `Pb_RULE.md` on origin/research-vectors at
6d74d99c (mended 15:35 after this window's FRAMEWORK_V5_CHECK S to V, before any reading). They are taken as written; below, every clause is mapped to
the code, and every choice the text still leaves open is settled here, before reading.

**What was already seen on these songs:** this window's dry counts (13:00 pass and this one; counts only). PR06 read chorus height on the same
records (median felt lift +0.8 semitone, 12 Dec), and J4-cc read LINE_END_HOLD there (line ends, not by section). No D, W, Lo or Hi has been computed.

## Data
CoCoPops (Computational-Cognitive-Musicology-Lab/CoCoPops, clone at commit 0958afa6, outside the repository; CC BY-NC 4.0): the bench's 77 records
(`bench_ok`: one metre among 4/4, 3/4, 6/8, 2/4; a key token). Parser: J6_moments/run.py's `parse()` read-only, with pab.py's lead-spine and
sub-label additions (`selftest_pab.py`, 0 failures). Hooktheory is not used (the rules say CoCoPops only).

## P-a (final lengthening by boundary level): options `PA_RULE2`
| Rule clause | Code |
|---|---|
| lines as the converter gives them | `line_def=lyric` (a word with a rhyme letter or end punctuation ends a line), cut at each label mark (`boundary=instance`; sub-labels start a section, as the converter reads them) |
| a line of fewer than 3 sung notes dropped before anything else | `min_notes=3, drop_short=before`; a 1- or 2-note pickup fragment is therefore no line; a pickup of 3 or more stays a line in the old section (`pickup=own`, as the converter numbers lines) |
| r = (last sung note + rest to the next sung note, capped at one bar) ÷ median of the line's notes, last included | `rest_clause=True, cap_on=rest` (the cap applies to the rest: the clause "capped at one bar" follows "the rest"), `rest_to=next_sung` (any sung note, dropped lines included), `median_incl_last=True` |
| section-final: the next kept line lies in a section with a different label; never by a rest; song's last kept line out | `final_by=label_next`: label text compared, an unsung or line-less section between is passed over |
| ≥ 2 final and ≥ 4 internal lines | `min_final=2, min_internal=4` |
| D = mean log r (final) − mean log r (internal) | `pa_D` |

**Verdict (the rule file's):** one-sided sign test on D, zeros dropped and counted. **PASS** median D > 0 and p < 0.05 with ≥ 30 songs; **KILL**
median D ≤ 0; otherwise **UNSETTLED**. Under 30 songs: no pass.
**Dry count:** 75 of 77 songs qualify (470 section-final, 2,108 section-internal lines). On made-up songs with nothing tied to sections, this
setting reads median D +0.002 (50% positive): the by-construction pass (finding S) is gone.

**Printed beside, not read for the verdict:** D on the note alone (F1's two cues apart); D with the cap on the sum (the other reading of the cap
clause); FORMULAS L5's step: mean log r at internal and final lines against mean log2 size in notes of the unit (the line; the section), and the
step per doubling between them (L5 predicts equal steps per doubling; one step can be shown, not its equality).

## P-b (a refrain widens its range rather than raising its level): options `PB_RULE2`
| Rule clause | Code |
|---|---|
| refrain = "Chorus" or "Refrain" | `refrain=chorus` (label starts "chorus"; no CoCoPops label starts "refrain"; "prechorus", "postchorus" are not refrains) |
| first arrival: first such section with ≥ 12 sung notes | `arrival=first_min`, counted on the section's notes as the converter assigns them |
| E: the single sung section immediately before; not a refrain label; ≥ 12 sung notes; else the song drops out, counted | `e_scope=previous_nonrefrain` (an unsung section between is passed over; status "E is a refrain" if the label is a refrain's); the 12-note minimum is checked on E **after** its pickup has moved to F |
| pickups: the notes after E's last line ends that run into the refrain's first line belong to F | `pickup_to=F, pickup_def=line_lastbar`: the notes of a lyric line that begins in E and continues into the arrival, **lying in the bar just before the arrival's first bar**. Settled here because lyric lines run on across a boundary when E's last word carries no end mark: taking the whole run-on line would move up to 22 notes of E's last line into F (dry: `line` moves 184 notes in 31 songs, `line_lastbar` 89 in 30, the old `bar` rule fewer). |
| F: that one section | `f_extent=instance` |
| duration-weighted percentiles, linear interpolation | `weight=duration`: the weighted ECDF at mid-weights, linearly interpolated (`wquant`) |
| W, Lo, Hi | q90 − q10 difference; q10 difference; q90 difference |

**Verdicts (the rule file's):** one-sided sign tests, zeros dropped and counted.
1. **Widening: PASS** median W > 0 and p < 0.05 with ≥ 30 songs; **KILL 1** median W ≤ 0; otherwise **UNSETTLED**.
2. **"Rather than raising": KILL 2** median Lo > 0 with p < 0.05 (one-sided, Lo > 0). Kill 2 alone does not kill F1 (a range widened only upward is still widened).
Under 30 songs: no pass, no kill read.
**Dry count:** 63 of 77 qualify (6 have no chorus, 2 begin with one, 6 have E under 12 notes).

**Printed beside, not read for the verdict:** median Hi; median Mid (the weighted median's difference, a level reading on these exact E and F; LIFT_SAME
and PR06 are not rerun here: PR06's +0.8 was read on its own selection); P-b with `pickup_def=line` and `=bar`.

## K, alpha, power
- The rule files set α = 0.05 for each test; their verdicts are read at 0.05, as written. **This window's own count:** K = 3 (P-a; P-b widening;
  P-b kill 2), α = 0.05/3 = 0.0167; the result says whether each p clears it too. A result clearing 0.05 and not 0.0167 is a weaker lead.
- Power, one-sided sign test at realised N (run 15's SE rule is for slopes, not sign counts, so the binomial is used): P-a, N = 75: needs 46
  positive; power 0.46, 0.79, 0.96 against P(D > 0) = 0.60, 0.65, 0.70 (at 0.0167: 0.28, 0.62, 0.89). P-b, N = 63: needs 39; 0.43, 0.74, 0.94
  (at 0.0167: 0.25, 0.55, 0.84). Both are counted (power ≥ 0.2 at 0.60).

## What a result can and cannot say
- Both test **F1 (the song decoded as speech), an axiom**, not a ranking: neither ranks two songs, and neither is for the judge.
- These are 77 well-known Billboard songs, transcribed by hand; a pass says F1's cue is present in notated hits, which test songs' G expects of
  most notated songs. It does not show the cue matters to listeners or to the writer's choices.
- A P-b pass says refrains are wider than the section before; only kill 2's absence speaks to "rather than raising", and weakly.
