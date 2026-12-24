# Wave 70B · What dyadic coverage forces

**Partial resolution.** The continuous endpoint at k=20 remains open. Every possible nine-outsider failure at k=19 or 20 has maximal valuation four after normalization and belongs to one of two explicit residue patterns. Both patterns cover the directed samples. Both representative lists clear continuously. Step 17 gives an additional necessary test modulo 96 for arbitrary lifts.

**Odd three-level majority.** Through k=32767 only k=2B+3 remains undecided, where B is a power of two. On that line for B≥16, any failure needs maximal dyadic factor above 2B after removing the gcd. The replay checks 16,343 exact weighted certificates with a uniform bound for arbitrarily deep outsiders. A two-shell argument also handles every N=2B+8s+2 with dyadic integer s<B/4.

For each fixed band width, a strict majority suffices outside a power-saving exceptional set of runner counts. Even k needs only half there. The key observation is that coverage makes a weighted sum of shifted binary fractions decrease. Consequently a fixed short shift of the digits of 2B/N must have a large bias or correlate with another shift. Counting binary words bounds the exceptional set. The exponent is small and the estimate is asymptotic.

**Four levels.** The largest protected fraction compatible with complete directed coverage is 11/15 over k≥16 and 24/41 over k≥32. Steps 9–11 give the corresponding sharp uniform formulas for every w≥3. Exceeding these fractions guarantees continuous strictness. At k=4·2^w−1 both exact count thresholds equal 2·2^w. General sharp continuous thresholds and closed evaluations of both recursions remain open.

The two theorem cards are AUDITED. The replay checks finite certificates, endpoint projections, representative clearances, binary identities and examples. Infinite arguments are in the blueprint. Run `python3 -OB verify.py` and `sha256sum -c manifest.sha256` here.
