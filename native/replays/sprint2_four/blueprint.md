# Missing even speeds are essential in complete doubling

Sprint at 453570f1. The proof uses the ordinary and first-shift tests together. It does not assume any distribution of speeds on odd primes. The main device is a packing of rows for a single missing odd x. The packing uses only one of the two even classes modulo four in (n,2n]. Compare chains/ Steps 2 and 5 and exterior/ Steps 6 and 16. The low-hole-indexed packing ruled out by chains/ Step 7 is different.

**Step 1. Statement.** Let n tend to infinity, H=⌊9n/4⌋, V⊆[1,H] integral, |V|≤n+o(n). Test

    P₂ at a/q with n<q≤2n,       S₁ at (a+1/n)/q with q≤n,

for reduced 0≤a<q. A hit means some v∈V satisfies ‖vt‖<1/n. Assume o(n²) missed indices in total. Let A be the absent odd x≤n/2 and define

    Z₀ = {v∈V : n<v≤H, and either v>2n or v is odd or 4 divides v}.

Then |Z₀|≥|A|−o(n). Along any subsequence where |Z₀|≤|A|+o(n), either |A|=o(n) or |A|=n/4+o(n) after extraction, and there are o(n) odd selected speeds in (n,2n].
In particular, assume all but o(n) missing odd y∈(n/2,n] have 2y∈V. If o(n) even integers through n are missing, then V is within o(n) edits of [1,n] or 2[1,n]. For sufficiently large n, any exact cover of P through 2n and S₁ with |V|<n and complete doubling must therefore omit Ω(n) even integers through n. The same holds for approximate doubling of just the odd upper-half gaps in this exact corollary.

**Step 2. Three tests.** Fix x∈A. For n<h≤2n, h≡0 mod 4, gcd(h,x)=1 use the following tests, deleting x from each list and clipping all labels above H.

    h>n+x                P₂, order h, inverse x            h,h−x,h+x,2h,2h−x,2h+x
    h≤n+x, 2h+x≤3n       S₁, order d=h−x, inverse −x       h,h+x,2h,2h+x
    h≤n+x, 2h+x>3n       P₂, order h+x, inverse x          h,h+x,h+2x

Here inverse r means numerator a with ar≡1 mod the order. At an ordinary order q the only residues are 0,±x. In the first line 3h−x>H. In the last line h+x≤2n and 2(h+x)−x>3n, so the table follows. For the middle line a hit requires |v−in|<d and v≡ix mod d for i=1,2,3. The bands give x,h then h+x,2h then 2h+x, before clipping. Indeed 2x≤n, h+x<2n, 2h+x≤3n, and the adjacent value h+2x in band three would be ≤3n−d. All bounds use strict hits. A missed test index specifies x,h up to two possibilities in these three lists (x is in (n−d,n] for S₁). Thus for all but o(n) members x of A, o(n) trials fail, uniformly by Markov.

**Step 3. Disjointness for fixed x.** Every remaining label is in the allowed region for Z₀. In the last line h+2x>2n because 2h+x>3n and h≤n+x imply x>n/3. The even labels h,2h,h+2x in the three lines are distinct across h. Indeed h≤2n, the labels 2h are divisible by four above 2n, and h+2x is 2 modulo four above 2n. The odd labels h±x are distinct because their residues ±x differ modulo 4. The labels 2h±x also have distinct residues within their pair, and are always above 2n+x (the minus sign occurs only in the first line), so they cannot conflict with h±x.
Consequently, writing λ(x)=∏_{p|x}(1−1/p) over primes for odd x, we have for these x

    |Z₀| ≥ nλ(x)/4 − o(n).                                             (1)

Indeed inclusion-exclusion on the progression has error ≤2^ω(x)≤2√n. Each trial needs a different member, even if one member can serve many different x.

