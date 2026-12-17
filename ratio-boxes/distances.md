# Removing a unit of pair height

[Main results and proof index](README.md)

We prove Theorem 4 and give a version for polynomial heights. The cut decomposition comes from the individual prime valuations and the ordinary absolute value.

## 1. Isolating the coordinates of a tuple

Let $`k\ge3`$. Write $`I=\{1,\ldots,k\}`$. For a tuple of positive integers $`v_i`$ and each nonempty proper $`S\subset I`$ define $`d(S)`$ as follows. At each prime $`\ell`$ use one copy of $`\ell`$ for each positive integer level $`j`$ with

```math
\{i:\ell^j\mid v_i\}=S.
```

Ignore the levels common to all indices. Thus $`v_i/\gcd_j v_j`$ is the product of the $`d(S)`$ with $`i\in S`$. For each pair $`i,l`$, the numerator of $`v_i/v_l`$ in lowest terms is exactly

```math
\prod_{i\in S,\ l\notin S} d(S). \tag{1}
```

Indeed the sets at a given prime are nested. After cancellation all the remaining copies are on the same side.

Fix all entries except $`v_i`$ and suppose all pair heights are at most $`N^C`$. Every $`d(S)`$ except

```math
a_i=d(\{i\}),\qquad b_i=d(I\setminus\{i\})
```

divides the reduced numerator for some ratio of two fixed entries, since $`S`$ separates two of those entries. The [divisor bound](pairs.md#1-two-counting-estimates) therefore permits only $`N^{o(1)}`$ joint choices for all these other $`d(S)`$. For each choice the ratio to one fixed entry, by (1), determines $`v_i`$ as soon as $`a_i,b_i`$ are given. At most $`N^{1-\epsilon+o(1)}`$ ordered pairs of positive integers have product below $`N^{1-\epsilon}`$, by the harmonic sum. Consequently, outside at most $`N^{k-\epsilon+o(1)}`$ exceptional tuples,

```math
a_i b_i\ge N^{1-\epsilon}\qquad(i\in I) \tag{2}
```

whenever all pair heights are at most $`N^C`$.

## 2. The cut decomposition

Write $`u_i=\log_N v_i`$. By (1),

```math
2\log_N H(v_i,v_l)=|u_i-u_l|+\sum_S (\log_N d(S))\,d_S(i,l).
```

Indeed twice the larger logarithm of the reduced numerator and denominator equals their sum plus their absolute difference. The term $`|u_i-u_l|`$ is itself a sum of cuts. Sort the different $`u_i`$ and weight each separating cut between consecutive values by the size of the gap.

For $`k\ge3`$, combine the terms for $`\{i\}`$ and its complement to get the singleton coefficient $`\log_N(a_i b_i)`$. By (2) we can subtract $`1-\epsilon`$ from each of these $`k`$ coefficients and retain nonnegativity. Each off-diagonal distance uses exactly two singleton cuts. Dividing by two proves Theorem 4. When $`k=2`$ just use (1) of [the pair estimates](pairs.md#1-two-counting-estimates) to discard at most $`N^{2-\epsilon+o(1)}`$ pairs of height below $`N^{1-\epsilon}`$. The remaining nonnegative distance is a multiple of a single cut.

## 3. The improvement for polynomial height

Suppose, after division by a common integer, all speeds are at most $`N^C`$, and suppose

```math
\#\{(a,b,c,d)\in V^4:a+b=c+d\}\le N^{3-\kappa}
```

with $`0\le\kappa<1`$. The subtraction in Theorem 4 can be increased to $`1+\kappa-\epsilon`$ if we allow at most $`N^{k-\epsilon/4+o(1)}`$ exceptional tuples.

Use the same construction with the normalized integers. The argument now works also for $`k=2`$. Fix the other entries. The factor $`v_i/a_i`$ divides their least common multiple, since every prime level contributing to this factor occurs in at least one other entry. Thus $`v_i/a_i`$ takes at most $`N^{o(1)}`$ values. For any one value $`g`$, the entries with $`a_i<N^{1+\kappa-\epsilon}`$ lie in the grid $`g\{1,\ldots,\lfloor N^{1+\kappa-\epsilon}\rfloor\}`$. If there are $`m`$ such entries their sums have support of size at most $`2N^{1+\kappa-\epsilon}`$, so

```math
m^4\le2N^{1+\kappa-\epsilon}N^{3-\kappa}.
```

It follows that, outside the stated exceptional set, all singleton factors satisfy $`a_i\ge N^{1+\kappa-\epsilon}`$. Subtract from the cut coefficients for $`\{i\}`$ alone. For $`k=2`$ the two singleton indices are complementary, so their separate coefficients contribute both required subtractions even in this case.

## 4. Boxes in an almost cover

Suppose for uniform time on the circle that

```math
\Pr(\|vt\|>1/N\text{ for every }v\in V)\longrightarrow0.
```

By [the polynomial extraction theorem](../fixed-height/README.md), there is a sublist $`U`$ still satisfying this condition and an integer $`g>0`$ such that all speeds in $`U`$ are in $`g\{1,\ldots,\lfloor N^C\rfloor\}`$ for an absolute $`C`$. We keep the original $`N`$ in every estimate. If the energy bound holds on $`V`$ it holds on this sublist, so Section 3 applies with no size restrictions on the original speeds.

In each box of polynomial area, reduce the scale $`h/g`$ to $`p/q`$ with coprime positive integers $`p,q`$. If the box meets $`U`$, then $`p\le N^C B`$, by taking any element $`v=ha/b`$ of the intersection and using $`h/g=(v/g)b/a`$. As $`v/g`$ is an integer, every reduced denominator $`b`$ divides $`p`$. There are only $`N^{o(1)}`$ choices. In particular

```math
|U\cap Q(h;A,B)|\le A N^{o(1)}.
```

Hence if the intersection has size $`N^{1-o(1)}`$ and $`AB\le N^{1+o(1)}`$, then $`B=N^{o(1)}`$. At one denominator we have at least $`N^{1-o(1)}`$ speeds in an integer grid of length at most $`N^{1+o(1)}`$, by the integer scale reduction with the scale $`h/b`$. This forces additive energy $`N^{3-o(1)}`$ by Cauchy. These statements concern the retained sublist. Speeds left outside it may still have other structures.
