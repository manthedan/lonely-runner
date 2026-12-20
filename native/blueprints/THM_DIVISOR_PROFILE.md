# [THM_DIVISOR_PROFILE](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement]. Take an actual almost-cover $`V_n\subset[1,3n]`$, $`|V_n|\le n+o(n)`$, with weak density $`f(x,r)`$ on $`\mathbb R_{>0}\times\widehat{\mathbb Z}`$ and positional density $`F(x)=\int f(x,r)\,dr`$. Suppose for every fixed $`d\ge1`$

```math
d\int_{d\widehat{\mathbb Z}} f(x,r)\,dr=F(x)\quad\text{a.e. }x. \tag{1}
```

Then $`|V_n\triangle[1,n-1]|=o(n)`$. Arbitrary dependence on unit residues within a divisibility class is allowed.

Step 2 [averages]. Almost everywhere in $`x`$, averaging $`f(x,r)`$ against any absolutely continuous probability invariant under multiplication by profinite units gives $`F(x)`$. Indeed the invariant sets modulo $`m`$ are unions of classes of $`\gcd(r,m)`$, so (1) and inclusion-exclusion suffice on every finite quotient. Approximate any invariant density by conditional means on those quotients. In particular this applies to $`U_a=\{b:(a,b)\text{ primitive}\}`$ with normalized Haar restriction for almost every $`a`$, since $`\sum_{p\mid a}1/p<\infty`$ a.s. by expectation. This restriction also survives translation by $`ka`$ and negation.

Step 3 [uses THM_TWO_SIDED_NEAR_UNIT_SAT]. Suppose the profile is in Case 1. Since near-unit status is invariant under units and the near-unit set has positive Haar measure, $`F=1`$ a.e. on a two-sided neighborhood of 2. Positivity follows by excluding the first finitely many primes and using the convergent reciprocal-square tail. The goal is to obtain all rows of the exact THM_SCALAR_THREE certificate with $`F`$ in place of a scalar profile.

Step 4 [uses THM_ALL_RAYS, THM_TAIL_PENCILS]. Fix large $`P`$ and write $`G_P=\prod_{p<P}\mathbb Z_p`$. Write $`f_P(x,a)`$ for the mean over all other primes at fixed $`a\in G_P`$. At an a.e. strict frame with at most $`k`$ rays and all prime factors of pair determinants and eligible multipliers below $`P`$, assume $`P>48k^2`$. For a.e. primitive pair of low coordinates, either some ray has summed individual $`f_P`$ at least $`1-\delta`$ or the full list sums to at least $`2-\delta`$, $`\delta=25k^2/(P-1)`$. Indeed apply the tail theorem to fused ray activations, then use the union bound. Each marginal uses uniform high primes even for multiples since the multipliers are units there. A single ray is certain by THM_ALL_RAYS and obeys the first alternative.

Step 5 [uses 2,4]. Use a low unit $`a`$ uniform in $`G_P^\times`$, and an independent $`b`$ uniform on $`M^l G_P`$ with $`M=\prod_{p<P} p`$, $`l\to\infty`$. Such pairs still have absolutely continuous primitive law. For fixed $`j\ne0`$ and $`k'`$,

```math
f_P(x,j a+k'b)\longrightarrow f_P(x,j a)\quad\text{in }L^1
```

over bounded $`x`$ and these inputs. This follows by cylinder approximation since $`ja`$ has bounded density at fixed $`P,j`$, unchanged in bound after translation. In particular it holds after any nonsingular affine substitution for $`x`$. By Step 2 the expectation of $`f_P(x,ja)`$ over $`a`$ is $`F(x)`$, and the expectation of $`f_P(x,b)`$ over $`b`$ is exactly $`F(x)`$ for every $`l`$. No limit is required for the values at $`b`$.

Step 6 [midpoint, uses 4–5, THM_MIDPOINT_RETURN Step 2]. For $`u,v\in I\subset(3/2,2)`$ take $`q=(u+v)/2`$ with mark $`a`$ and $`h=(u-v)/2`$ with mark $`b`$. At zero shear the only eligible positive rows are $`q,u,v,|h|`$. Put $`R(x)=f_P(x,a)`$. Then for almost every $`a,u,v`$,

