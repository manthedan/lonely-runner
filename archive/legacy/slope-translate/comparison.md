# Comparing two columns

[Main results and proof index](README.md)

Use [the table and preparation](local.md) with $`0.992\le\alpha\le1`$ and modulus $`M=N^{\mu+o(1)}`$, first in the range

```math
2.70\le\mu\le2.71.
```

Assume $`|H|\le N^{1+o(1)}`$. Put $`\eta=1-\alpha`$ and take the three primes with the following cumulative product exponents, adding $`i\epsilon`$ in row $`i`$, where $`\epsilon=1/10000`$.

```math
\begin{array}{c|c|c}
  i & \text{cumulative exponent before addition} & \text{residues}\\ \hline
  1 & 2.795\alpha-\mu & 4\\
  2 & 2.953\alpha-\mu & 3\\
  3 & 1+2\alpha-\mu & 2
\end{array}
```

All increments are positive. Before the first step $`\mu>2.699\alpha`$, and at the next two steps the combined exponents exceed the respective thresholds by the added margins. Put

```math
U=1+2\alpha-\mu+3\epsilon
```

for the final auxiliary exponent. The product of the primes is denoted by $`P`$. The number of records is at most $`N^{S+o(1)}`$ with

```math
\begin{aligned}
  S&=2+9.748\alpha-4\mu+9\epsilon\\
  &\le0.948-9.748\eta+9\epsilon,\qquad
    S+16\eta+2\epsilon<1.
\end{aligned} \tag{1}
```

## 1. The selected group

Take the $`N^{15\alpha-o(1)}`$ incidences from [the three steps](local.md#4-the-three-steps). Group by the $`13`$ nonmissing labels and their record. Write $`A_0`$ for the number of different columns in one group and $`D_0`$ for its number of incidences, that is, pairs of the column and the missing label.

There are at most $`N^{13+S+o(1)}`$ groups. The sum of the $`A_0`$ is at most $`N^{14\alpha+o(1)}`$, since each column has $`N^{\alpha+o(1)}`$ neighbors and the nonmissing labels with the column determine the record. Hence some group satisfies

```math
D_0\ge N^{2-15\eta-S-o(1)},\qquad
D_0\ge A_0 N^{\alpha-o(1)}. \tag{2}
```

Indeed groups failing either contribute a vanishing fraction by taking the two losses tending to zero sufficiently slowly.

At each missing label $`h`$ keep one most frequent value of its difference from the reference modulo $`P`$. This costs a bounded factor by local recovery. Cauchy and the size of $`H`$ give at least

```math
N^{-1-o(1)} D_0^2 \tag{3}
```

ordered pairs of columns $`z,z'`$ with a common missing label, counting that label.

Write $`C,C'`$ for the denominators of $`Y(h,z),Y(h,z')`$ and $`g=(C,C')`$. Discard

```math
g>N^{2\alpha-1-\epsilon}.
```

Indeed, given $`h,z`$ there are subpower many divisors $`g`$ of $`C`$, at most $`N^{\eta+\epsilon+o(1)}`$ choices of $`C'`$ divisible by each such large divisor, and subpower many $`z'`$ per $`C'`$ because $`h`$ is fixed. The loss is at most $`D_0 N^{\eta+\epsilon+o(1)}`$, negligible in (3) by (1) and (2). This also discards equal columns.

## 2. Rational spacing

Now fix $`z,z'`$. For every surviving $`h`$ the rational number

```math
Y(h,z)-Y(h,z')
```

has a prescribed residue modulo $`MP`$. Modulo $`M`$ the residue is $`z-z'`$. Modulo $`P`$ it equals the difference in the reference row because of the choice in §1. Its absolute value is at most $`N^{o(1)}`$.

On $`G\le g<2G`$ its denominator in lowest terms is at most $`N^{2\alpha+o(1)}/G`$. Therefore distinct such values are separated by at least

```math
G^2 N^{\mu+U-4\alpha-o(1)}.
```

Each rational value occurs at most $`G N^{o(1)}`$ times. Indeed $`C/g`$ divides its reduced denominator by coprimality, as one sees on clearing the least common multiple of $`C,C'`$. Thus $`C/g`$ has subpower many choices, and for each $`g`$ this gives subpower many $`h`$ by the multiplicity bound on $`C`$ at $`z`$.

The number of surviving $`h`$ in the band is at most

```math
N^{o(1)}\left(G+N^{4\alpha-\mu-U}/G\right)
  \le N^{2\alpha-1-\epsilon+o(1)}.
```

Sum over logarithmically many dyadic bands and at most $`A_0^2`$ column pairs. The result contradicts (3) by the second inequality in (2).

For any larger fixed $`\mu`$ replace each cumulative exponent before addition in the table by its positive part. Keep the $`i\epsilon`$ additions. Then $`U\ge1+2\alpha-\mu+3\epsilon`$ still holds, and the record exponent, equal to the first plus the second plus twice the third cumulative exponent including additions, is nonincreasing with $`\mu`$. Thus (1) in the form $`S+16\eta+2\epsilon<1`$ persists, and the same proof works.
