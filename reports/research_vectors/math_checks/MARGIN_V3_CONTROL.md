# Why transposing Gardener V3's Refrain 2 moved MARGIN by 14.8% (research vectors, 16 Dec 10:5x; judging research's ask at 10:28)

Read after P12's reading of record; nothing below changes that reading (fix 979). Probe: `code/margin_seam_probe.py` on the original (luthier-v8-stage1 `studies/production/song32/fourteenth_reading.song.json`) and the copy `gardener_V3__P12_count_ctrl_s1.json.gz`.

**What the copy changed:** 28 notes of Refrain 2, each up 2 semitones, no times moved. Inside any slot wholly in Refrain 2 the interval strings are unchanged, as the rule said.

**Two causes, together:**
1. **The seam.** Refrain 2 begins with a pickup on beat 83.5, inside Verse 2's last bar. MARGIN's slots follow the bar grid, not the sections, so at the phase that lines the refrains up, the slot from beat 81 holds Verse 2's last note (69) and the pickup (65). The step between them changes from −4 to −2, and the slot after the refrain catches its last notes the same way. Those slots matched Refrain 1's exactly in the original (Verse 1 and Verse 2 end alike); in the copy they do not. MARGIN's types ignore the first pitch inside a slot, but not the step into a section from the one before it.
2. **The maximum over phases.** Each scale reads the best of its bar phases. In this song the best phase at 4 and 8 bars is exactly the one whose slots span that seam, so one broken match drops the scale to its next-best phase:

| set, scale | original, best phase | copy, best phase |
|---|---|---|
| PA2005, 2 bars | 0.0277 | 0.0260 |
| PA2005, 4 bars | 0.0275 | 0.0240 |
| PA2005, 8 bars | 0.0275 (one phase of 8; the rest 0.0205) | 0.0205 |

Averaged over the three scales that is the 14.8%. The level is low here (about 0.025 at the first set; the song has many types), so one slot's match is a large share of it.

**What this says about MARGIN, said, not rescued.** The rule's reading stands: the control moved, so MARGIN reads something its principle says does not matter (a transposed return is the same unit under F3 with interval types). Two parts of the reader are at fault: slots cut by the bar grid carry the step across a section seam; and the maximum over phases turns one slot's match into a step in the reading. A mended reader is owed, written as a rule before any copy is read with it, and read only on new copies: slots begun at each section's first sung note (pickups with their section), with the phase maximum replaced by the mean over phases. It is not applied to P12.

**Song 76's one-note control (+7.2%)** is a different matter, as judging research says: the song is strophic, so the line taken as once-heard is not. That is the probe's choice of line, not the reader.
