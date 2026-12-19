# Dividing out the pairwise factors

[Main results and proof index](README.md)

## 1. Reductions

Suppose one of [the theorems](README.md#1-statement) fails. Both give a sequence with $`N^{3-o(1)}`$ edges, $`D\ge N^{\mu_0}`$, $`0<|C|\le h\le N^{1+o(1)}`$ and

```math
\#\{\text{edges at fixed }x,y\text{ with }n\mid C\}
  \le N^{1+o(1)}/n
```

for all $`n\ge1`$. For Theorem 1, failure with every fixed margin and saving gives a sequence by taking both $`1/j`$ and choosing arbitrarily large indices. The counting bound follows by summing multiplicities over the nonzero multiples. For Theorem 2 take counterexamples with $`\epsilon\downarrow0`$, total weight at least $`N^{2-o(1)}`$ and $`h=N^{1+o(1)}`$. Retain only edges of weight at least $`N^{-1-o(1)}`$, taking this loss to zero sufficiently slowly. The discarded weight is negligible since there are at most $`N^3`$ triples. By $`w\le1/h`$ there are still $`N^{3-o(1)}`$ edges and (1) gives the stated bound.

Call a family with $`N^{3-o(1)}`$ edges full-exponent. Subpower means bounded by $`N^{o(1)}`$. By the counting bound we may suppose $`(C,xy)`$ is subpower. Indeed at fixed $`x,y`$ exclude $`|C|`$ divisible by any divisor of $`xy`$ larger than $`N^\sigma`$. There are at most $`N^{1-\sigma+o(1)}`$ such edges there, by the divisor bound for polynomially bounded integers. Take $`\sigma`$ down to zero sufficiently slowly.

Remove edges with $`A=0`$ or $`B=0`$. For example $`A=0`$ forces $`|C|=y/(y,z)`$ by primitivity. Thus $`C`$ is subpower since it divides $`y`$, and $`y\mid Cz`$ leaves only subpower many $`y`$ at each $`x,z`$. This is negligible.

We can fix the common gcd $`g`$ on a full-exponent family. More generally this works for any divisor common to two fixed positions, with a choice of divisor made per edge. Write $`n_j`$ for the number of labels in all three lists divisible by $`j`$, counting positions separately. Then $`\sum_j n_j\le N^{1+o(1)}`$. The edges with chosen divisor $`j`$ satisfying $`n_j<N^{1-\sigma}`$ number at most $`\sum_{j:n_j<N^{1-\sigma}} N n_j^2\le N^{3-\sigma+o(1)}`$. Take $`\sigma\downarrow0`$ sufficiently slowly, then fix one of the remaining subpower many choices. Divide all speeds by $`g`$ and reuse $`x,y,z`$ for the results. In these units $`\max(x,y,z)\ge N^{\mu_0}`$.

We now have $`(x,y)\mid C`$ and hence $`(x,y)`$ subpower. Apply the same selection rule to

```math
E=(x,z),\qquad F=(y,z)
```

successively. These are coprime since $`(x,y,z)=1`$, with $`E\mid B`$ and $`F\mid A`$. Make the replacements

```math
(x,y,z)\mapsto(x/E,y/F,z/(EF)),\qquad
(A,B,C)\mapsto(A/F,B/E,C).
```

This divides each term of the speed equation by $`EF`$. The coefficient tuple stays primitive, the pairwise speed gcds are subpower, and distinctness of labels within each mode is preserved. The counting bound is unchanged since the divisions are fixed throughout the family.

## 2. The reduced data

Take dyadic ranges and a subsequence so that each nonzero quantity under consideration has a uniform limiting exponent, writing $`[j]=\lim\log_N|j|`$. For the reduced data write

```math
[A]=\alpha,\quad [B]=\beta,\quad [C]=\gamma,\qquad
[x]=\chi,\quad [y]=\psi,\quad [z]=\zeta.
```

Switch $`x,y`$ if necessary to have $`\chi\ge\psi`$. We have $`\alpha,\beta,\gamma\le1`$ and

```math
L=\max(\chi+\alpha,\psi+\beta,\zeta+\gamma)>\alpha+\beta+\gamma. \tag{2}
```

In fact before the pairwise divisions, the maximum exceeds the sum of coefficient exponents by at least $`\mu_0-2`$, using the largest speed and the bound of one on each other coefficient exponent. Both sides then decrease by $`[E]+[F]`$.

Write $`\theta=\max(\alpha,\beta,\gamma)`$. If $`\theta=1`$ then $`\max(\chi,\psi,\zeta)>1`$. Otherwise all speed exponents would equal one by the full edge exponent and distinctness of labels. The maximum defining $`L`$ is attained at least twice by the equation, so two coefficient exponents would then equal one, contrary to (2).

Also

```math
(x,y),(x,z),(y,z),(A,C),(B,C),(C,xy)=N^{o(1)}. \tag{3}
```

Indeed the original gcds $`(A,C),(B,C)`$ divide the original $`y,x`$ respectively by primitivity. We need no bound for $`(A,B)`$. Finally every value of $`|C|`$ occurs at most $`N^{1-\gamma+o(1)}`$ times for fixed $`x,y`$, by the counting bound with $`n=|C|`$.
