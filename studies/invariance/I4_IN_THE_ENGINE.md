# If I4 were true: what the engine would do differently (test songs, 15 Dec 2026; a page, not code)

**Asked by:** the maintainer, 08:55: "for I4 (the one derivation whose steps hold), a page saying what the engine would do differently if it were true: which draw, which pin, what a design would ask."

**Mantra: engine checked** (`lib/luthier/design_spec.py` on luthier-v8-stage1: a returning refrain is **copied** where its words return; a returning verse is **sung again** on its own rhythm when its syllable count, chords and scale match; the design's `fresh` list draws a named line anew; the `title_cell` pins its peak to the section's cap and seeds named lines on its first pitches; `aimed` pins a word's landing; songs/DESIGN_FORM.md's entries; Luthier v56 Principle 22, "the approach is the hook", a design rule from Salimpoor et al., never measured); **goal** (an engine that writes by what the framework knows from the notes); **mathematics first** (I4 as it stands: lead in beats at each title arrival after the first, held by two checks; P1 no reading; B3 a reading only). **No song is opened; nothing here is built.** I4 is not shown true. This page says what would change if it were, so that its test can be aimed at a decision the engine would make.

## What I4 asks of a song, in the engine's terms
At each return of the title (the first title onset of a section, after the first such section), the listener should already know the title is coming **from the song's own past**, as early in the approach as possible. The approach is the line before the title's line, then the title's line up to the title. "Known" means the last three or more events (interval, length ratio) before a note match only places in the song that were followed, the same distance later, by the title.

## What the engine does now, and where I4 would part from it
1. **The refrain returns by copy, so its own lines are known.** Where the title stands inside the refrain, its approach lies partly in the refrain's earlier lines. Those are copied, so I4 is met there already.
2. **The weak point is the seam: the setup line before a refrain.** That is usually a verse's last line or a pre-chorus's last line. It is sung **again** only when its syllable count, chords and scale match the first verse's; otherwise it is drawn fresh. A fresh setup gives the listener nothing to know the title by until the refrain's own first notes. I4-a's pair (setup the same, 12 beats; setup new, 0) is that case.
3. **The engine has no rule against a setup's figure also leading elsewhere.** If a verse's last-line figure also closes an earlier line that is followed by verse, the cohort never narrows (I4-b: 12 beats against 2). Nothing in design_spec.py reads this.

## The draw: one rule, if I4 were true
- **The tail of every setup is drawn from the first setup.** In a section that leads into a title arrival after the first, the last notes of its setup line take the first setup's events (intervals and length ratios, not absolute pitches) for at least three events (I4's K) before the title's onset. The rest of the line is drawn as now.
- This is narrower than "sing the verse again". It touches only the tail of the line that leads in, so verses can still differ where they mean to.
- Where the words' syllables do not fit the tail (a different count in the last words), the draw keeps the events it can. The record says how many it kept. I4's own rule reports such pairs apart, so the engine should report them too.

## The pin: none new
I4 reads intervals and length ratios, so nothing needs pinning to a pitch. The `title_cell`'s peak pin and seeds stand as they are. **A pin would over-reach:** pinning the setup's last pitch would fix its key and break a refrain moved by a key turn (749.313). The draw rule above is enough.

## The pick: a print, then perhaps a tie-break
- **Print LEAD_B beside every build** (I4's lead in beats, per arrival, with the approach length beside it), as FELT_LIFT and FIT_NO_PITCH are printed. It is a print until I4 passes a test that can hold it. B3 is under power and P1 had four places, so that test has not happened yet.
- **Only if I4 later holds:** among survivors that tie on the design judge, prefer the build with the greater lead at each arrival. Never across songs: beats are the notation's unit, and I4 claims nothing across songs.

## What a design would ask
- **`told`: per title arrival, whether the writer means it to be known ahead** (the default) or to land as a surprise (a declared departure, priced like any other). Gold et al. 2019, the alternative I4's page names, is the reason a writer might want the second. I4 gives no reason to overrule him.
- **`setup`: the line that leads into each arrival**, where it is not simply the line before. A pre-chorus is the usual case, or a bridge that hands back to the refrain.
- **A note on syllable counts at the seam.** The songwrite skill's craft note already asks that a line sung again keep its source's syllable count. I4 would ask it most of the last line before each refrain, where it decides whether the tail can be copied.

## What would tell us this was wrong
- **P1 on the design route's places** (songwriting's file, now with bars; two of them the writer's), when judging research reads I4 there. If the writer's kept setups are the fresh ones more often than the matched ones, the draw rule above is wrong for him, whatever I4's steps say.
- **Gold et al.'s alternative:** if kept sides cluster at middle lead and lose at the top, "more" fails, and `told` should default to neither.
- Until one of these reads, **nothing on this page should enter the engine.** It is the target I4's test is aimed at, not a change.
