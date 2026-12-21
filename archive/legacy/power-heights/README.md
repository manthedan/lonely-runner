# An additive consequence of short relations on three lists

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We study the [shorter relations](../critical-triples/README.md#1-statement) that can obstruct a single almost covering grid. At certain exponents they force sets of small additive growth in all three positions simultaneously. We allow the third speed to be much smaller than the other two.

## 1. Statement

Write $`[a]=\lim\log_N|a|`$ for a uniform limiting exponent. Use three lists of at most $`N`$ distinct positive integers apiece, bounded by a fixed power of $`N`$. They may overlap. Consider triples of labels $`v=(x_1,x_2,x_3)`$, one from each list, equipped with primitive integer relations

```math
a_1 x_1+a_2 x_2+a_3 x_3=0,\qquad a_1 a_2 a_3\ne0.
```

Put $`G=\gcd(x_1,x_2,x_3)`$, $`D=\max x_i/G`$. Assume

```math
\begin{gathered}
[D]=\mu,\quad [a_i]=\alpha>0,\qquad
1+2\alpha\le\mu\le2,\qquad \mu+6\alpha<3,\\
\gcd(x_i,x_j)\le G N^{o(1)}\quad(i\ne j),\qquad
\max_i x_i\le N^{o(1)}\cdot\text{second largest }x_i.
\end{gathered} \tag{1}
```

We refer to an equation on a triple as a record. Fix the sign by $`a_1>0`$. Every record has a nonnegative weight $`w`$. The only estimates assumed on these weights are the opposite divisor bounds

```math
\sum_{x_i,a:\ d\mid a_i} w\le N^{o(1)}/d \tag{2}
```

for every fixed pair of labels in the other two positions and every integer $`d\ge1`$. The losses are uniform. Call a family large if its weight is $`N^{2-o(1)}`$.

**Theorem 1.** For every large family there is, on a subsequence, a large restriction with a fixed common divisor $`G`$ at each $`N`$, on which the participating labels in each of the three positions form a set $`A`$ with

```math
|A|=N^{1-o(1)},\qquad |A-A|\le N^{1+o(1)}. \tag{3}
```

We may require $`\gcd(a_i,a_j)=N^{o(1)}`$ on all retained records, and $`\gcd(x_i,x_j)=G N^{o(1)}`$ across any two different retained lists. These assertions use the common division only on the labels.

In particular a large family is impossible when even one list has additive energy at most $`N^{3-\xi}`$ for some fixed $`\xi>0`$. Indeed (3) implies energy at least $`|A|^4/|A-A|`$ on the participating labels. The proof also gives a [modular formulation](reduction.md#3-the-modulus).

In the [two ranges theorem](../critical-triples/README.md#1-statement), divide out its common integer step first. The divisor estimates (2) are then valid since the omitted factors $`u_i`$ in that statement are subpower at each fixed pair. One can sum over divisors of the pair gcd of subpower size, weakening the required divisibility by each of those divisors in turn. Thus Theorem 1 applies to every large restriction satisfying the exponent conditions of (1). We use only the integer relations and the estimates (2), independently of the scores realizing them.

## 2. Proof guide

Use $`\lesssim,\gtrsim,\asymp_*`$ to allow subpower losses in the indicated bounds, always uniform. Pass to subsequences with limiting exponents whenever necessary.

1. [Reduction](reduction.md) gives a subfamily where all pairs taken across positions have small gcd after common division, even if the pair is absent from the records. It reduces the proof to an upper bound assuming a power saving in one additive energy.
2. [Rational centers](centers.md) removes highly populated grids using the equations. The relevant determinant uses the real sizes as well as the moduli.
3. [Fourier estimates](fourier.md) gives the remaining analytic reduction. The residual bound uses [the projection test](projection.md) and [multiplier paths](paths.md).
4. [Checks](checks.md) lists finite tests.

This leaves the general single-grid question and the exact Lonely Runner problem open.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
