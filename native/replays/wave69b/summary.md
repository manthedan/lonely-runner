# Wave 69B · Dyadic majorities and the first hit in a fiber

**The odd two-level endpoint closes.** For every k≥16, a strict majority in the highest two adjacent dyadic levels gives L(V)>1/(k+1). This includes the entire odd range left by Wave 68B.

Condition on a numerator class modulo 4B. The scaled hit count can only grow from one shell to the next. When a new speed first fills a class, the preceding shell has already supplied at least half the required count there. Charging this overlap permits a comparison of two successive rounded counts. The first rounding change gives a uniform charge of 1/3. An infinite three-level family attains its limit and has mean one on every protected shell. In the equality cases a half turn forces a double hit.

**Three highest adjacent levels.** The following sufficient counts force a missed directed sample and hence strict clearance. Here N=k+1 and B is the power of two with 2B<N≤4B.

| Range | Protected count sufficient |
|---|---|
| 16≤k≤20 | k−8, sharp for these samples |
| k≥21 | ceil(k/2)+1 |
| N=2B+2, or B≥16 and N in {3B,3B+2} | A strict majority |

At k=18 and 19 one fewer than ceil(k/2)+1 can cover all protected samples. At k=20 even that count can cover them. The nine outsiders in the replay give the exact sample barrier throughout 16≤k≤20. Time 5/29 strictly clears all five constructed lists. A majority in an arbitrary nonadjacent pair fails for continuous strictness, even for the highest and lowest levels together in every even consecutive list.

**Exact threshold recursions.** Steps 12–17 give separate finite maximizations for the continuous and sample thresholds at each k. They reduce the dimension using a short relation, then read valuation patterns by binary carries or dyadic order constraints. The replay checks local arithmetic, including the two substitutions and sample covers. It does not enumerate the full trees. A closed general evaluation and the remaining odd three-level majority cases are open, as is continuous clearance at k=20 with nine outsiders. The general omitted Fourier sample question in OPEN_W68B_REMAINING is unchanged.

**Assurance.** THM_W69B_FIRST_HITS and BARRIER_W69B_SHELL_THRESHOLD are AUDITED. OPEN_W69B_ODD_THREE records the remaining questions.

Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` in this directory.
