# A marked triple bound at high pair heights

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We remove the progression exclusions from [Exterior Scores](../exterior-scores/README.md#1-the-estimate). The new input is a bound for three lists in a common rational plane. It works at arbitrary polynomial heights by [Plane Normals](../plane-normals/README.md#2-nonzero-levels-and-marks) and the torus comparison in [Planar Moments](../planar-moments/torus.md).

## 1. Result

As $`N\to\infty`$ take three lists $`V_i`$ of $`O(N)`$ distinct positive integers apiece. At least one list has additive energy $`o(N^3)`$, counting ordered solutions to $`v_1+v_2=v_3+v_4`$ within the list. At uniform time $`t\bmod 1`$ a hit in position $`i`$ is

```math
N(vt-n)\in I_{i,v}\subset[-R,R]
```

for $`v\in V_i`$, integral $`n`$ on the same lift of time, a fixed $`R`$ and a label-dependent interval $`I_{i,v}`$. Use marks $`p_{i,v}((v,n))\in[0,1]`$ depending on the gcd and nonincreasing under divisibility. Set

```math
m_{i,v}=\frac{|I_{i,v}|}{N}\mathbb E_{n\bmod v}p_{i,v}((v,n)).
```

Use nonnegative measurable periodic scores on ordered triples of hits, bounded by the product of marks. On positive scores the centers $`n_i/v_i`$ must be distinct modulo one and each pair must have

```math
H(v_i,v_j)=\frac{\max(v_i,v_j)}{(v_i,v_j)}
  >N^{1+\epsilon} \tag{1}
```

for some fixed $`\epsilon>0`$. For every choice of two positions and labels in them assume a fixed pointwise bound on the total score over completions. Assume also that the total score is uniformly integrable.

**Theorem 1.** Fix $`0<\alpha_0<\alpha`$, with $`4/11<\alpha<.37`$ as in [Active Lifts](../active-lifts/README.md#1-results). Suppose all speeds are at most $`N^{1+\alpha_0}`$. Take any family of $`N^{o(1)}`$ pairwise disjoint products $`X_1\times X_2\times X_3`$, $`X_i\subseteq V_i`$. Then

```math
\mathbb E\!\sum_{\mathrm{products}}\sum_{v_i\in X_i}\!
\operatorname{score}(v_1,v_2,v_3;t)
  \le\sum_{\mathrm{products}}\prod_{i=1}^3
  \left(\sum_{v\in X_i}m_{i,v}\right)+o(1). \tag{2}
```

A missing hit contributes zero.

**Proposition 2.** The estimate (2) also holds with speeds at most $`N^C`$ for any fixed $`C`$, even allowing arbitrary gcd marks, if there is one representation

```math
v=c(A x_v+B y_v),\qquad
(x_v,y_v)\in\mathbb Q^2,\qquad
|x_v|\le I,\quad |y_v|\le J,
```

across the three lists. Here $`c`$ is positive rational, $`A,B`$ are coprime positive integers, the individual row denominators are $`N^{o(1)}`$, $`1\le I\le J`$, $`IJ=N^{1+o(1)}`$, and for fixed $`\rho>0`$

```math
N^\rho\le \max(AI,BJ)/N\le N^C. \tag{3}
```

Uniform integrability holds, for example, if two positions require winners in a common election on $`O(N)`$ labels. Use the pointwise cap at that pair and [uniform integrability of the square](../cluster-pairs/README.md#1-the-theorems) for enclosing windows. The conclusion is an upper bound and allows the score to select part of the period on each triple.

Condition (3) in Proposition 2 entails no additional restriction if there is a positive score, allowing an increase of $`C`$. Indeed a pair on a rational line through zero has height $`\le N^{1+o(1)}`$ by the coordinate and denominator bounds. Two independent rows and their polynomial speeds determine the ratio $`A/B`$ with polynomial numerator and denominator. And clearing the two row denominators puts the two labels on a common dilation of integers of size at most $`N^{o(1)}\max(AI,BJ)`$. Hence (1) gives (3) with $`\rho=\epsilon/2`$. Signs in the common row form can always be made positive by coordinate reflections, since a zero coefficient would already preclude (1).

## 2. Proof and checks

* [One plane](plane.md) proves Proposition 2. The mark calculation keeps enough numerators per label to apply Plane Normals on the entire plane before the denominator splits.
* [Splitting the lists](parts.md) proves Theorem 1. We assign only one position at a time. Large parts use Proposition 2 on their common plane. When the assigned parts are small the pair cap controls all contributions in the matching planes together.

Run the [finite checker](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The checker enumerates 1,344 center incidences, 4,800 rational changes of time, 496 linear maps on matching index sets and nine sample partitions with 61,731 label triples. These are finite checks of the reductions. The asymptotic estimates rely on the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