**Step 4. Strict distribution inequality.** For fixed 0<c<1, among odd x≤n/2, the upper limiting proportion with λ(x)≤c is strictly smaller than c. All proportions in this step use the full set of such odd integers.
The limiting mean of 1/λ is at most 13/10. Expand into nonnegative squarefree divisor terms to obtain ∏_{p odd}(1+1/(p(p−1))). Truncation is justified by the summable weighted divisor series, since a multiple of odd d has relative frequency at most 3/d. Through prime 401 the product times 401/400 is <13/10. The remaining increments sum to at most 1/401, so that factor bounds their product. For c≤3/5 apply Markov to 1/λ−1 to obtain an upper bound (3/10)c/(1−c)<c.
Write t=1−c. For odd P≥3, restrict to x avoiding the odd primes ≤P, a proportion tending to θ=∏_{3≤p≤P}(1−1/p) over primes. The conditional limiting mean of 1−λ is at most

    Σ_{p>P} 1/p² ≤ Σ_{m>P odd} 1/(m²−1) = 1/(2(P+1)),

by CRT at each fixed prime and the same summable tail estimate. Thus the lower limiting fraction with λ>c is at least θ(1−1/(2(P+1)t)). For 1/5≤t≤2/5 take P=3. This exceeds t since 12t²−8t+1<0. For 0<t<1/5 use an odd P with 1/t−1≤P≤1/t+1. Then θ≥1/√P by multiplying ((m−1)/m)²≥(m−2)/m over odd m through P. The lower bound is ≥1/(2√P)>t since 4t(1+t)<1.

**Step 5. No intermediate equality.** Pass to limits a=lim 4|A|/n and z=lim 4|Z₀|/n. If 0<a<1 and z≤a, (1) forces almost all A to have λ≤a+o(1). Each of Step 4's bounds at c=a has strict slack and is continuous in c with its chosen fixed P or the same Markov bound. Hence it applies with upper bound still below a at a sufficiently small fixed increase of c. Contradiction. If a=1 then z≥1, since for any fixed c<1 a positive proportion of labels have λ>c. The case a=0 is immediate.

**Step 6. Near equality at a=1.** Suppose z=a=1. Take a fixed small ε>0. One may choose x/n∈(1/2−ε,1/2) in either odd class mod 4, x∈A, with λ(x)→1 and o(n) misses in its trials. Indeed on either progression in this interval the same CRT and conditional tail argument at any sufficiently large fixed P gives positive density with λ>1−ε' for each fixed ε'>0. Then diagonalize. Each such x uses all but o(n) labels in Z₀.
For v odd, n<v≤2n, only h±x can use v. For the x≡v mod 4 choice this requires v>n+x, and for the x≡−v mod 4 choice it requires v≤2n−x. Together the two choices leave only (3n/2−εn,3n/2+εn) up to o(n) exceptions. Send ε to zero. This proves the first assertion of Step 1 for all subsequences including a=0.

**Step 7. Applying the budget.** Every missing odd upper y with 2y∈V contributes a distinct speed in (n,2n] of class 2 mod 4. Removing these leaves |Z₀|≤|A|+o(n) if only o(n) evens through n are missing. By Steps 5–6 almost all odd speeds in (n,2n] are absent. The two-grid result now follows from odd/ Steps 1–10. The exact corollary uses odd/ Step 11 and high/ Step 7. In fact for exact covers with |V|<n,

    |{x≤n even : x∉V}| + |{n/2<y≤n odd : y,2y∉V}| ≫ n.

Otherwise both counts are negligible on a subsequence, which the preceding proof forbids. No third shifts are required.

**Step 8. Replay.** The class 2 mod 4 cannot simply replace 0. At n=13, x=5, h=14 and h=18 the second and third lines both allow v=28. This refutes disjointness only. The verifier checks the three families, disjointness, prime estimates and saturation tests exactly. The limiting proof is analytic. No claim of excluding the case with both parities missing is made.

Astra independently found the same disjoint family while studying the packing conjecture. Its finite approach uses the exact degree of x in a graph on the odd roots. This proof instead uses the limiting distribution and the equality case to charge odd speeds.
