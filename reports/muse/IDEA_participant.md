# IDEA_participant — one listener, scored by what memory tells them

Reading days, 24 Dec 2026. A synthesis page: the single cause under the reading pages, written as one object.

## The source, and how much I read

Predictive information and excess entropy (Crutchfield and Young 1989; Bialek, Nemenman and Tishby 2001), known of through summaries, originals not read. Rappaport, Whitehouse, Hillier and Hanson, Alexander from the reading reports, excerpts and summaries. The claim: joinability, plan, calendar, survivability and threshold are faces of one thing — a listener inside the song, holding short unrehearsed memory, trying to take part: to know where they are and what they can sing next.

## Three plain sentences

Write that listener exactly: discounted counts of which line kind follows which, a belief over position in the song's cycles, a resting-place belief over endings, an adapted reference for width. Score the song by how much less surprised that listener is than someone who knows only the song's overall kind frequencies, gated automatically by how much variety there is to be unsurprised about. A vamp and a through-composed song both score zero, for opposite reasons: nothing to know, and nothing known.

## One formula

Lines x₁…xₙ with kinds, widths, endings. Listener registers decay by λ per line, then add what was heard; predictive distribution p_t over next kind from discounted transition counts with α = ½ (Jeffreys prior, not fitted), mixed with phase prediction and marginal frequencies; λ to be supplied by the project's existing memory law, not chosen per song.

**S = Ĥ(kinds) − (1/n) Σ_t (−log p_t(x_t))**, plus the same construction for width.

## One made-up example, by hand

Order-1 version, α = ½, λ = 0.85, script-checked: verse A B R A B R **0.183**; pile A B A B R R **0.022**; vamp **0.000**; scramble A R B R A B **−0.138**; through-composed **0.000**; ring A B C B A **−0.142**; verse three times **0.318**. Spaced closes beat piled closes inside one song's own material, no section marks, because the triangle of doors predicts better than the corridor. Scramble is negative: memory actively misleads.

## What it says that our equations cannot

The five reading quantities fall out as approximations or special cases: joinability is the crude two-factor rectangle approximating this integral; the plan is the transition graph; nested cycles are the phase register; survivability is the same score recomputed under a deletion channel; threshold release is the width term under adaptation. Older quantities demote rather than compete: a turned return and a primed return are diagnostics of the listener's state, costly recovery is a counterfactual on S, many optima is a property of S's landscape. Predictions none of the parts makes alone: an optimum memory horizon, intermediate λ; a bridge priced by later score though it lowers prediction now; a deletion–prediction frontier a song cannot max both ends of.

## Why it must be so

Not because any field does it. A participant with finite memory either can predict what comes next from what they hold, or they cannot take part; the information their memory carries about the future is therefore the exact quantity that participation consists in, and gating by variety is arithmetic, not taste — there is no credit for predicting a song with nothing in it. One system, not a bag of features: one listener, one update rule, one score, and the reading pages are its shadows at different angles.
