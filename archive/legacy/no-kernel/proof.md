# Proofs for a box with no short kernel vector

[Main results and proof index](README.md)

## 1. Conventions

Use $`V,n,L_i,P,Q,\lambda`$ from [the statements](README.md#1-results), including condition (1). For $`v\in V`$ write $`b_v`$ for the row representing $`v`$. A hit at time $`t`$ has $`|tv-m_v|\le1/N`$ for some integer $`m_v`$. Its center is $`m_v/v`$ modulo one. We work with lifts of the centers near the same lift of $`t`$. A change of time lift adds a common integral multiple of $`v`$ to each $`m_v`$ in the corresponding position, so every relation on the speeds gives a well-defined level on the numerators.

For a raw count we keep all hits. A raw triple at distinct centers is an ordered triple of simultaneous hits whose three centers are different. When we use a score, its expected value is the integral over time of the sum of scores of all such ordered triples. All deletions use the original reference size $`N`$.

## 2. Obtaining a central score

Call a label on the first coefficient axis unshifted, and the others shifted. Write $`U`$ for the list in use after preliminary deletions, and $`Z\subset U`$ for the unshifted part. We give the common reduction when the following hold.

* The pair-height hypothesis $`\#\{(v,w)\in U^2:H(v,w)\le RN\}=o_R(N^2)`$ holds for all fixed $`R`$, with $`H(v,w)=\max(v,w)/\gcd(v,w)`$.
* The expected raw ordered triple count at distinct centers on $`Z`$ is at most $`(2|Z|/N)^3+o(1)`$.
* We have $`p_N(U)\le 2\cdot10^{-5}+o(1)`$.

In all cases $`|U|\gg N`$, so $`P\gg_d N`$ by counting rows. By [pair geometry §1](geometry.md), pairs of independent rows with $`H(v,w)\le N^{3/2}`$ number at most $`N^{3/2+o(1)}`$. Each parallel pair with a shifted member lies on a line whose nonzero coordinate outside the first axis determines the row. Thus there are at most $`O(N L_2)=o(N^2)`$ such pairs. To verify the first bullet it therefore suffices to check pairs in $`Z`$.

At each center retain the longest interval. Write $`X`$ for the number of retained hits. For ordered triples at distinct centers give three retained hits the score $`\min(1,8/(X-2))`$, one discarded and two retained the score $`\min(1,2/(X-2))`$, and any others zero. The [two-displacement argument](../short-relations/moments.md) gives expected score at least

```math
(2|U|/N)^3+1/100-o(1).
```

Indeed the retained mean exceeds $`2/5`$, and the two integer inequalities (6), (7) there have slacks bounded below by $`-2,-136`$ respectively when one total vanishes. At each shift the exceptional probability is at most $`2p_N(U)`$, so the loss from $`1/80`$ is at most $`(2+136/6)\,2p_N(U)+o(1)`$. The marked pair bounds and restoration of discarded hits still apply on $`U`$.

Remove all-unshifted triples at the cost in the second bullet. At every other scored hit choose a distinguished pair including a shifted label and also including the discarded label if one exists. This is always possible. In each of the finitely many assignments of roles the pointwise completion bound is at most eight, since in the mixed case there are at most $`X-2`$ choices at the other retained centers. Discard scores with parallel distinguished pair at cost $`o(1)`$ using the elementary bound $`4/N^2`$ for a pair of hits at different centers.

For each remaining ordered triple select a shortest primitive scalar relation, allowing zero entries. Apply [the nonzero-level estimate](independent.md) using (1) and the independent distinguished pair. All hits for relations longer than $`LN`$ and the nonzero levels for the others cost at most $`(8+1/320)/N^3`$ per ordered triple. Together with the all-unshifted bound, these charges are at most $`(2|U|/N)^3+1/320+o(1)`$. The relation is chosen once per ordered triple independently of any changes in status of its labels.

Here $`L=2\cdot10^{10}`$, so the bound in (1) exceeds $`6LN`$. On the remaining hits, with numerators $`m_i`$, we have both $`\sum a_i m_i=0`$ and $`\sum a_i b_{v_i}=0`$. All entries of $`a`$ are nonzero since $`a`$ is parallel to the cross product of the speeds with the numerators, and the centers are distinct. The rows have rank two, with every pair independent by the nonzero coefficients. Apply [pair geometry §4](geometry.md) to keep only $`h=\max|a_i|\le Q^{30}`$. This leaves expected score at least

```math
1/100-1/320-o(1). \tag{2}
```

If instead $`p_N(U)=o(1)`$ we have $`3/320-o(1)`$ by using the full $`1/80`$.

## 3. Proof of Theorem A

If it fails, take a sequence with $`E(V)\le N^3Q^{-\kappa}`$ for fixed $`0<\kappa<1`$. Define a signed place-value encoding followed by absolute value, with a gap after the longest axis,

```math
C=\lceil L_1 Q^{99}\rceil,\qquad
F(b)=\sum_{j=2}^d b_j\prod_{2\le i<j}(10 L_i),\qquad
\widetilde v=|(b_v)_1+C F(b_v)|.
```

Every four-term equality of the signed images is a vector equality, by reduction first modulo $`C`$ and then by the displayed radices, since $`C>4L_1`$ eventually. The same applies to two-term equalities up to sign. Thus the $`\widetilde v`$ are distinct positive integers of size $`O_d(NQ^{100})`$, and $`E(\widetilde V)\le16E(V)`$. Indeed split an equality in the absolute values by its four signs. Each choice gives a signed four-term vector equality and hence the same signed equality on $`V`$. Pair the first two and the last two positions. Each pair has a sum or difference representation count up to reflection, of squared $`\ell^2`$ norm $`E(V)`$. Cauchy bounds the number for this sign choice by $`E(V)`$. For $`Z`$ the labels divided by $`|n_1|`$ are distinct positive integers at most $`L_1\le NQ`$, with energy at most $`E(V)`$.

Apply [the all-scales moment estimate](../speed-energy/range.md) to the two auxiliary lists at reference sizes $`1000N`$ and $`N`$ respectively and height parameters $`C_d Q^{100}`$ and $`Q`$. Its hypotheses hold with fixed positive exponents since $`Q\to\infty`$ and $`Q=N^{o(1)}`$. Make the $`o(N)`$ deletions on all three lists before scoring, using the correspondence of labels. Then §2 applies on the remaining $`U`$. Indeed $`p_N(U)=o(1)`$ by the union bound, and the distinct-center moment bound and §7 of that paper give the two required properties for $`Z`$, preserving them on further sublists. Removing a common factor from $`Z`$ preserves heights and simultaneous distinct-center events, since multiplication of time by that factor preserves Haar measure and equality of centers can be checked on real lifts near the time. The raw expectation at three different centers on the compressed list is at most $`8\mu^3+o(1)`$ at radius $`\mu/N`$ with $`\mu=1/1000`$.

On the distinguished pair in §2 further require that

```math
\gcd(\widetilde v,\widetilde w)\le Q^{10},
  \qquad \max(\widetilde v,\widetilde w)\ge N Q^{90}.
```

For $`r\le Q^{300}`$ the count of compressed labels divisible by $`r`$ is $`O_d(P/r)`$ by varying the first coordinate, since $`L_1\gg_d N^{1/d}`$. For larger $`r`$ use the absolute height bound $`O_d(NQ^{100})`$ divided by $`r`$. Summing squares above $`Q^{10}`$ gives $`o(N^2)`$ pairs. On shifted labels $`F`$ is a nonzero integer determining all but the first coordinate. If $`\widetilde v<NQ^{90}`$ then $`0<|F(b_v)|\le 2NQ^{90}/C`$ eventually since $`L_1\le NQ`$. Thus there are $`O_d(NQ^{-9})`$ such shifted labels. Both cuts cost $`o(1)`$ by the distinguished completion bound.

Now use [the section comparison](../dense-boxes/vector-recovery.md#4-section-estimate). The original expected score per ordered triple is at most $`J(a)/N^2`$, where $`J(a)`$ is the area of the central section of $`[-1,1]^3`$ orthogonal to $`a`$, divided by $`|a|`$. The signed encoding respects the vector relation and changing signs to take absolute values preserves the section area. For each such ordered triple the compressed maximal speed divided by $`N`$ and the compressed triple gcd is at least $`Q^{80}`$. Thus the compressed raw contribution at radius $`\mu/N`$ is at least $`(\mu^2 J(a)-4\mu Q^{-80})/N^2`$. Since $`J(a)\gg Q^{-30}`$, the relative error is uniformly $`o(1)`$. The injection of ordered triples and (2) with the full surplus give

```math
8\mu^3+o(1)\ge (1-o(1))\mu^2(3/320-o(1)).
```

This contradicts $`8\mu=1/125<3/320`$, proving Theorem A.

## 4. Proof of Theorem B

Suppose first there are $`o(N)`$ labels on the first axis. Remove them, preserving $`p_N\to0`$. Apply [the fixed-height theorem](../fixed-height/README.md) to obtain a further sublist still almost covering with normalized speed height polynomial in $`N`$. Keep its original speeds until the normalization below. At each label compute the fraction of its centers where its interval is the longest. We call this its winning fraction. Remove all labels with fraction below $`10^{-5}`$. As in [the dense-equation reduction](../dense-equations/proof.md), the new list $`U`$ satisfies $`p_N(U)\le 2\cdot10^{-5}+o(1)`$ and the recomputed fractions all exceed or equal $`10^{-5}`$. It has no unshifted labels, so §2 applies.

Let $`g=\gcd U`$ and use the polynomial-height labels $`v'=v/g`$. For $`t=(t'+j)/g`$ at a hit one has $`m_v=m'_{v'}+jv'`$. Hence simultaneous hits, equality of centers, and the central equation for the numerators are preserved across these lifts, using real centers near the observation time. The least speed at each active center corresponds exactly, and the winning fraction at each label is unchanged. The same follows by testing the numerator masks modulo $`v'`$ since $`v/\gcd(v,w)=v'/\gcd(v',w')`$. Transfer the score of (2) to the normalized list by averaging over the $`g`$ choices of $`j`$ at each $`t'`$. This preserves the integral and gives a restriction of the retained and mixed score to central hits for the same equations. Equivalently all our triple restrictions and the choices of distinguished positions can be made invariant under these lifts. Pair heights are unchanged.

Suppress mixed scores on the normalized list at discarded numerator gcd exceeding $`K_*=\lceil\exp((\log\log N)^3)\rceil`$. The divisor-tail argument of [long paths](../long-paths/reduction.md) §1 costs $`o(1)`$ because the speeds are now polynomial. Every pair position then has integrated load $`O(K_*/N^2)`$. By §2 the independent pairs of height at most $`N^{3/2}`$ number $`N^{3/2+o(1)}`$ and all participating pairs are independent, so removing triples containing any such pair costs $`o(1)`$.

The [vector recovery consequence](../dense-boxes/vector-recovery.md#3-bounded-equations-in-hit-scores) now applies with the fixed lower bound on winning fractions, pair exponent $`1+1/2`$, one scalar relation per triple, and $`h\le Q^{30}=N^{o(1)}`$. The pair threshold $`N^{3/2}`$ implies (2) there with exponent $`1/2`$ for large $`N`$. The independence of each participating pair gives the required local property by applying a rational functional vanishing on the anchor row and nonzero on all neighboring rows. The consequence gives, on a subsequence, $`\gg N^2`$ solutions in the surviving family to one fixed primitive equation. The relation holds on the original coefficient rows and all the pair and rank restrictions persist. This proves the desired conclusion along a subsequence when the first axis is negligible.

Finally, if no constants depending only on $`d`$ worked, take sequences of failures for $`\delta=1/j,B=j`$ with $`j`$ increasing. From each choose a failure at $`N`$ larger than all previous ones, with $`Q\ge j`$, $`\log Q/\log N\le1/j`$ and $`p_N(V)\le1/j`$. This is a single admissible sequence with negligible first axis, contradicting the preceding fixed equation and density on a subsequence. This proves Theorem B.
