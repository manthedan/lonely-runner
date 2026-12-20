# [THM_TAIL_PENCILS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement]. Fix $`k\ge2`$, integer $`P\ge48k^2`$. Let $`G=\prod_{p\in S}\mathbb Z/p^{a_p}`$ for any set of primes $`p\ge P`$, with $`1\le a_p\le\infty`$ and $`\mathbb Z/p^\infty=\mathbb Z_p`$. Take $`k`$ integral linear forms $`L_i`$ in two variables with pairwise determinant units on $`G`$. Suppose $`f_i:G\to[0,1]`$ are measurable. At almost every primitive pair $`v\in G^2`$ (no simultaneous zero modulo any $`p\in S`$), suppose

```math
\max_i f_i(L_i(v))=1\quad\text{or}\quad\sum_i f_i(L_i(v))\ge2. \tag{1}
```

For the unrestricted Haar means $`m_i`$,

```math
\max_i m_i\ge1-\frac{6k^2}{P-1}
  \qquad\text{or}\qquad \sum_i m_i\ge2-\frac{25k^2}{P-1}. \tag{2}
```

Neither the number of primes nor the number of digits enters.

Step 2 [single prime target]. On $`R=\mathbb Z/p^a`$ with $`a`$ finite, suppose (1) holds at all primitive pairs with threshold $`T=2-\delta`$, $`12k^2/p\le\delta\le1/2`$. With means $`\mu_i`$ we claim

```math
\max\mu_i\ge1-6k^2/p^2\qquad\text{or}\qquad M=\sum\mu_i\ge T-4/p^2. \tag{3}
```

Assume $`M<T`$, order $`\mu_1\ge\cdots\ge\mu_k`$. On an unrestricted uniform pair put $`X_i=f_i(L_i(v))`$, $`X=\sum X_i`$, $`B_i=1_{\{X_i=1\}}`$, $`A=\sum B_i`$, $`b_i=\mathbb E B_i`$, $`b=\sum b_i`$. Distinct rows are pairwise independent, so

```math
(1-b)(M-T)=\mathbb E[(1-A)(X-T)]+\sum_i b_i(1-\mu_i). \tag{4}
```

Step 3 [small full sets, uses 2]. When $`A=0`$ the possible loss in the expectation in (4) is at most $`2/p^2`$. For $`A\ge2`$, bound $`A-1`$ by the sum of all pair indicators. Pair $`(1,2)`$ loses at most

```math
\delta b_1 b_2+\min(b_1,b_2)\sum_{i>2}\mu_i
  \le b_1(1-\mu_1)+b_2(1-\mu_2)
```

by pair independence and $`M<T`$. Other pairs lose at most $`k b\sum_{i>2}b_i`$. If $`b\le1/(3k)`$ this proves (3) by $`1-\mu_i\ge1/3`$ for $`i>2`$.

Step 4 [large full set, uses 2]. Otherwise choose $`j`$ with $`b_j\ge1/(3k^2)`$. If $`\mu_j>1-\delta+1/p`$, every $`f_j`$ value exceeds $`1-\delta`$. Indeed condition on any smaller or equal value at a fixed input of row $`j`$. At least $`1-1/p`$ of the pairs there are primitive and on them the remaining sum is at least one. This contradicts $`M-\mu_j<1-1/p`$. Now on $`B_j=0`$ every primitive pair has $`X\ge T`$, even when another row is full. Therefore

```math
(1-b_j)(M-T)\ge b_j(1-\mu_j)-2/p^2
```

by pair independence. This proves (3) in this case.

Step 5 [reserved capacity, uses 2, LEM_DIGIT_FROBENIUS (1)]. Remains $`\mu_j\le1-\delta+1/p`$. Increase $`\mu_j`$ by $`\delta/2`$, leaving the other means unchanged, and denote this vector by $`v_i`$. Its sum is below $`2-\delta/2`$, each entry below one. Choose two axes among the forms, including any entry at least $`1-1/p`$ (at most one). In these coordinates modulo $`p`$ adjoin a dummy linear form distinct in direction from every other one, with exponent one. On the two axes put $`r_i=\lfloor p v_i\rfloor`$. On each nonaxis original form put $`r_i=\lfloor p v_i\rfloor+1`$. All exponents are below $`p`$ and

