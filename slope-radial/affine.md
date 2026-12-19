# Fourth moments with an affine shift

[Main results and proof index](README.md)

This estimate allows a separate divisor condition on the second label. We use [the rational box estimate](../slope-palm/fourth.md#3-the-box-count) and its [energy argument](../slope-palm/unequal.md#2-the-stronger-divisibility-bound).

Let $`H\ge2`$, $`H\le D_1\le H^J`$ with $`J`$ fixed and let $`\mathcal T`$ consist of reduced fractions $`a/c`$ with $`0<|a|\le H`$, $`1\le c\le D_1`$. Let $`\mathcal X`$ be the integral box $`|x_i|\le M_i`$ in dimension $`d\ge2`$, with the first axis deleted, where $`M_1\ge\cdots\ge M_d\ge1`$ and $`M_1\ge H^{1/(2d)}`$. Write $`V=\prod_i M_i`$.

Fix an arbitrary real vector $`y`$ and $`B_1\ge1`$. For $`k\le D_1`$ and $`|r|\le B_1 k`$, $`k,r`$ integers with $`k>0`$, let $`N(k,r)`$ count

```math
t_i=a_i/c_i\in\mathcal T,\quad k\mid c_i,\quad x_i\in\mathcal X
  \quad(1\le i\le4),\qquad
\sum_i t_i x_i=(r/k)y.
```

With $`\eta=1/(2048d)`$ we claim

```math
\sum_k\frac1k\sum_{|r|\le B_1 k} N(k,r)
  \ll_{d,J} B_1 V^3 H^{2-\eta} D_1^2. \tag{1}
```

## 1. Scalar equations

For each fixed integral row $`z`$ with four nonzero entries and fixed real $`b`$ consider

```math
\sum_i z_i t_i=(r/k)b,\qquad k\mid c_i.
```

For fixed $`k,r`$ multiply the fractions by $`k`$, giving denominators at most $`D_1/k`$. The number of solutions is

```math
\ll H^{2+o(1)}(D_1/k)(H+D_1/k).
```

Indeed Hölder after clearing denominators bounds it by the ordinary additive energy of the scaled list, since all four multipliers are nonzero. This applies also at a prescribed nonzero sum by inserting its character or taking zero solutions if it lies outside the additive group. The energy calculation in [the unequal estimate](../slope-palm/unequal.md#2-the-stronger-divisibility-bound) gives the displayed form even with the longer numerator range. In its notation, at denominator bound $`D_1/k`$ the cost per dyadic group is $`H^{2+o(1)} G D(D+H)`$ with $`GD\ll D_1/k`$. The zero sum costs at most $`O(H^2(D_1/k)^2)`$, and all divisor bounds and logarithmic losses are $`H^{o(1)}`$ since $`J`$ is fixed.

Thus the weighted sum of the counts over $`k,r`$ with weight $`1/k`$ is

```math
\ll B_1 H^{2+o(1)} D_1^2. \tag{2}
```

Also each fixed tuple $`t`$ has total weight at most $`B_1 H^{o(1)}`$, by $`k\mid c_1`$.

## 2. Counting coordinate columns

At fixed $`t,k,r`$ take the rank-three lattice

```math
\Gamma_t=\{z\in\mathbb Z^4:t\cdot z=0\},\qquad
\lambda_1\le\lambda_2\le\lambda_3
```

with its maximum-norm successive minima, all $`O(H D_1)`$ by three pair relations. Each coordinate column lies in a translate, so the count of $`x_i`$ is $`O_d(V^3/P)`$ with

```math
P=\prod_{j=1}^d\prod_{i=1}^3 \min(M_j,\lambda_i).
```

Indeed subtract one solution to put the others in a centered box of twice the radius.

Allow the scalar equations of §1 for $`b`$ equal to a combination of $`y_2,\ldots,y_d`$ with coefficients from $`0,\ldots,4`$, including zero. Write $`l`$ for the shortest length of a vector with all entries nonzero satisfying one of them. Then $`l\ll_d M_2`$ for contributing tuples, since columns after the first use every row position. Counting that finite grid of coefficients permits avoiding all four coordinate hyperplanes. The same argument on three homogeneous minima vectors gives $`l\ll\lambda_3`$.

There are $`\gg\prod_i\max(1,l/\lambda_i)`$ full vectors of norm $`O(l)`$ for the same scalar equation as the shortest one. Add minima vectors of lengths at most $`l`$ with integral coefficients from zero to $`\lceil 8l/\lambda_i\rceil`$ and count the fraction avoiding each coordinate hyperplane as in [the rational box proof](../slope-palm/fourth.md#2-relations-between-four-fractions). This translation preserves even the nonzero right hand side.

In a dyadic group of the four lengths $`l,\lambda_i`$, (2) summed over $`O(l^4)`$ vectors thus bounds the weighted number of contributing $`t,k,r`$ by

```math
B_1 H^{2+o(1)} D_1^2 l\prod_i\min(l,\lambda_i).
```

The product is covered by the $`M_2`$ factors of $`P`$ up to constants and $`l\ll_d\min(M_1,\lambda_3)`$.

Take $`\alpha=1/(256d)`$. When $`\lambda_2\ge H^\alpha`$ there is a further saving of $`H^\alpha`$ from $`\min(M_1,\lambda_2)`$. If $`\lambda_3<H^{10\alpha}`$, the three minima vectors have $`O(H^{120\alpha})`$ possible triples and determine $`t`$ up to overall scale, hence with $`O(H D_1)`$ choices per triple. Use the individual weight bound of §1.

In the remaining case $`\lambda_2<H^\alpha`$ and $`\lambda_3\ge H^{10\alpha}`$. If the first two minima vectors jointly use all four entries then $`l\ll H^\alpha`$ from their combinations, saving $`H^{9\alpha}`$ upon charging $`l`$. Otherwise the two vectors are supported on a common set of three entries, have $`O(H^{6\alpha})`$ choices and leave $`O(H^2 D_1^2)`$ choices of $`t`$. Use again the individual weight bound, together with $`P\ge H^{10\alpha}`$. Summing the logarithmically many groups proves (1).
