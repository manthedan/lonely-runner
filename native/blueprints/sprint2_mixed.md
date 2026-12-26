# Omissions and replacements must involve both parities

Second sprint on the finite time test. This combines the exterior, odd and even proofs, adds an odd-gap count using only ordinary and third shifts, and explains the consequence for real times. The finite packing results in chains/ and packing/ give separate conclusions. No claim closes either general project bridge.

**Step 1. Result.** Put H=⌊9n/4⌋, V⊆[1,H] integral. Consider reduced 0≤a<q and

    P: a/q, q≤2n.        Sⱼ: (a+1/(jn))/q, q≤n, j=1,3.

An index is hit if some v∈V has ‖vt‖<1/n. Assume |V|≤n+o(n) and o(n²) missed indices. Suppose min_{k=1,2}|V Δ k[1,n]|≥εn for fixed ε>0. Each of the following counts is at least c(ε)n for all sufficiently large n.

1. Even x≤n missing from V.
2. Odd x≤n missing from V, counting only x≤n/2 or 2x also missing.
3. Odd selected v in (n,2n].
4. Selected v=2x with n/2<x≤n and x missing.

Counts 2–4 hold without S₁. Count 3 requires only P with n<q≤2n. No claim about matching individual omissions to replacements is needed. The conclusions apply with an absolute positive c for large n to exact covers of size ≤n−1, with no separate distance assumption. In the case of complete doubling, count 2 forces Ω(n) odd omissions through n/2. The same conclusions apply to sequences far from both grids for which the measure of times with all distances >1/n tends to zero.

**Step 2. Counting even gaps.** Write e=|{v∈V odd : v>n}|/n. For i=0,1 partition the missing labels of parity i through n into low ones Aᵢ at x≤n/2, upper ones Uᵢ at x>n/2 with 2x absent, and upper ones with 2x present. Then

    |A₀|+|U₀| ≤ (39/40) en + o(n).                                     (1)

Only P and S₃ enter (1). Use exterior/ Steps 2–8 with C=9/4. After o(n) deletions, all Uᵢ end at 3n/4 and all holes through 3n/4 are double-free. Indeed S₃ forces q or 2q for almost all q≤(3/8−δ)n at each fixed δ>0 by the vacant unit interval in exterior/ Step 4. Then send δ down to zero. At t=x/n and λ(x)=∏_{p odd prime,p|x}(1−1/p), almost every even gap in A₀ satisfies λt/2≤e+o(1). Each surviving even U₀ gap satisfies λmin(t,2−2t)/2≤e+o(1), with further o(n) exceptional deletions. In these two prices every alternative to the gap is an odd speed above n. The low price uses terminal orders in (2n−x,2n]. The upper price uses the two ranges of exterior/ Step 7, with multiplicity at most two.

**Step 3. Proof of (1).** Fix a finite cutoff P₀ and θ∈(0,1). Remove the at most n/(θP₀) labels whose reciprocal prime sum above P₀ exceeds θ. Group by the primes dividing the odd part through P₀. For a pattern of density w and product L of its odd totient factors, λ≥(1−θ)L. Put α=(e+ε_n)/((1−θ)L) for a uniform positive ε_n→0 absorbing the errors of Step 2.
On each chain 2m,4m,8m,… for odd m with this pattern, the maximum double-free count through Xn is the ceiling of half the number of available levels. Summing these counts by levels 1,3,5,… gives wnX/3+O_{P₀}(log n) by CRT. In units of wn the maximum contribution of A₀ and U₀ combined, up to endpoint errors, is bounded by

    2α/3        for α<1/4,
    α−1/12      for 1/4≤α≤1/3,
    1/4         for α>1/3.

Indeed in the middle range the allowed windows are (0,2α] and [1−α,3/4]. Above 1/2 there is at most one level per chain. If that level is in the second window, omitting the intervening gap removes no level of that chain. Therefore the increment to the prefix count is exactly the difference of the two prefix counts at 3/4 and 1−α, up to endpoints. The other ranges follow by using the prefixes through 2α and 3/4 respectively. The bound is ≤3α/4 in every case. Summing uses Σ w/L<13/10 as in even/ Step 2. Send n→∞, P₀→∞, then θ↓0 to obtain (1).

**Step 4. Combining the counts.** Each upper omission outside U₀∪U₁ already needs its own even double above n. The size budget and (1) give

    |A₁|+|U₁| ≥ en/40−o(n).

By odd/ Steps 1–10 the number of odd speeds inside (n,2n] is Ω_ε(n). If the lower bound failed one could pass to a subsequence with o(n) such speeds, contradicting the grid distance. This supplies counts 2,3. In exterior/ Step 1, s=|[1,n]∖V|/n is at least ε/2−o(1) by size and distance, so its bound on f gives count 4. By even/ Steps 1–10, o(n) missing even integers through n contradict the same grid distance, proving count 1. All arguments by subsequences give uniform constants at fixed ε, by choosing a diagonal sequence of increasingly close violations otherwise.
For exact covers with |V|≤n−1, P through 2n forces linear distance from both grids by the elementary arguments in high/ Steps 6–7 and odd/ Step 11. Thus one can take ε absolute. No explicit threshold is supplied.

**Step 5. Passage from real times.** Write p for the measure on the circle with all distances >1/n. At a missed index t, every distance is ≥1/n. Fix 0<δ<1/20. Either the whole interval (t,t+δ/n²) is strictly clear, or some v∈V and integer b satisfy

    1 ≤ n(b−vt) ≤ 1+3δ.

Indeed before the first new contact the phases advance by at most Hδ/n². This includes initial contacts from below. For P, i=bq−av then satisfies 1≤i≤2 and 0≤in−q≤6δn. For Sⱼ it satisfies 1≤i≤3 and

    j(in−(1+3δ)q) ≤ v ≤ j(in−q).

Here i≤3 follows from i≤H/(jn)+1+3δ<4. For fixed i,q,v the congruence av≡−i mod q allows at most gcd(v,q)≤i numerators whenever solvable. Thus both exceptions cost O(δn²+n) indices, counting the possible v in each shifted interval. Orders q<δn cost O(δ²n²+n) more. Remaining intervals have bounded overlap for fixed δ. Their reduced centers are spaced by at least 1/(4n²) on the circle, each center has at most three tests and the shifts are ≤1/(δn²). The number of these intervals is O_δ(pn²). If p→0 let n→∞ then δ↓0 to get o(n²) missed indices. This extends exterior/ Step 15 to S₁.

**Step 6. Scope and replay.** Strict failures of the finite test are enough to force these restrictions. The real-time implication goes from vanishing measure to few missed indices. It does not assert the converse or a witness at arbitrary height. The verifier checks the chain increment, envelope and narrow-contact arithmetic, with the other checks in the cited folders. Run reproduce.sh from the project root.