```math
1+\sum r_i< 2p-p\delta/2+k-1\le 2p-(k+1).
```

Thus their product including the dummy has some nonzero monomial $`X^uY^w`$ with $`u,w<p`$, by the leading monomial lemma.

Step 6 [uses 5]. Put $`c_i=r_i/p`$ on nonaxes and add $`(p-u)/p,(p-w)/p`$ respectively to $`r_i/p`$ on the axes. Then $`c_i>v_i`$ and $`\sum c_i=2-1/p`$. Choose offsets $`s_i\ge0`$ with $`\sum s_i>\delta`$ so that

```math
g_i=\min(1,f_i+s_i),\qquad \mathbb E g_i<c_i.
```

Indeed start with $`s_i=c_i-\mu_i`$ and add $`\delta b_j/2`$ to $`s_j`$. The added amount is at least $`2/p`$ and $`\mathbb E g_j\le\mu_j+(1-b_j)s_j<c_j`$ by $`c_j-\mu_j>\delta/2`$. Decrease all offsets slightly to make all inequalities strict.

Step 7 [uses 6, LEM_DIGIT_FROBENIUS (2)]. Give the dummy the function $`1_{\{z=0\bmod p\}}`$. Now (1) with threshold two holds everywhere, since on nonprimitive pairs the dummy is full. Apply the digit lemma with $`D=p^h`$ arbitrarily large and exponents $`\lceil Dg_i\rceil`$. Write $`Q=p^{a-1}D`$. The leading product lies in $`I_{pQ}`$, its dummy exponent is exactly $`Q`$, and its original exponents are strictly below $`pQc_i`$ for sufficiently large $`D`$. Raise each original exponent to $`pQc_i`$ on nonaxes or $`pQc_i-1`$ on axes. Membership persists. But this is the $`Q`$th power of the Step 5 product times

```math
X^{Q(p-u)-1}Y^{Q(p-w)-1}.
```

By Frobenius the Step 5 monomial gives a nonzero coefficient at $`(pQ-1,pQ-1)`$, impossible. This proves (3).

Step 8 [finite products, uses 3–7]. Start with $`\delta=12k^2/P`$. Remove any prime $`p`$ by averaging over that entire prime-power factor, increasing the deficit $`\delta`$ by $`4/p^2`$. Replace each averaged value $`z`$ by $`\min(1,z/(1-6k^2/p^2))`$. At each fixed primitive input in the remaining primes (3) proves the same pointwise alternative with the new threshold. Throughout $`\delta\le12k^2/P+4/(P-1)<1/2`$. Each final value is at most its original mean divided by $`\prod_p (1-6k^2/p^2)\ge1-6k^2/(P-1)`$. This gives (2).

Step 9 [infinite products, uses 8]. Exhaust by finite cylinders increasing in primes and digits. On each row cylinder substitute the $`1-1/(4k)`$ quantile of the corresponding values. At any primitive cylinder input, a random lift gives each row uniform in its prescribed cylinder. With probability at least $`3/4`$ all original values are at most these quantiles. The omitted primes fail primitivity with probability at most $`1/(P-1)`$. Thus (1) holds for the substituted finite system. Conditional variances tend to zero in mean by cylinder approximation, so the quantiles converge in $`L^1`$ to the original functions by Chebyshev. Pass (2) to the limit.

Step 10 [uses THM_ALL_RAYS]. For an actual almost-cover and any strict frame list with $`k\ge2`$ primitive rays, keep the real coordinates and all primes below $`P`$ fixed, where $`P`$ also exceeds every absolute determinant. At almost every such primitive base the ray activation probabilities averaged over all higher digits satisfy (2), by (1) and Fubini. In particular high prime effects in this disjunction can be bounded uniformly without any finite-conductor hypothesis.

Step 11 [checks]. The oracle tail_pencil_costs checks 2,044 overlap masks, 24,435 ordered-cost cases, 864 reserved-capacity calculations and 360 cumulative-loss cases. The ideal computations are in frobenius_tower.
