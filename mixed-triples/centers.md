# A pointwise bound after restricting the mixed scores

[Main results and proof index](README.md)

Use the [selected groups](classes.md#2-finding-the-scale) with two reliable pairs. Fix the original positions $`x,y,z`$. The hit at $`x`$ can be discarded. The other two hits are retained at different centers. At fixed time, scores summed over $`x`$ **at a single center** have no assumed bound, but the sum over centers of the maximum score at each center is bounded by one, up to a common absolute normalization. This holds for the mixed score since there are at most $`X-2`$ other centers and each individual score is at most $`\min(1,2/(X-2))`$, where $`X`$ is the retained count.

Assume the pointwise caps at $`x,y`$ and $`x,z`$ and the central-hit, height and individual assumptions of [the theorem](README.md). Write

```math
a x+b y+c z=0,\qquad a n_x+b n_y+c n_z=0,\qquad g=\gcd(b,c)>0.
```

Suppose every speed in the $`x`$ role has retained fraction at least a fixed $`\delta>0`$ in the full list. This means that a uniform numerator modulo $`x`$ gives a center with no smaller label in the list at least a fraction $`\delta`$ of the time. Indeed at a common center a hit of the faster label always implies the slower hit.

By the scale selection we have $`B=\log T`$, $`J=T^{1.1}`$, $`H_*=\exp((\log N)^{1/2000})`$, $`T\le20\log H_*`$. Assume $`h\le H_*`$, the common group parameter $`m\ge1`$, and

```math
|\log(h/m)|\le6J,\quad |\log(m_i/m)|\le6J,\quad
|\log(b_i/m)|\le6J,\quad d_i\le e^J,\quad H(\beta_i)\le e^J
```

in the notation $`\lambda_i=b_i/d_i`$ of that selection. The letters $`b_i`$ here refer to group numerators, distinct from the relation coefficient $`b`$. We will also assume

```math
\log g\le T^{.1}. \tag{A}
```

A derivation of (A) appears below and uses only the two original pointwise caps and the vector lift.

**Claim.** Except on $`o(N^2 B^{-200})`$ weight the pointwise completion load at every $`y,z`$ can be restricted to

```math
K=\exp(T^{.75}).
\tag{B}
```

Deletions in this statement can concern individual times. No restrictions on coverage are used beyond the retained fractions.

## 1. The size of the reciprocal groups

If $`\log m>\exp(10^5 J)`$, all the participating $`x`$ labels together cost negligible weight. Indeed consider a single group with rational center $`u`$ and its participating labels $`x=u d_i/b_i`$. Fix $`d_i=d`$. At a hit

```math
|u d t-b_i n_x|\le m e^{6J}/N=o(1).
```

All hits at this fixed $`d`$ have the same center and the nearest integer to $`u d t`$ must have a divisor $`b_i`$ in the indicated range. Thus there can be at most one retained hit there.

To bound the probability take time uniform over a sufficiently long integer number of periods so $`u d`$ times this length is a multiple of every possible $`b_i`$, as large as desired. Conditional on the indicated tolerance the nearest integer modulo this multiple is uniform. The [divisor estimate](../local-coordinates/window.md) with parameter $`L=\log m`$ bounds the probability of a divisor with logarithm in $`[L-6J,L+6J]`$ by $`O(L^{-1/1000})`$. Hence the number of participating labels in the group, using their retained fractions and summing over $`d\le e^J`$, is

```math
O_\delta(m e^{7J} L^{-1/1000})=o(m_i B^{-200}).
```

Each speed costs at most $`N`$ weight by the reliable pair bound. We may therefore assume

```math
\log\log(3m)\ll J.
\tag{C}
```

## 2. Few prime factors in a completion coefficient

Let $`\Omega`$ count prime factors with multiplicity. We may assume

```math
\Omega(|a|)\le T^2.
\tag{D}
```

At fixed $`y,z`$ there are $`O(e^{2J})`$ possible slopes $`b/c`$ by the bound on $`\beta_x`$ and the known group labels at $`y,z`$. On specifying $`g`$ and one sign the slope gives $`b,c`$. There are $`O(J)`$ dyadic intervals $`H\le h<2H`$ by the bound on $`h/m`$.

For $`1\le n\le2H`$ the average of $`(3/2)^{\Omega(n)}`$ is at most

```math
\prod_{p\le2H}(1-3/(2p))^{-1}
  \le \exp(O(1+\log\log(3H)))=\exp(O(J)).
```

Indeed expand using nonnegative prime-power increments and bound the probability of each multiple by its reciprocal. The last bound uses (C) and the prime reciprocal sum. Thus only $`H\exp(-cT^2)`$ signed choices of $`a`$ in this range can fail (D), for some absolute $`c>0`$. Each determines $`x`$ and costs at most $`1/H`$. Summing over the choices, including (A), proves the deletion bound without using a cap at $`y,z`$.

## 3. Reaching a retained numerator by removing primes

For fixed $`x`$ consider its smaller competitors $`v`$ from the original list for which

```math
d(x,v)=x/\gcd(x,v)\le Q,\qquad
Q=\min(H_*^3,\ m^2 e^{20J}).
```

They have the same center as $`x`$ exactly when $`d(x,v)\mid n_x`$. These tests use the vector of prime valuations of $`n_x`$ truncated at $`\lfloor\log Q/\log p\rfloor`$, for $`p\mid x,\ p\le Q`$. For a zero numerator use the full truncation values. Write $`F`$ for the minimum number of coordinates to set equal to zero in order to pass every test for retention, meaning no indicated competitor shares the center. The event $`F=0`$ has probability at least $`\delta`$ under independent uniform residues at these prime powers. In fact no test needs more than $`v_p(x)`$ powers at $`p`$, and a uniform numerator modulo $`x`$ has the stated retained fraction.

Changing one coordinate changes $`F`$ by at most one, since that coordinate can always be set to zero. Each coordinate is nonzero with probability $`1/p`$. Under the product law

```math
{\mathrm{Var}}(F)\le\sum_{p\le Q}1/p\ll J
```

by the independent-coordinate variance bound, or by exposing the coordinates one at a time and summing the conditional variances of the successive conditional expectations. The conditional means for the possible values of the next coordinate lie in an interval of length one, with one value attained with probability at least $`1-1/p`$. The reciprocal sum bound uses (C). Consequently $`\delta(\mathbb EF)^2\le{\mathrm{Var}}(F)`$ and

```math
\Pr(F>T^{.7})\ll_\delta T^{-.3}. \tag{E}
```

This applies also at an actual fixed pair $`x,y`$ conditional on both hitting, with an additional $`o(T^{-100})`$ error. We detail the replacement. Take a uniform integer number of time periods divisible by all tested prime powers. For any requirements on at most $`2\lceil T^2\rceil+2`$ coordinates the probability error is $`O(q N^{-\epsilon})`$ by [the residue calculation](../rescaled-triples/congruences.md#1-residues-of-the-numerators), where $`q\le Q^{2\lceil T^2\rceil+2}=N^{o(1)}`$. Put $`k=\lceil T^2\rceil`$. In both laws the chance of at least $`k`$ nonzero coordinates is at most

```math
\frac{(C J)^k}{k!}+N^{-\epsilon+o(1)}
```

by the union bound. For each specified support of size below $`k`$ and specified positive truncated values there, impose the zeroes elsewhere by inclusion-exclusion truncated before degree $`k`$. The sum of the Bonferroni errors over these supports and values is bounded by

```math
e^{C J}\frac{(C J)^k}{k!}+N^{-\epsilon+o(1)}.
```

Indeed in the product law sum the specified values on the first support to obtain the product of its reciprocal primes. Sum the additional $`k`$ divisibility tests similarly. In transferring the individual terms and these error bounds, the number of choices is at most $`(2+Q)^{O(k)}=N^{o(1)}`$, by encoding each prime power by a single integer. This proves the stated replacement. The tests and $`F`$ are invariant under adding an integral period, even if the truncated primes range beyond the exponents in $`x`$.

By the reliable pointwise cap at $`x,y`$ the removal of hits failing $`F\le T^{.7}`$ therefore costs $`o(N^2 B^{-200})`$ in total.

## 4. Distinguishing completions at one center

Fix the time, $`y,z`$ and a center different from the two fixed centers. All positive completions $`x`$ there give the same slope $`b/c`$. Indeed subtract the first relation multiplied by that center from the second, using real lifts near the time. The coefficients at $`b,c`$ are nonzero. Fix $`g`$, so up to a common sign the values $`b,c`$ are fixed. Then

```math
x=\frac{|b y+c z|}{|a|}.
```

For two such speeds $`x>v`$, writing $`a(v)`$ for the coefficient at $`v`$,

```math
d(x,v)=\frac{|a(v)|}{\gcd(a(v),a)}\le Q.
```

Indeed $`|a(v)|\le \min(H_*,m e^{6J})`$. The shared center gives $`d(x,v)\mid n_x`$.

For each $`x`$ choose a set $`S_x`$ of at most $`T^{.7}`$ primes achieving the deletion in §3. Every smaller completion $`v`$ satisfies

```math
\text{for some }p\in S_x,\qquad v_p(|a(v)|)>v_p(|a|).
\tag{F}
```

Otherwise $`d(x,v)`$ would survive the deletion.

These certificates bound the number of distinct speeds in the fiber by $`(1+\lceil T^2\rceil)^{1+\lfloor T^{.7}\rfloor}`$. In any sublist take its smallest speed $`v`$. Assign each larger $`x`$ to one witnessing pair $`(p,v_p(|a|))`$ from (F). There are at most $`\Omega(|a(v)|)\le T^2`$ such pairs. Within each resulting sublist the indicated prime cannot distinguish any two members, so it can be dropped from all their certificates. Iterate, stopping with at most one speed when the certificate length is zero. This proves the bound by induction.

Summing over the $`\exp(T^{.1})`$ possible $`g`$ gives at most $`\exp(T^{.75})`$ distinct completions at any one center for large $`T`$. The assumed sum of the maximum scores over centers now proves (B).

## 5. The common coefficient divisor

Here are sufficient inputs for (A), before imposing any bound at $`y,z`$. Use the [initial vector estimates](factors.md#1-initial-estimates-with-two-pairs), with $`Y_i/e_i`$ the vector assigned to label $`i`$ in least-denominator form. Suppose the individual prime support bounds there hold and pairs involving $`x`$ have no prime outside $`\mathcal P`$ in both attached integers. Only the original two pair caps are needed for these conditions. The other inputs are the minor count for $`x,z`$ and [the vector congruence bound](../rescaled-triples/congruences.md#2-vector-identities) for $`C_y`$ at $`x,z`$.

We can assume $`\log g\le J`$ by including this quantity in the initial list bounded at size selection. Indeed its expectation before the size bins is $`O(T)`$ by [the original coefficient estimate (7)](../short-span/slopes.md#3-proof-of-lemma-2-the-original-coefficients), valid with just two pair caps. This preliminary deletion costs a vanishing proportion at that step. Apply §1 first for the bound (C).

By primitivity $`g\mid n_x`$, since $`g\mid b,c`$ and $`\gcd(a,g)=1`$. At fixed $`x,y`$ the part of $`g`$ supported on $`\mathcal P`$ therefore has logarithm at most $`T^{.09}`$ outside negligible weight. Indeed the one-coordinate divisibility probability is $`O(1/d)`$ for every $`d\le H_*`$ by the residue calculation above. Use the sum over smooth divisors and $`\sigma=1/(201\log T)`$ as in [the remaining factor bound](../rescaled-triples/factors.md#3-bounding-the-remaining-factor). We can also omit any occurrence of $`p\mid g,e_y`$ outside $`\mathcal P`$. Up to $`Z`$ there are at most $`O(T^{65})`$ candidate primes for $`y`$, each above $`T^{200}`$. Above $`Z`$ they must divide $`b_y`$, so their reciprocal sum is $`O(\log(2b_y)/Z)=o(T^{-100})`$ by (C) and $`Z=\exp(T^{32})`$. We need only test primes $`\le H_*`$ since $`g\le H_*`$. This again uses the reliable cap at $`x,y`$.

For every remaining prime in $`g`$ outside $`\mathcal P`$, the vector valuation at $`y`$ is nonnegative. The valuations at $`x,z`$ cannot both be positive by the reliable-pair deletion. Thus $`k_y(p)=0`$. The remaining part of $`g`$ divides $`C_y`$ and every corresponding integer minor at $`x,z`$. Indeed crossing the vector equation separately with the primitive numerator vectors at $`x,z`$ gives divisibility of the minor times $`a e_y`$ and $`c e_y`$ by $`b`$. Primitivity suffices prime by prime since these primes do not divide $`e_y`$.

Apply the minor argument at this one pair to the remaining part of $`g`$, using $`\log g\le J`$. The proof of [§3](../rescaled-triples/factors.md#3-bounding-the-remaining-factor) applies unchanged with lower cutoff $`\exp(T^{.09})/2`$, since $`81/4000<.09`$. This proves (A).
