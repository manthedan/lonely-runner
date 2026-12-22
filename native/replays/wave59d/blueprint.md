# Wave 59D · Uniform separation

Claude Opus 5.6 (high) accepted THM_W58D_UNIFORM_SEPARATION. Gemini Helium (xhigh) requested minor revision. Both requested wording changes to THM_W58D_FREE_SHIFT. Both cards are DOUBLE_AUDITED.

1. Steps 8–9 require local finiteness only at rational times. Each rational snapshot has the time-zero law by stationarity before passage to the limit. Intersect the probability-one events for nonzero adjacent slopes over the countable rational times. Open intrusions can be witnessed at rational times.
2. Step 11 has H(t₀) ≤ J(t₀) = I(t₀)−2. If h=i this distance from I persists, contradicting adjacency at distance at most two and Step 8's exclusion of exact distance two at the chosen rational time. A slower H would already be too far back.
3. In Step 13 fix integer M and dyadic S. Take deterministic unions over all grid times in [−M−1,M] of the indicated pairs in the fixed spatial windows, also over dyadic A up to S⁵ in the first case. The random collision implies one of these events. Their bounds O_M((1+log S)/S) and O_M(S⁻³) are summable over dyadic S. Borel–Cantelli applies before taking the countable union over M.
4. Step 14's ordinary clause assumes distinct positive integer speeds. Matching the shift costs at most kD/(4m) after normalization, tending to zero. Step 15 concerns the canonical grid {0,1} × {0,…,n−1}. The uniform margin is existential.
