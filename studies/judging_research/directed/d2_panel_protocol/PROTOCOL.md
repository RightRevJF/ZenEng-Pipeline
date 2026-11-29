# A blind panel of outside AI raters: protocol (directed item 2)

29 November 2026, judging research, at the maintainer's 13:20-headed ask under the writer's 12:04 word. Notes first, no paper read: what follows is standard measurement practice (labelled **established**) and this project's own experience (**ours**), with the rest marked **inference**. Its job: test a finished song before it goes to the writer, in the way he now tests by hand, but so that a mark means something.

## What a single AI mark is worth (why a panel)
- **Established:** a judge's score has three parts: the song, the judge's own level (some judges mark everyone high), and noise (the same judge, asked again, gives a different number). Only the first is wanted. Averaging over judges removes level differences only if every judge marks every song; averaging over repeats removes noise.
- **Established:** absolute scores drift with context (what was seen just before, how the request is worded); comparisons of two items side by side are steadier than marks out of ten.
- **Established for language-model judges:** they favour the item shown first or second in a pair (order), longer and more elaborate submissions (length), and work in a style they recognise as their own; they rarely use the bottom of a 1 to 10 scale.
- **Ours:** the morning's marks (6.4 and 6.6 against "nines") came from two raters, one session each, given different packages (bare engravings against full productions). The difference that mattered was the package, not the tune: a panel must give every song the same package.

## The protocol
1. **What the raters get (the same for every song).** The full score PDF, the lyric sheet and the songbook, produced by the same tools, with the title, the song number, any "engine", "Luthier", version or switch names, dates and file names removed (a neutral code, e.g. "Song K"). Same page format. No producer note that names the engine. **Inference:** the songbook's length must be about the same for every item, or the length bias rewards the longer one; cap it at the shortest anchor's length or give none.
2. **Raters.** At least **three different model families**, each run in **three fresh sessions** (no memory, no earlier songs in the conversation): 9 independent marks a song. **Inference:** more families matter more than more sessions, because a family's shared taste is the panel's largest bias.
3. **Anchors in every batch.** Each batch mixes the new songs with: two **high anchors** (the nines as delivered: 52, 54 or 55; and song 32), one **low anchor** (a song known to be weak, e.g. song 76's first version), and one **repeat** (one of the new songs again under a second code). Raters are not told which is which. Order is shuffled per session (recorded).
4. **What they are asked.** Fixed wording, the same five parts the writer's raters used plus overall: melody, rhythm, harmony, words, words on the tune, overall, each 1 to 10 with written anchors for 2, 5 and 9 (for example 9 = "a professional songwriter would release this as it stands", 5 = "competent, unremarkable", 2 = "faults a first-year student would fix"). The mark first, then at most three sentences of reasons (reasons written first pull the mark toward the reasons' length and tone). Then one **pairwise question** per session: "Of Song K and Song M (shown in both orders across sessions), which would you rather hear again, and by how much (slightly, clearly, far)?", pairing each new song with a high anchor.
5. **Combining.** Per song: the **median** of the 9 overall marks (robust to one odd rater), its range, and its **gap to the high anchors' median in the same batch** (the number that matters: context and rater level cancel). Pairwise: the new song's win share against the high anchors, both orders pooled (order bias cancels).
6. **Reliability, every batch, before any song is read.**
   - The repeat pair's two medians must differ by no more than 1.0; else the batch is noise and is rerun.
   - The low anchor must sit below both high anchors in at least 7 of the 9 rater sessions; else the panel cannot tell good from weak and its marks are not read.
   - Agreement: the intraclass correlation of the 9 sessions over the batch's items (two-way, absolute agreement, average of k; ICC(2,k)). **Inference:** under about 0.7 the batch is too noisy to rank items a point apart.
7. **The decision rule (written before the batch).** A song is **ready for the writer** when (a) its median overall is within 0.5 of the high anchors' median in the same batch, (b) it wins or ties at least 40% of its pairwise comparisons with them, and (c) the batch passed step 6. Otherwise it goes back with the raters' reasons, grouped.

## How many marks (worked, inference to be replaced by the first batch's own spread)
If one session's overall mark has a spread (SD) of about 0.8 around the song's own level, the median of 9 has an SE near 0.3, so a gap of 0.5 to the anchors is seen at about the 1.6-SE level: enough to send a song back, not to rank two close songs. Halving the SE needs four times the marks (36). The first batch measures the real spread from the repeat pair and the anchors; the count is set from it.

## What it cannot say
AI raters read scores, not sound; a panel that agrees can still share a taste the writer does not. The writer's ear stays the last word; the panel only stops weak songs reaching him. Nothing here uses audio of copyrighted songs or judges by resemblance to a style.

## Tool
`panel.py` beside this file: give it a CSV of marks (batch, session, rater_family, code, role, order, overall, five parts, pairwise winner and margin) and the code-to-song key; it prints each song's median, range, gap to the high anchors, pairwise win share, the repeat check, the low-anchor check, ICC(2,k), and the ready / back verdict by step 7.
