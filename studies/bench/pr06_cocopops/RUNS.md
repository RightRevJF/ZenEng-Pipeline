# PR06 away from home: which run is of record (declared before any PR06 reading was taken on a CoCoPops record)

**Run 1 (code f8a16ce6) read nothing.** It stopped on the first record, inside `oh_measures.Rec`, before fl.py returned any FL or cost: the rule file said `felt(record, None, None, τ)`, and a CoCoPops record built with no key passed in needs a `tonic_midi` it does not carry (`KeyError: 'tonic_midi'`). No original, probe, control or rating was read by PR06; no result was written.

**The mend:** `read()` passes each record's own key and turns (`record["key"]["key"]`, turns with integer bars), as PR03 away from home did. FL is a difference of pitches and never reads the key; the probe's and the control's own keys are their own (the control's key is transposed with it). Nothing else changes: the formula, τ, δ, the probe, the control and every verdict rule stand as `PREDICTION.md` wrote them.

**Run 2, after this file and the mend are pushed, is the run of record.**
