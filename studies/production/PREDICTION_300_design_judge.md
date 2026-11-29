# 749.300: the pick made by a judge of the line and the design, not by the old charge (rule file, before code)

From `RESULT_289_shapes_parts.md`: every design row is honoured by 999 living builds and the engine picks among them by the old charge, which knows nothing of a design. Sources for the rules: research vector D1 part 2 (`reports/research_vectors/30_D1_a_line_written_to_a_shape.md` on research-vectors; the 12:45 post), and song 32's writer's account (`song32/HOW_SONG_32_WAS_MADE.md`, sections 2 and 3). No song is read to score a build; every score has a rule's direction.

## The form

`lib/luthier/design_judge.py` (a new file). On the design route only (`design_spec.py`), the engine keeps its living builds and the judge picks. In the engine one line keeps the pool where the spec asks (`keep_pool`), inert otherwise.

Gates (a build is dropped): a leap of a tritone or of more than a fifth inside a line, but where the design pins both notes; an upward leap of a minor sixth or more not followed by a step down, but where pinned.

Scores, each from 0 to 1, weighted (3 established or the design's own; 2 one study or firm teaching; 1 inference), summed over the song's lines and divided by the weights in play:
- S1 (3) leap recovery: after a leap of a fourth or more, the next move is a step the other way.
- S2 (3) steps: the share of moves of a tone or less is between 0.5 and 0.8 (1 inside, falling to 0 at 0.2 and at 1.0).
- S3 (3) no line sits still: a line's pitches span more than a tone (HOW 3, edit 1c).
- S4 (2) a climb is built: in a shaped climb or arch, on the way up the largest move is small beside the whole rise (1 minus largest move over rise).
- S5 (2) the peak of a shaped line begins on a beat and is the line's longest note or equal to it.
- S6 (2) a line's last stressed syllable begins on a beat (HOW 3, edit 2).
- S7 (2) no unstressed syllable alone on a line's peak, unless pinned.
- S8 (2) in a refrain under a designed title, at least one other line reaches within a step of the title's top (HOW 3, edit 1a).
- S9 (1) the second line of a refrain does not end on the tonic.
Ties go to the lower old charge.

## Marks (fixed now)

1. **The hand-written lines outrank the engine's (RV30.9), read before the judge picks anything:** on the 15 lines song 32 has as data, song 32's own lines score at or above the 75th percentile of the 999 living builds' same lines, on the line-level scores (S1 to S7). If not, the weights are wrong and are changed, not the rules; that is recorded as a miss first.
2. The judge's pick honours all 63 rows.
3. The pick's cell rises to its peak with no move over a third (the fault named in `RESULT_289`).
4. On the 15 lines, the pick's range and pitches are no further from song 32's than the old pick's (16 and 11 against 19 and 15).
5. Unset byte for byte; the design route's old pick still reproducible with the judge off.
