# The common divisor of three displacements

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

When three distinct centers give simultaneous hits, their three pair displacements can have a large common divisor. For triples with one speed in a progression we bound that divisor, up to a fixed power of the gcd of the other two speeds. The scale in the logarithm is $`\sqrt{\log N\log\log N}`$. This gives a restriction even when speeds exceed $`N`$ by a subpower factor.

## 1. Statement

Use the [three lists and scoring rules](../slope-path/README.md#1-statements). Each list has $`O(N)`$ distinct positive integers of polynomial size. Denote the positions by $`x,y,z`$. One list has additive energy $`o(N^3)`$. For a fixed $`d`$, the third list has representations $`z=f(j_z)`$ by a single integral linear function of integral rows of length $`d`$, all square minors of the matrix of rows being $`O(N)`$. This includes lists in a generalized arithmetic progression of bounded rank and volume $`O(N)`$.

At uniform time modulo one, use a common real lift for hits $`|xt-n_x|\le K_0/N`$ and likewise at the other positions. Give each ordered triple a measurable nonnegative periodic score supported on three hits at distinct centers modulo one. At each time the sum of scores over completions of any pair of labels is bounded by $`K_0`$. Here $`K_0>0`$ is fixed.

On a contributing triple put

```math
(a,b,c)=\frac{(x,y,z)\times(n_x,n_y,n_z)}{t_0},
  \qquad t_0=\gcd\big((x,y,z)\times(n_x,n_y,n_z)\big)>0.
```

Thus $`a,b,c`$ are the primitive coefficients and $`t_0`$ is the common divisor in question. Suppose

```math
M/C_0\le x,y\le C_0 M,\qquad z\le C_0 M
```

on the participating triples for some fixed $`C_0\ge1`$. Write $`G=(x,y)`$.

**Theorem.** Put $`L=\log N`$, $`J=\sqrt{L\log L}`$ and $`C_d=100(d+1)`$. Then

```math
\lim_{A\to\infty}\limsup_{N\to\infty}
\mathbb E\sum_{\text{triples}}\mathrm{score}\,
1_{\{\log t_0>C_d\log G+A J\}}=0. \tag{1}
```

In particular, when $`G`$ is at most a fixed power of $`\log N`$, then $`\log t_0=O_\epsilon(J)`$ outside any prescribed positive score allowance $`\epsilon`$. No hypothesis on the exponent of $`M`$ within polynomial size is needed.

For example, take $`M=N\exp((\log N)^{2/3})`$ and $`G\le(\log N)^{10}`$. Outside vanishing total score all three absolute primitive coefficients have logarithm $`(1+o(1))(\log N)^{2/3}`$. Indeed every displacement is $`O(M/N)`$, and for any sequence $`r_N\downarrow0`$ the part where any absolute displacement is below $`r_N M/N`$ costs $`O(r_N)`$ by [counting nonzero pair displacements](../xi/test.md#1-uniform-upper-bound) with the completion cap. The same argument applies when $`J=o(\log(M/N))`$ and $`\log G=o(\log(M/N))`$.

## 2. Organizing the proof

Use the [weighted determinant](sieve.md) of degree $`\lceil\sqrt{L/\log L}\rceil`$. The common integer in the second alternative has at most $`O(L^3)`$ prime factors, with repetition. This suffices for counting the relevant divisors.

Suppose (1) fails. On a subsequence with positive limiting total score we can require

```math
\log t_0>C_d\log G+A_N J,\qquad A_N\to\infty.
```

Put $`X=M/N`$ and $`h=\max(|a|,|b|,|c|)`$. Thus $`h\ll X/t_0`$. In particular

```math
\log\left(\frac{\min(x,y)}{N G}\right)
  \ge \log h+(C_d-1)\log G+A_N J-O(1). \tag{2}
```

By the pair displacement estimate just used we can assume $`|c|\gg h`$, at the cost of an arbitrarily small fixed amount of score.

Use scores separately for each primitive relation, with the sign from the displayed cross product. Divide all weights $`N^2\mathbb E\,\mathrm{score}`$ by one sufficiently large fixed constant, denoting the results by $`w`$. Partition each list first into boundedly many lists of size at most $`N`$, retaining a positive contribution. All pair loads are at most one and $`w\le1/h`$. Write

```math
u_x=\frac{(y,z)}{(x,y,z)},\qquad C_x=|a|/u_x
```

and likewise in the other positions. At fixed labels in the other two positions the weight with $`m\mid C_x`$ is at most $`1/m`$ for every positive integer $`m`$. At a fixed slope $`b/c`$ this also holds with $`C_x`$ replaced by $`|a|`$. These follow from [primitive congruences](../xi/test.md#2-a-fixed-slope-and-the-vector-bound), using the speeds themselves as the scalar vectors. Splitting by primitive relation is harmless since every necessary congruence there holds for all the retained hits and the pointwise cap applies to their sum.

We treat the smallest heights in §3. What remains has $`\log h>\tfrac12 L^{1/2000}`$. Separate the following two ranges, keeping one of positive total weight after division by $`N^2`$.

* If $`h>G^2`$, use [the direct determinant](direct.md) with index $`C_z`$ at a fixed $`x,y`$. The ratio $`u_z`$ goes into the row multiplier, costing at most $`G`$.
* If $`h\le G^2`$, the second term on the right of (2) is large enough to use [the determinant on three edges](paths.md). The index is now the normalized middle coefficient in a path. The other multipliers can be included in the individual rows. This leads to a contradiction by the conditional entropy bound of [Three edges](../slope-path/entropy.md).

When selecting a band use $`S/2\le\log h\le S`$ with $`S`$ a power of two and weight at least $`N^2(\log S)^{-2}`$, by summability of the thresholds on the tail. Put $`H=e^S`$. We use that $`\log N=O(S^{2000})`$ throughout.

## 3. The smallest heights

At $`h\le\exp(\tfrac12 L^{1/2000})`$ the primitive relation is unique up to sign at each triple. Indeed the cross product of two independent relations would give an integral multiple of the primitive speed vector, whose height is at least $`\min(x,y)/G`$. Also every pair has ratio height at least $`N\exp(J)`$ eventually. This follows from (2) and $`H(x,y)\le 2h H(x,z)`$ and its counterpart with $`y,z`$, where $`H(v,w)=\max(v,w)/(v,w)`$.

Any fixed height costs negligible weight by [mixed energy](../xi/marked.md#2-two-kinds-of-labels), so we can suppose the least height tends to infinity. We use [Small relations](../rescaled-triples/README.md#1-statement) with the weaker ratio height $`N\exp(J)`$ above. To fit its size and radius conventions use $`N'=\lfloor N/(1+K_0)\rfloor`$, partition the lists into boundedly many lists of length at most $`N'`$ and reduce all weights by a fixed constant if needed. The factor $`1/2`$ allows its cutoff on $`h`$. There are two places its proof uses the polynomial separation above $`N'`$.

1. In [the residue bound](../rescaled-triples/congruences.md#1-residues-of-the-numerators), the error for modulus $`q`$ becomes $`O(q e^{-J})`$. All moduli and all inclusion-exclusion costs there are bounded by $`\exp(O(L^{2/2000}))`$, including the prime-power truncation costs, so the same conclusions follow.
2. In [the nonzero minor argument](../rescaled-triples/factors.md#1-prime-supports), proportional vectors give reduced height at most $`N\exp(O(L^{30/2000}))`$. Indeed the first coordinates cost at most $`(N'/m)\exp(T^{30})`$ there, their individual numerator and denominator factors cost at most $`m\exp(O(T^{14}))`$ together on either side, and $`T\ll L^{1/2000}`$ by [the scale choice](../rescaled-triples/classes.md#2-finding-the-scale). This contradicts the required ratio height.

The other arguments only use the resulting congruences and nonzero minors, with the same size and height cutoff as there. This disposes of the stated smallest heights.

## 4. Finite checks

Run the [arithmetic checks](check_precision.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_precision.py
```

The script compares 2,187 weighted subspace selections, including 52,367 strict inequalities at smaller rank. It checks both divisors of 216 determinants with repeated indices and rational functions of the rows, and both descent identities on 322,512 paths including 59,862 with a nontrivial split of the middle coefficient. The asymptotic estimates are proved above.

OpenAI Codex and collaborating AI agents developed this argument and its checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
