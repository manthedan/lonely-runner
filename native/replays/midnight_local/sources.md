# Sources and limits

The proof derives its own estimates. The conventions are those of OBJ_S9_SIX_TERM_SYSTEM in the original Sprint 9 proof. The elementary replacement calculation in archive/legacy/bounded-height/replacement.md section 2 and wave 1, glue, Steps 1–2 and 5–8 motivate the strip and inverse-residue arguments. The separate result for larger changes is unnecessary here.

The wave 9 lift and sparse reviews supplied the explicit loss and Fourier quantifiers. The verifier checks signed rows and actual integer speeds including dilations and added speeds. A separate [finite control](trial.py) found [110 failures among 2670 indices](trial.txt) when asking a narrow set alone to give a prescribed difference of two. Steps 7–8 use the larger set and propagate errors. The finite test cannot establish uniformity. No numerical onset is claimed.

Steps 10–16 combine the upper-half proof of the chair in wave 9 with the blind reconstruction's Step 23 construction for every sufficiently large n. The formula for the single obstructing speed follows directly from that construction. The [additional verifier](profile_rows.py) and [its output](profile_results.txt) test eleven genuine lists and twenty-five signed rows. They do not test an asymptotic onset. The parameter η in these steps is unrelated to the divisor function in Step 5.

[Numbered proof](blueprint.md) · [Candidate records](delta_claims.jsonl) · [Exact arithmetic](verify.py) · [Reference output](results.txt) · [Replay](reproduce.sh)

This review copy derives from the midnight sprint, chair/council04. The frozen base is b61f4777bf0c89eb70daacf93a7212f21e38d2ba. The tests check finite examples. They cannot prove asymptotic assertions. Novelty is unassessed.
