# IDEA_four_process_map

The listener is not one undifferentiated buffer. It has four distinct jobs:

1. **Carryover — what remains useful from the past.** Keep a recursively updateable predictive state (K_t), grouping histories that imply the same future note-and-cut distributions. Use predictive rate-distortion if exact causal states exceed the memory budget.
2. **Preparation — what the body is getting ready to do.** Maintain the next-event distribution (P(X_{t+1}\mid K_t)), its entropy (U_t=H(X_{t+1}\mid K_t)), and a task-specific motor/beat phase. An anacrusis can provide a preamble: (T_{prep}=t_{downbeat}-t_{pickup}); the pickup belongs to the phrase, but the main action begins on the downbeat.
3. **Processing — what is arriving now.** The realized event costs (I_t=-\log_2P(X_t\mid K_{t-1})) bits. A candidate queue is (B_{t+1}=\max(0,B_t+I_t-c\Delta t_t)), with (B_t\le C); (C/c) is only the drain time of a full buffer when no new input arrives.
4. **Commitment — when the current unit is closed.** Maintain a posterior over candidate cuts from harmonic, melodic, durational and metrical structure; settle and pass a chunk to Carryover when the decision rule is met.

**Do not collapse these variables.** Pending is uncertainty over cut hypotheses; next-note entropy is uncertainty over future note identity. Use the latter as a preparation/dwell variable, not as a second cut-evidence term. The source entropy rate (h_\mu), predictive memory (C_\mu), listener capacity (C), and service rate (c) are distinct quantities.

**Observer and generator are also distinct.** The listener updates from real incoming notes; the generator needs a separately budgeted private plan for motif, section and long-range form. A note-only engine can compute uncertainty, surprisal and information density, but the literature does not provide a universal score that certifies greatness.
