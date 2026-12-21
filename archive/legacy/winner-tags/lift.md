# Divisibility and lifting

[Theorem and proof guide](README.md)

Use tags in vector spaces over the fixed prime field $`\mathbb F_\ell`$, with (1) of the statement. For a pair and a triple at distinct centers define

```math
D_{ij}=\frac{|v_i n_j-v_j n_i|}{(v_i,v_j)},\qquad
k=\gcd(D_{12},D_{13},D_{23}).
```

We show for each fixed integer $`K`$ that the probability of any elected triangle with $`k\le K`$ tends to zero. We use the lifts of [Panel Lines §§2–4](../panel-lines/README.md#2-a-choice-of-multipliers), replacing the panel test by a linear map of the tags. Some pairs can have small height here.

## 1. Cutting by one divisor

Let $`G=G_N`$ be any integer with $`\sum_{p\mid G}1/p=o(1)`$, always taking positive moduli and writing $`p`$ for a prime. Call the multiples of $`G`$ inside labels. Then

```math
\Pr(\text{some triangle has exactly two inside labels})=o(1). \tag{3}
```

Fix $`h`$ and put $`m=\ell^h`$. Choose a linear map of the tag space to $`\mathbb F_\ell^h`$ such that each color class, defined by its image, has at most $`N/m+o(N)`$ labels. Indeed a uniform random map sends different tags to the same color with probability $`1/m`$. Thus by (1) the expected sum over colors of squared deviations from $`|V_N|/m`$ is $`o(N^2)`$.

For inside labels enlarge the winner mask $`r_v(n)`$ by removing primes dividing $`G`$ from the gcd test. The test is decreasing under divisibility of $`(v,n)`$ because the labels meeting $`n/v`$ are the multiples of $`v/(v,n)`$. The total expected gain is at most $`2R\sum_{p\mid G}1/p=o(1)`$. The enlarged inside configuration of active labels is determined by $`Gt\bmod1`$. In fact the shift $`t\mapsto t+1/G`$ adds $`v/G`$ to the numerator and preserves this modified test.

Except on a set of probability $`O_R(1/B)+o(1)`$, there are at most $`B`$ enlarged inside hits. At that cutoff their colors specify at most $`3B^2`$ possible colors of the third label by the three orientations of (2). For each color let $`X`$ count outside winners of this color using the original election. By [Projection Cuts, Theorem 1](../projection-cuts/README.md#1-the-projection-theorem),

```math
\|\mathbb E[X\mid Gt\bmod1]-\mathbb EX\|_2=o(1).
```

Indeed every denominator $`G/(G,v)`$ for an outside label has at least one prime divisor of $`G`$, so the union bound on those primes suffices. The mean is at most $`2R/m+o(1)`$. Test against the event that this color is specified at the cutoff and sum over the fixed $`m`$ colors. This bounds the upper limit in (3) by $`O_R(1/B+B^2/m)`$. First increase $`m`$, then $`B`$.

Consequently

```math
\lim_{P\to\infty}\limsup_N\sup_{p\ge P}
\Pr(\text{some triangle has a unique minimum of }\nu_p(v_i))=0. \tag{4}
```

Indeed for any prime sequence tending to infinity, group the valuation levels in order into $`O(1/\eta)`$ blocks, each a singleton or containing at most $`2\eta N`$ labels. Keep levels with more than $`\eta N`$ labels separately and use greedy grouping on the others. A minimum and second minimum in different blocks give (3) at a boundary power of $`p`$. If they are different levels of the same block the distinct-center pair bound costs $`O_R(\eta)`$ over all such blocks. Send $`\eta\to0`$.

## 2. Choosing the pair

Suppose triangles with $`k\le K`$ occur with probability bounded below on a subsequence. Select one when possible. After further extraction either we can require all three pair heights divided by $`N`$ to tend to infinity uniformly, or we can require one specified pair, say $`1,2`$, to have height at most $`JN`$ for fixed $`J`$. In both cases retain probability bounded below. In the second case [the bounded-height result](slow.md) permits us to require one other specified pair to have height divided by $`N`$ tending to infinity. These alternatives follow by taking fixed cutoffs first and then increasing them sufficiently slowly.

Fix small $`\epsilon>0`$ and a large positive integer $`H`$. Use the block

```math
\mathcal P=\{p:\sqrt H\le\log\log p<\sqrt H+H\},
  \qquad \sum_{p\in\mathcal P}1/p=H+o(1),
```

and write $`\omega`$ for the number of distinct prime factors in this block. Take $`N\to\infty`$ first. On the pairs required to have growing height ratio we can assume

```math
(1-\epsilon)H\le\omega(D_{ij})\le2H. \tag{5}
```

Indeed at $`B=H(v_i,v_j)/N`$ each nonzero $`D_{ij}\le2RB`$ costs $`O_R(1/(N^2B))`$ by [the determinant count](../panel-lines/README.md#2-a-choice-of-multipliers). At fixed block and $`B\to\infty`$ the prime count on the integers through $`2RB`$ has limiting mean $`\sum1/p`$ and limiting variance at most this mean by uniform residues. The total failure probability has upper limit $`O_{R,\epsilon}(1/H)`$ by summing over the pairs.

In the second case we can also require

```math
\sum_{p\in\mathcal P:\ \nu_p(v_1)\ne\nu_p(v_2)}1/p
  \le\epsilon H. \tag{6}
```

Use [Scale Mass (5)](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) with $`L=J`$, $`y`$ half the least prime of the block and $`Z=\exp(y\epsilon H)`$. Every violating pair has $`W_y(v_1v_2/(v_1,v_2)^2)>Z`$. The count bound times $`4R^2/N^2`$ tends to zero as $`H\to\infty`$.

By (4) and Markov require also that the reciprocal mass of primes with a unique minimum is at most $`\epsilon H`$. At each tied minimum require the level to contain at least $`\delta N`$ labels, for some $`\delta>0`$ depending on the fixed block. Indeed any tie at smaller levels costs $`O_R(\delta)`$ per prime by the same pair bound. Take $`\delta`$ small enough. The source probability remains bounded below uniformly in large $`H`$ and sufficiently large $`N`$.

Choose a position $`z`$ and call the remaining positions $`i,j`$, requiring (5) on $`i,j`$. We can obtain reciprocal weight at least $`bH`$ of primes at which $`z`$ attains a tied minimum and $`p\nmid D_{ij}`$, with $`b=2/3-2\epsilon`$. In the first case sum the tied weights over the three positions and use the largest. In the second case take $`i,j`$ to be the specified pair with growing height ratio. The other position belongs to $`1,2`$, so it attains the tied minimum except for the losses from (4) and (6). Removing primes of $`D_{ij}`$ costs $`o(1)`$ by (5).

## 3. Transport and comparison

For each selected source time use all products $`d`$ of $`2H`$ different eligible primes. The sum of $`1/d`$ is at least

```math
(1-o(1))(bH)^{2H}/(2H)!, \tag{7}
```

since the probability of repeats in independent reciprocal draws tends to zero by the lower endpoint of the block. There are at most $`\exp(H+o(H))`$ possible dyadic ranges $`T\le d<2T`$ by the upper endpoint.

Lift each source in such a range to radius $`2TR`$ by

```math
t'=dt+j_0/G\bmod1,\qquad
G=\prod_{p\mid d}p^{\nu_p(v_z)},\qquad j_0\bmod G
\text{ uniform}.
```

Here $`G`$ divides all labels. Before period correction the new numerators are $`dn_l+j_0 v_l/G`$. Thus the determinants are multiplied by $`d`$. The label at $`z`$ remains elected with probability at least $`1-\sum_{p\mid d}1/p=1-o(1)`$. Indeed away from these primes its gcd is unchanged, and at each such prime dividing $`v_z`$ the new numerator is a unit unless $`p\mid j_0`$. The other two images may be raw hits. They have $`\omega(D'_{ij})\ge(3-\epsilon)H`$.

At each fixed target radius discard configurations where two winners at different centers have equal tags. This costs $`o_N(1)`$ in transported mass at fixed $`H`$ by (1) and the pair bound. In fact at each fixed $`d`$ only boundedly many $`G`$ can occur by the minimum-level cut. For fixed $`d,G`$ the unrestricted lift preserves uniform time, and we selected at most one source triple per time. At a remaining target each ordered raw pair admits at most three winning completions by (2), allowing the different roles.

Each resulting target triple has at most $`K`$ possible $`d`$ since $`k'=d k`$. At fixed $`d`$ the label in position $`z`$ specifies $`G`$. Among inverse lifts $`t=(t'+r/G)/d\bmod1`$, $`r\bmod dG`$ with $`j_0=-r\bmod G`$, each branch has density $`1/(dG)`$ and only a fraction $`1/d`$ qualify by $`d\mid n'_z+r v_z/G`$. Thus after including the harmonic weight $`1/d`$, the total density per ordered target pair is $`O_K(T^{-2})`$.

As in [Panel Lines §4](../panel-lines/README.md#4-comparison), the expected number of raw pairs with the required prime count is at most

```math
O_R(T^2)\exp((2-(3-\epsilon)\log3)H+o(H)).
```

Indeed sum $`3^{\omega(n)}`$ through $`4TR B`$ using the divisor expansion and $`\prod_{p\in\mathcal P}(1+2/p)\le\exp(2H+o(1))`$, and charge $`O_R(T/(N^2B))`$ per nonzero determinant. Summing over dyadic ranges, comparison with (7) and Stirling's formula require

```math
2+2\log(b/2)\le3-(3-\epsilon)\log3.
```

At zero the left side exceeds the right by $`\log3-1>0`$, a contradiction for small enough $`\epsilon`$.
