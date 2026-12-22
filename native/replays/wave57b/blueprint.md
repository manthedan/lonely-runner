# Wave 57B · Retained bands and shifted blocks

1. Gemini Neon (`xhigh`) returned **ACCEPT** across [Wave 56B](../wave56b/blueprint.md) Steps 1–31, with zero gaps and zero interface mismatches. THM_W56B_BANDS and THM_W56B_SHIFTED become AUDITED.

2. The band argument uses THM_RETAINED_PAIRS, THM_RETAINED_SIZE and THM_GAIN55. The shifted argument uses THM_W27A_UNIFORM_PARSEVAL part (a) after rescaling and THM_W27A_GCD_SUM_ELEMENTARY. The replay checks these exact dependency sets and their transitive assurance, then exercises thinning and shifted interval tests.

3. FALSE_W56B_SEVEN stays FALSIFIED. Starting from two ones, iterate the positive part of the delayed lower bound with coefficient 2/7. The seventh new entry vanishes. This obstruction concerns that scalar argument. The eight-block strict margin survives the error terms in the original replay.
