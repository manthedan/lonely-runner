# An obstruction to the projected-count criterion itself

**C1 [precise scope].** Use [Steps 13–15](blueprint.md), including placing 2 first, putting aside only smooth orders and (in unrestricted rank) those with τ(b)>exp(ρ S) as in Steps 20–21. Require max_c L_{p,c}=o(1) at every removal for orders not put aside. The following cutoffs for this particular requirement are sharp at the exponent level, with no endpoint claim.
* At fixed rank bound r≥3, R=m^α works at every (r−2)/r<α<1 under the pointwise premises and sufficiently small η in Step 16. Every 0<α<(r−2)/r can fail.
* With unrestricted rank, R=m exp(−d S) works at every 0<d<2 by Steps 20–23. Every d>2 can fail.
The obstructions occur **throughout** windows of length 1/(8N) in primitive ordinary races, even with G≤1/R, Y_R≤(log T)^{-2} and X≥mR. Every window in the construction actually has a common successful lift. This is a ceiling on paying for all projections in (3). Retaining only projections realized in a tuple or changing the initial prime choices is not excluded.

**C2 [prime sets].** For each large integer m choose h and a set P of odd primes ≤h, with minimum much larger than (log m)² and the initial prime cutoff. Put C equal to a power of two in [h,2h). For every p in P choose ⌊R⌋ distinct squarefree odd f on P excluding p, with Cpf≤m. All f will have at most r−2 prime factors in the bounded case and o(S) in the unrestricted case. Also m/(RC) grows faster than any power of log m.

**C3 [bounded rank].** Take h=R^{1/(r−2)}(log m)² and P the primes in [√h,h]. The elementary bounds in [audit §2](audit.md) give ≫h/log h choices. Products of r−2 distinct primes supply more than R choices for each p. Since Cpf≤2h^r=o(m), all requirements of C2 hold, choosing η sufficiently small in Step 16.

**C4 [unrestricted].** Take h=exp(S/2), choose 0<κ<min(1,d−2), 0<δ<κ/10, and let P be the primes in [h^{1−δ},h]. Put w=δ/20, L=log m, k=⌈2L/((1−δ/2)S)⌉, and A=(log R+(1+κ/2)S)/k. Then A=(1−δ/2+o(1))log h. Form a product of k different primes in P excluding p. After i choices let t be the log product minus iA. At each step take the next log prime in [A−t−wS,A−t+wS], keeping |t|≤wS starting from zero. This interval lies inside [(1−δ)log h,log h].

**C5 [C4].** Each step has reciprocal prime sum ≫_δ 1. Indeed split its prime range into successive multiplicative blocks of sufficiently large fixed ratio H. The bounds of audit §2 imply ≫U/log U primes in [U,HU], so ≫1/log h reciprocal mass per block over ≫_δ log h blocks. Excluding k+1 primes costs o(1). The distinct products have reciprocal sum ≥c_δ^k/k! by multiplying the lower bounds. Since k log k=(1/(1−δ/2)+o(1))S, this sum is ≥exp(−(1+δ)S) eventually. Each product is at least R exp((1+κ/2−w)S), proving there are more than R choices. At the other end Cpf≤2R exp((2+κ/2+w)S)=o(m). This proves C2.

**C6 [actual contacts].** For each p,f of C2 multiply Cpf by the unique power of two giving b in [m,2m). Merge duplicate b. There are at most hR orders, and each p still has ⌊R⌋ distinct ones. Take Z=⌈m/C⌉, N=⌈32RCZ⌉, and I centered at 1/Z of radius 1/(16N). At each b take all numerators

```math
a=CZ+u,\qquad 1\le u\le b/(256RC),\qquad (a,b)=1.
```

The count n_b lies between b/(1024RC) and b/(256RC) for large m. Half the u are odd up to rounding. Each odd prime of b excludes at most the length divided by that prime plus one. Use C2, ω(b)=O(log m), and m/(RC) larger than any power of log m.

**C7 [C6].** We have a≤2m, a≤N/(8R). On I,

```math
|ax-C|\le u/Z+a/(16N)<b/N,\qquad b<N/2.
```

Each row thus forbids k=−C/a mod b (modular division). At fixed b the classes are distinct, since agreement requires b/C dividing the difference of two u. Every class projects to **zero** modulo C. The total row count is ≤m/128 and G≤1/R because Σ n_b/b≤h/(256C). These orders are between R and T, contain a prime above y, and in unrestricted rank τ(b)≤O(log m)2^{k+1}=exp(o(S)). None is put aside.

**C8 [failure].** Consider the last revealed prime p of P. Each of its designated orders contributes at c=C in (3), with the extra power of two included in the residual factor f of (3). Thus L_{p,C}≥⌊R⌋/(1024R). This holds regardless of the ordering within P. In fact the common dangerous projection can be avoided just by taking k odd. Paying for it uniformly was too expensive.

**C9 [completion].** Pad to m rows with numerator one at fresh distinct primes larger than N². Then Y_R≤4m/N≤(log T)^{-2} and X=N/8≥mR. Take Q to be the least common multiple of all actual orders. Use the first N−1−m positive integers in residues [Z/4,3Z/4] mod Z as W. Their maximum is ≤3N and they contain consecutive integers. Thus ‖wx‖≥1/4−3/16>1/N on I. The QW and Qa/b are distinct. The gcd divides Q and each prime of Q is absent from a row using its full power, proving primitivity. Use odd k and the residue (p−1)/2 at every padding prime p by the Chinese remainder theorem. This clears the whole window. No obstruction to **existence** has been shown here.
