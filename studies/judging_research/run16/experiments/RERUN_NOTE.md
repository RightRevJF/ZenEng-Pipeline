# Rerun note (written before the rerun, 29 Nov 2026 about 03:25 ET)

The first runs of search16's confirmation and lead16 (03:22 ET) did not compute the conditional logit, which the rule (chair.md) requires as the second model: statsmodels was not installed on this fresh machine, so common15.cond_logit returned an error ("No module named 'statsmodels'") instead of a fit. That is the code not doing what the rule says, not a failed convergence. Their outputs are kept (first_run_result.json in each folder).

Fix to the rule: statsmodels 0.15.0 installed; nothing in any test's code or rule is changed. **The rerun is the run of record** for search16's confirmation and lead16 (its OLS figures will be identical; only the logit is added). chant16 and gap16 have not run yet (their first launch failed at a wrong working directory before Python started, so no outcome was read); their first run will be their run of record.

First-run figures, reported in full in each RESULT.md: lead16 β +0.0385 (SE 0.0138, p .0052, N 4,805), halves +0.043 and +0.029; search16 picks +0.0211, −0.0173, −0.0159.
