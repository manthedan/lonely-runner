# Restoration and reversal

[Main results and proof index](README.md)

## 1. Output at a variable width

For the pairs retained after [(12)](pairing.md#2-repeated-primes-and-coincident-directions) put

```math
U'=p_i p_j,\qquad J'=S U'.
```

Obtain $`l'`$ by the inverse residue formula at $`U'`$. Keep $`v`$ and use $`J',l'`$ to compute the new time $`t'`$ modulo one. Both extensions have integral numerators at the output and the reduced denominator at each anchor can only increase by divisibility from either input. These are [Late primes, State §2](../late-primes/state.md#2-matching-the-residues). To check applicability, the first two pair deletions there were kept for all relevant primes. Both $`p_i,p_j`$ are units on $`XY_0`$. The prime disappearing from input $`i`$ is $`R_i`$, common there and coprime to $`u_i`$ by its size. The new prime $`p_j`$ is coprime to $`c_i`$ by (12) and $`p_j\nmid S`$, and conversely. In particular each anchor has rank at most $`K`$ among multiples in the list of its new reduced denominator.

All four centers are distinct by the [determinant identities](../late-primes/pairing.md#2-the-output-radius) and the last exclusion in (12). All displacements within the triangle of index $`i`$ scale from its input by $`U'/U_i`$, and similarly for $`j`$. Normalized errors in units $`s/N`$ scale by the same signed factor. Thus all four hit at radius $`s'/N`$, where

```math
s'=s 2^{-m},\qquad m=\max\{n\in\mathbb Z:s2^{-n}\ge s J'/(\lambda W_s)\}.
```

Here $`m\sim (\log Z)/\log 2`$ uniformly since $`Z=W_s/S`$ and $`p_i,p_j\le L^2`$. In particular $`m`$ is in the range of (5).

At each branch we have

```math
N^2 (s')^{-2}dt'=(s/s')^2\frac{J'}{\gamma W_s^2}\,dv
\asymp\frac{dv}{\gamma J'}.
```

As in [Late primes, Pairing (14)](../late-primes/pairing.md#2-the-output-radius), the contribution of $`i,j`$ to the output measure is bounded by

```math
\frac{w_i w_j}{N^2p_i p_j}d\sigma
  \ll \frac{w_i w_j}{B m}(s')^{-2}dt'. \tag{13}
```

At fixed $`m,t'`$ and anchor labels the output numerators of the anchors are fixed after choosing a common lift. Hence $`J',l'\bmod\gamma,v`$ are fixed. For each prescribed ordered pair of primes, $`S,l_0`$ are then fixed, so the sum of $`w_i w_j`$ costs $`O(1)`$ by (11).

## 2. Using the largest prime

Still fix $`m,t'`$ and the anchor labels. Call a candidate any extension used in any retained realization at this output. Along with its label the normal is fixed by its hits up to sign. As the three absolute displacements all scale by the same factor from the input, their ratios to their gcd do not change. Thus $`f`$ and the chosen prime, its largest prime divisor at most $`L^2`$, are determined for that candidate by the output hits.

Suppose candidates exist. Let $`q`$ be the largest chosen prime across them. Fix one realization responsible for $`q`$, with other prime $`p_0`$, and fix an input branch at $`p_0`$ with multiplier $`U_0=\pm p_0 R_0`$. We claim that **every candidate at a smaller prime** gives an individual hit at that one input time at radius $`C_1 s/N`$.

First take its output normal $`(a,b,c)`$ and label $`z`$. We have $`q\nmid f`$ by maximality of the chosen prime for this candidate. We also have $`q\nmid u`$. Otherwise the anchors both have higher level at $`q`$ than $`z`$. Since $`q\mid J'`$ and $`q\nmid f`$, it divides the common displacement of this output triangle. Agreement of each anchor with $`z`$ then forces both anchor numerators divisible by $`q`$. This is impossible by comparison with the input at $`q`$ in the fixed realization. In fact at that input neither anchor gcd is divisible by $`q`$, as in [the rank argument](../late-primes/state.md#2-matching-the-residues). Thus $`q\nmid c`$.

In addition $`R_0\nmid c`$ since $`R_0>u`$ and $`L^2<R_0<N^{\kappa(1-\delta)}`$. The multiplier now changes from $`p_0 q`$ to $`U_0`$. At every prime dividing $`c`$ it changes by a unit, using the state of the **fixed realization**. Therefore

```math
c\mid (aP_0+bQ_0)J'+(aX+bY_0)l'
```

remains true after changing to the input displacement and residue. Indeed $`\gamma(aX+bY_0)=-cz`$ removes the residue ambiguity. This gives an integral numerator there. The error of the candidate is multiplied in absolute value by $`|U_0|/(p_0q)`$ and hence is at most

```math
\frac{s'}N\frac{2W_s}{J'}\le\frac{4s}{\lambda N}.
```

This proves the claim, since $`C_1>10/\lambda`$.

By (6) there can be at most $`K`$ such labels. Each determines only one prime at the output, so there are at most $`K+1`$ possible primes altogether. This is the reason for choosing the largest lost prime at each input rather than an arbitrary one.

## 3. Density bound

Let $`\Pi_*`$ be the retained measure with output attached. At each choice of the two anchor centers in the output there are at most $`K^2`$ possible ordered anchor labels by the ranks. The bound on the number of primes, the recovery following (13) and (5) now give

```math
\int D\,d\Pi_*\ll\mathcal L_2 D \tag{14}
```

for every nonnegative measurable function of output time and width. The constant may depend on the fixed cutoffs. Consequently $`\int F^2\,d\mu\ll1`$ by (12).

We may now reduce all the weights $`w_i`$ at each state by the common multiplier $`1/\max(1,F)`$. This preserves a positive lower bound on $`\int F\,d\mu`$, since by Cauchy the original integral squared is bounded by the new integral times $`\int(F+F^2)\,d\mu`$ in the old notation. Use the same symbols for the resulting weights and measures. By bounded mass of $`\mu`$, (11)–(14) continue to hold, and

```math
0\le F\le1,\qquad M=\int F^2\,d\mu\gg1,\qquad \Pi_*(1)=M-o(1).
\tag{15}
```
