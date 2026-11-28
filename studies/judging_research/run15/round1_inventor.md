# Round 1, the Inventor: three peak objectives

Each note-to-note step becomes one key-free, metre-free symbol: the interval (clipped to ±12) paired with the duration ratio (log2, half-octave bins). L_NR counts positions not covered by an earlier copy of 2 or more symbols.

**The trap, measured.** On 300 Hooktheory windows (first 32 beats, timing only), one-sided −T (card T3) puts real melodies at the **81st** percentile. That is pure repetition reward. Plain shuffles are a poor control: they score *higher* on a balanced objective (52-57%).

**O1, the information band.** T = H(symbol) × L_NR, and O1 = −|ln(T/T\*)| with T\* = 80 bits (the folk band floor; a window is shorter than a song). Below T\*, any edit that breaks a repeat raises T and scores better, so a copier cannot be a peak.
- Measured: real windows reach the 40th percentile (27th at T\*=112); an exact two-bar copy reaches about the 1st at either target.
- (a) Real minus engine 4/4: **+20 points** (about 40 vs 20).
- (b) Covered vs uncovered within artist: **d = +0.03**.

**O2, expectation and memory.** S̄ is mean per-note surprisal from two models mixed as IDyOM does:
- an order-2 symbol model trained on other artists only (both sources pooled);
- a within-song model counting earlier symbols.

O2 = −|S̄ − 2.5 bits|. The target is the folk midpoint 2.25 × 1.1 for intervals. Repeats lower S̄, but going below 2.5 is penalised.
- (a) **+15 points**.
- (b) **d = +0.025**.

**O3, a form-matched control.** Keep the repeat skeleton (which positions copy which) and redraw the free symbols from the song's own pool, 10 times. Δ = percentile(real) − mean percentile(surrogates), using corpus log-probability. Repetition cancels, leaving whether the notes inside the form are locally best.
- (a) Real Δ ≈ +8, engine ≈ 0: **+8 points**.
- (b) **d = +0.02**.

**Strange idea: time's arrow.** Score each melody against its retrograde (same notes, reversed) using O2's forward-trained model. No neighbours, no target.
- Hits win **62%** of the time; the engine **55%**.
- Covered vs uncovered: **d = +0.02**.

**Cost.**
- O1 in pure Python took **0.030 s per melody** (about 150 neighbours). For 15,000 that is about 4 minutes on 2 cores (multiprocessing.Pool).
- O2 and O3 are table lookups. An edit touches at most 3 symbols, so the corpus-model change is O(1) and the memory recount is O(L) in numpy. O3's 11 runs are about 25M lookups.

Scripts: /tmp/claude-inv/peak.py, run2.py. No outcome or covers file was read.
