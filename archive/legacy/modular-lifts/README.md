# Lifting short modular ratios to exact fractions

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

For two sets of $`N`$ units modulo any integer $`M\ge2`$, a graph of many ratios of height at most $`N`$ has a large subgraph of exact rational ratios once $`M\ge N^{2.714}`$. The result gives the same sharp proportions in boxes of fractions as for [ordinary rational ratios](../ratio-boxes/README.md). It extends the [elementary modular argument](../modular-boxes/README.md), which gives exponent $`3`$ for subpower multiplicities.

## 1. A rational lift on many edges

For a nonzero rational in lowest terms $`a/b`$ with $`b>0`$, its height is $`\max(|a|,b)`$. Call it a rational unit at $`M`$ if $`(ab,M)=1`$. Write

```math
\beta=\frac{8+c_7+c_8}{5}=2.7139795787\ldots
```

with the exact [determinant constants](determinant.md#1-setting-and-local-conclusion).

Take two sets $`Y,Z`$ of distinct units modulo $`M`$, each of size $`N^{1+o(1)}`$. Suppose at least $`N^{2-o(1)}`$ pairs $`(y,z)`$ have assigned rational units $`R(y,z)\equiv z/y\pmod M`$ of height at most $`N^{1+o(1)}`$. Let $`\xi>0`$ be fixed.

**Theorem 1.** If $`M\ge N^{\beta+\xi}`$, there are a common unit $`h`$ modulo $`M`$ and rational units $`Y_y,Z_z`$ of polynomial height on subsets of the two sides with

```math
Y_y\equiv y/h,\qquad Z_z\equiv z/h\pmod M,\qquad
\boxed{R(y,z)=Z_z/Y_y\ \text{over }\mathbb Q}
```

on at least $`N^{2-o(1)}`$ of the assigned pairs.

The [general statement](descent.md#1-statement-and-strategy) allows different side sizes and different numerator and denominator bounds. It is used for arbitrary multiplicities below.

## 2. Boxes of fractions

For units $`x,y`$ let $`H_M(x,y)`$ be the least height of a rational unit lifting $`x/y`$. A box of area $`AB`$ is

```math
Q_M(h;A,B)=
  \{h a b^{-1}\bmod M:0<|a|\le A,\quad 1\le b\le B,\quad (ab,M)=1\}
```

for a unit $`h`$ and positive integers $`A,B`$. Take a list of at most $`N`$ units with multiplicities at most $`N^{\rho+o(1)}`$, $`0\le\rho\le1`$. Count ordered pairs of labels, including repetitions.

**Theorem 2.** Fix $`\theta\ge0`$. If

```math
M\ge N^{\beta\theta+(4-\beta)(\theta+\rho-1)_++\xi},
```

then the following are equivalent.

* At least $`N^{2-o(1)}`$ pairs have height at most $`N^{\theta+o(1)}`$.
* One box of area at most $`N^{\theta+o(1)}`$ contains $`N^{1-o(1)}`$ labels.

At $`\theta=1`$ the exponent before the margin is $`\beta+(4-\beta)\rho`$. Thus for every fixed $`\rho<1`$ it improves the [elementary threshold](../modular-boxes/README.md#1-unit-residues) $`3+\rho`$. Both conditions are impossible when $`\theta<1-\rho`$.

**Theorem 3.** Suppose $`\rho=0`$ and $`M\ge N^{\beta+\xi}`$. If at least $`(\delta-o(1))N^2`$ pairs have height at most $`N^{1+o(1)}`$ for fixed $`0<\delta\le1`$, one box of area at most $`N^{1+o(1)}`$ contains at least $`(\Lambda(\delta)-o(1))N`$ labels, where

```math
j=\lfloor1/\delta\rfloor,\qquad
\Lambda(\delta)=\frac{j+\sqrt{j((j+1)\delta-1)}}{j(j+1)}.
```

The coefficient is sharp. For example $`\delta=5/8`$ gives $`\Lambda(\delta)=3/4`$.

There is also a [version for arbitrary multiplicities](boxes.md#4-arbitrary-multiplicities-at-the-effective-size). For a nonempty list let $`n_x`$ be the multiplicity at each residue and put $`R=N^2/\sum_x n_x^2`$. If $`R\to\infty`$, the sharp coefficient holds at height and area $`R^{1+o(1)}`$ whenever $`M\ge R^{\beta+\xi}`$. The pair and label proportions still refer to $`N^2`$ and $`N`$, respectively.

## 3. Consequence for almost covers

For an integer $`g\ge1`$ the [alternative for Lonely Runner almost covers](../modular-boxes/README.md#2-a-consequence-for-almost-covers) compares the additive order $`d_v=g/\gcd(g,v)`$ of an outside speed with its residue multiplicity $`r_v`$. Under the same hypotheses, the whole alternative holds with the former cutoff $`N^{3+\xi}r_v`$ replaced throughout by

```math
\boxed{N^{\beta+\xi}r_v^{4-\beta}.}
```

In particular, for prime $`g>N^{\beta+\xi}`$ with subpower multiplicities, if the exact multiples leave a fixed positive measure uncovered then a positive fraction of the speeds lies in one box modulo $`g`$ under the assumptions of that alternative. See [the order comparison](boxes.md#5-arbitrary-additive-orders). The conclusions are structural and do not establish the Lonely Runner conjecture.

## 4. Proof and finite checks

1. [The modular determinant](determinant.md) adapts the [gradient method](../branches/README.md) to slopes with unequal numerator and denominator bounds at a composite modulus. A dense graph allows arbitrarily many fixed row positions. This lets us impose the algebraic equations on all positions together.
2. [Projective records and descent](descent.md) group columns by their ratios at auxiliary primes. Comparing two columns in a group forces large common factors in the numerators and denominators. Removing these factors from the comparison gives a smaller graph of ratios whose rational lifts extend back to many original edges.
3. [The box arguments](boxes.md) use the rational representatives in the ordinary two-anchor count. Rectangular determinant spacing bounds contributions of nonminimal lifts when enlarging a box. The final argument handles nonunit multipliers by passing to the additive order of a common product.

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_lifting.py
```

[The finite checks](check_lifting.py) cover 220 stage schedules, 6,561 order comparisons, 840 integer determinants of perturbation coefficients, 540 edges in column descent and recovery, and 5,224 rectangular residue groups. They illustrate the asymptotic proofs and check the arithmetic.