```math
R(u)<1-\delta\ \Longrightarrow\
R(v)+R(q)+F(|h|)\ge1-\delta. \tag{2}
```

Indeed whenever $`f_P(u,a+b)<1-\delta`$, Step 4 gives this lower bound with $`f_P(v,a-b)`$ and $`f_P(|h|,\pm b)`$ in place of $`R(v),F(|h|)`$. Average against any bounded nonnegative test of $`u,v,a`$ supported where $`R(u)\le1-\delta-\epsilon`$. The exceptional mass is $`o(1)`$ by Step 5. Let $`l\to\infty`$, then $`\epsilon\downarrow0`$. This proves (2). Divide $`R,F`$ by $`1-\delta`$ and clip each to one. The weighted midpoint lemma applies. Average over $`a`$ and let $`P\to\infty`$ to obtain

```math
\int_I F+\int_0^{|I|/2} F\ge |I|/2. \tag{3}
```

Step 7 [saturation, uses 2,3,6]. For almost every $`3/2<q<2`$ with $`F(q)<1`$, choose a good denominator mark $`a`$ in the full profinite group with $`f(q,a)<1`$ and $`|U_a|>0`$. No multiple other than $`q`$ fits. By THM_ALL_RAYS some other ray is certain or their sum exceeds one. In the unshifted test average the input mark on $`U_a`$. Step 2 gives

```math
\sum_{j\in\mathbb Z}F(|t+jq|)\ge1\qquad\text{for a.e. }t.
```

Together with (3), Step 4 of THM_MIDPOINT_RETURN now applies verbatim and gives $`F=1`$ on $`(7/4,2)`$ up to null sets.

Step 8 [linear rows]. Steps 6–7 give rows P and S of THM_SCALAR_THREE. Rows L,Q hold for $`F`$ as well. In each unshifted test first average the sum of all individual row probabilities over a Haar pair conditioned primitive. Each row image is absolutely continuous and invariant under units. Use Step 2 and then the same real line translations as in THM_SCALAR_THREE Step 4.

Step 9 [phase rows, uses 4–5]. Use exactly the finite lists and rational phases of THM_SCALAR_THREE Steps 2–3. Increase $`k`$ and then $`P`$ as needed for all of them. At fixed $`P`$, in the basis with columns $`(x,\beta/x)`$ and $`(\epsilon,(1+\epsilon\beta/x)/x)`$ give the first column mark $`a`$, the second $`b`$. For each row $`(j,-m)`$ the individual mean is $`f_P(jx-m\epsilon,ja-mb)`$, on each stable cell as $`\epsilon\downarrow0`$. Pass first to zero through good real translates by $`L^1`$ continuity as there, then $`l\to\infty`$ by Step 5. The alternatives of Step 4 are closed. Thus simultaneously in all required phases, a.e. in $`x,a`$, the same vector

```math
u_j=\min(1,f_P(jx,ja)/(1-\delta))
```

satisfies the scalar phase disjunction. If any term clips to one its own group suffices. Otherwise division provides both required thresholds. Apply each pointwise nonnegative weight bound before averaging in $`a`$. By Step 5 the averages of $`u_j`$ are at most $`F(jx)/(1-\delta)`$. Let $`P\to\infty`$. This gives the exact D rows for $`F`$.

Step 10 [uses 8,9, THM_SCALAR_THREE Steps 5–6]. Therefore $`\int F\ge273708706171/272272000000>1`$, a contradiction. THM_CASE2_ALL_HEIGHT gives the grid conclusion with some multiplier in $`\{1,2,3\}`$. Condition (1) at $`d`$ equal to this multiplier forces it to be one.

Step 11 [finite check]. The oracle function divisor_averages tests signed nonzero perturbations with vanishing divisible means on 11 finite rings. It checks 5,859 affine averages, 651 unit averages, 95 divisibility classes and 308 low digit congruences. The dual replay is scalar_three().
