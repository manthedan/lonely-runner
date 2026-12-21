# Single-grid concentration and triangles above pair exponent $`11/8`$

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

For a list $`V`$ of at most $`N`$ distinct positive integers write

```math
p_N(U)=\Pr_{t\bmod1}(\|vt\|>1/N\text{ for all }v\in U),\qquad
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)}.
```

Time is uniform and $`\|\cdot\|`$ denotes distance to the nearest integer. Keep $`N`$ unchanged for sublists. Use $`g[L]=\{gj:1\le j\le L\}`$ with positive integer step and indices.

## 1. Single-grid theorem

**Theorem 1.** There are absolute $`c>0`$, $`C<\infty`$ and

```math
11/8<a<b<2.702
```

with the following property for all sufficiently large $`N`$, at arbitrary speed heights. If $`p_N(V)<c`$ and fewer than $`c N^3`$ unordered triangles of distinct speeds in $`V`$ have all three pair heights in $`[N^a,N^b]`$, then

```math
\max_g|V\cap g[CN]|>.51 N. \tag{1}
```

In particular if $`p_N(V)\to0`$ and the triangle count is $`o(N^3)`$, then for **every** prescribed $`L_N\to\infty`$,

```math
\min_g p_N(V\cap g[N L_N])\to0. \tag{2}
```

One may also impose a common-scale restriction on the counted triangles. For any fixed $`\theta>0`$ it suffices to bound their count in each interval of the form $`[R,RN^\theta]\cap[N^a,N^b]`$, with constants allowed to depend on $`\theta`$.

For example, (2) holds if $`o(N^3)`$ triangles have all three pair heights above $`N^{11/8+o(1)}`$, with either sign of the vanishing exponent. This includes lists of maximum speed $`N^{11/8+o(1)}`$ after division by their gcd, and unions of two such lists normalized separately. In the latter case two vertices of every triangle come from a common list.

The argument improves the lower endpoint of the [necessary triangle configuration](../middle-band/README.md#1-a-necessary-configuration). The positive margin above $`11/8`$ here is nonexplicit. We first prove an estimate at a limiting exponent, then use a contradiction with vanishing tolerances to obtain (1). This leaves open the case in which the indicated triangles occur in positive density.

## 2. Scores on triples

Use the setting of [Plane Scores](../plane-scores/README.md#1-result) with polynomial absolute heights. More precisely each of three lists $`V_i`$ consists of $`O(N)`$ distinct positive integers $`\le N^{C_0}`$ with fixed $`C_0`$. At least one list has additive energy $`o(N^3)`$, counting ordered solutions of $`v_1+v_2=v_3+v_4`$ in that list.

A hit of $`v\in V_i`$ uses an integer $`n`$ such that

```math
N(vt-n)\in I_{i,v}\subset[-R,R]
```

for fixed $`R`$ and intervals $`I_{i,v}`$. Marks $`p_{i,v}((v,n))`$ lie in $`[0,1]`$ and are nonincreasing in the divisibility order on the gcd. Write

```math
m_{i,v}=\frac{|I_{i,v}|}N\mathbb E_{n\bmod v}p_{i,v}((v,n)).
```

A nonnegative measurable periodic score on triples of hits is bounded by the product of their marks and vanishes if any hit is missing.

Positive scores require distinct rational centers modulo one and

```math
H(v_i,v_j)>N^{1+\epsilon}\qquad(i\ne j) \tag{3}
```

for some fixed $`\epsilon>0`$. Assume a fixed pointwise cap on the sum of scores over completions of any pair of labels in any two positions. Assume also that the total score is uniformly integrable.

**Theorem 2.** For any union $`\mathcal U`$ of $`N^{o(1)}`$ pairwise disjoint Cartesian products of sublists, suppose the scored triples there satisfy

```math
D(\mathbf v)=\frac{\max_i v_i}{(v_1,v_2,v_3)}
  \le N^{11/8+o(1)}.
```

Then

```math
\mathbb E_t\sum_{\mathbf v\in\mathcal U}\operatorname{score}(\mathbf v;t)
  \le\sum_{\mathbf v\in\mathcal U}\prod_i m_{i,v_i}+o(1). \tag{4}
```

We also give an estimate charging just the label triples in certain blocks with fixed pair gcds. This refinement is used in Theorem 1.

## 3. Guide

* [Blocks and normal vectors](blocks.md) isolates the endpoint in the score estimate.
* [Prime products](weights.md) averages over divisors of the displacement at a single pair. A second-moment estimate uses the pair cap before the angular calculation.
* [Harmonic comparison](comparison.md) applies [Marked Harmonics](../marked-harmonics/README.md) with two coprimality tests. A surviving density factor in $`[0,1]`$ is independent of the numerator divisibility expansion.
* [Partitions](planes.md) proves Theorem 2.
* [The triangle obstruction](obstruction.md) proves Theorem 1.
* [Finite checks](checks.md) verify arithmetic steps on small instances.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
