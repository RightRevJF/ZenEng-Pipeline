# J2: which run is of record (written before the rerun, 9 Dec 2026)

The first run (`result_first_run.json`, kept) gave its verdicts through `common15.full_test`. That function passes a test only when the conditional logit converges **with** the predicted sign. The rule file (b4ffdf8e) says something different: a test passes when p < .0125, the predicted sign holds, both halves agree, and the conditional logit **does not converge with the wrong sign** (run 18's form). Also, statsmodels was not installed, so the logit did not run at all ("No module named 'statsmodels'").

So the code did not do what the rule says. By the procedure: the first run is kept and reported. statsmodels is installed so the logit runs. The verdicts are then recomputed by the written rule, with the same rows, the same outcome and the same fits. **The run of record is the rerun.** Both are reported in RESULT.md. No number other than the logit and the verdict can change, because the fits are deterministic.
