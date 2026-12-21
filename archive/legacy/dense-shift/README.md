# A small auxiliary prime and the dense height exponent 2.7

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We lower the height bound for dense triples from [2.708](../dense-endpoint/README.md) to $`2.7`$. This gives the same exponent for balanced modular ratio lifting. For weighted triples of general coefficient sizes it gives a strict gain over [the five-prime bound](../three-omissions/README.md), without a numerical value for that gain.

The argument uses equations on seven slopes. Before applying a ten-position determinant, we spend five residues at a small auxiliary prime. The determinant can now force a shorter equation or prove the original seven equations linear in each variable. We need to keep track of exactly which equations were obtained before using the prime.

## 1. Weighted triples

Take [the weighted triple assumptions](../three-omissions/README.md#1-weighted-triples) on a family of ordered triples of distinct elements of a set of at most $`N`$ positive integers of polynomial size. In particular $`h`$ is the height of the chosen primitive integer relation, $`w`$ its weight, and $`D=\max(x,y,z)/\gcd(x,y,z)`$. Write $`\widehat b=2.704189443196209\ldots`$ for the five-prime exponent.

**Theorem 1.** On any subfamily of total weight at least $`N^{2-o(1)}`$ with uniform limits $`\log_N h\to\alpha`$ and $`\log_N D\to\mu`$,

```math
\alpha=1\quad\Longrightarrow\quad\mu<2.7.
```

For general coefficients there is an absolute $`\zeta>0`$ such that, for some $`\eta>0`$, eventually

```math
\sum_{D>N^{\widehat b-\zeta}}w\le N^{2-\eta}.
```

The [dense proof](triples.md) gives the first assertion. The second follows by [normalization and a diagonal choice](../dense-endpoint/triples.md#6-a-uniform-strict-improvement) using the five-prime estimate $`1-\alpha\le1.861(\widehat b-\mu)`$ near $`\widehat b`$. Indeed a failure for every $`\zeta`$ would give a diagonal family with $`\alpha=1`$ and $`\mu=\widehat b`$. The cited divisor selection and normalization put this family into a fixed polynomial height range, contradicting the first assertion.

Choose $`\zeta`$ sufficiently small so $`b'=\widehat b-\zeta/2>2.7`$. The [qualitative pair and moment applications](../three-omissions/applications.md#1-at-the-endpoint) hold with $`b'`$ in place of $`\widehat b`$. The polynomial-height coefficient deletion there requires a negligible central weight at $`D\ge N^{b'-o(1)}`$, now supplied by Theorem 1 with a power saving. The other comparisons retain $`b'>5/2`$. The mixed third moments use a strict margin $`\mu>b'`$, with the modular input supplied below.

## 2. Rational lifts

Let $`M\ge2`$ be any integer. Take two sets of distinct units $`y,z`$ modulo $`M`$, with sizes $`N^{u+o(1)},N^{v+o(1)}`$ respectively. On $`N^{u+v-o(1)}`$ pairs prescribe nonzero reduced rational units

```math
R(y,z)=a/b\equiv z/y\pmod M,\qquad
|a|\le N^{p_0+o(1)},\qquad 0<b\le N^{q_0+o(1)}.
```

Thus the numerator and denominator are both prime to $`M`$. Set $`B=p_0+q_0`$ and $`r=\min(B,u+v)/2`$. Write $`\mu=\lim\log_N M`$, allowing $`+\infty`$.

**Theorem 2.** Assume

```math
\mu\ge 2B-1.3r+\tfrac13(r-\min(u,v))_+,
```

requiring strict inequality when $`r=0`$. Then for a unit $`h`$ modulo $`M`$ there are rational units $`Y_y,Z_z`$ of polynomial height on subsets of the two lists, lifting $`y/h,z/h`$ respectively, with

```math
R(y,z)=Z_z/Y_y
```

as rational numbers on $`N^{u+v-o(1)}`$ prescribed pairs.

For $`u=v=1`$ and $`B=2`$ the threshold is exactly $`2.7`$. The [box and additive-order applications](modular.md#5-box-and-order-consequences) include the sharp single-box coefficient when $`M\ge N^{2.7+\xi}`$ and the label-specific cutoff $`N^{2.7+\xi}r_v^{1.3}`$ for multiplicity $`r_v`$. For general unequal lists one may still use the [five-prime lifting theorem](../three-omissions/modular.md) when its threshold is lower.

## 3. Exact checks

Use Python 3.10 or later with assertions enabled. The last command compiles [the integer loop](priority.cpp) with a C++17 compiler named `c++` in a temporary directory.

```sh
python3 -IB check_constants.py
python3 -IB check_simplex.py
python3 -IB check_slices.py
```

[Exact comparisons](check_constants.py) verify the thresholds and storage inequalities. The [simplex calculation](check_simplex.py) integrates a minimum of four affine functions on the [seven-slot section](slices.md). The [order calculations](check_slices.py) give the remaining section bounds, including the ten-slot argument using [ordered diameters](diameters.md). These checks supplement the asymptotic proofs.
