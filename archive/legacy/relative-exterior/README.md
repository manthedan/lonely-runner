# Triple estimates when the height excess grows slowly

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give two estimates for lists with at most $`O(N)`$ distinct positive integer labels per position. In the first, the labels have size up to $`NP^C`$, where $`P\to\infty`$ may grow arbitrarily slowly. Pair-capped triples of hits satisfy a product bound after removing short primitive equations, except when the labels can occupy a common plane or have related grids. The second is an equation count at multiplier scale a little below the height of the labels divided by $`N`$. The two estimates make no additive energy or covering assumption.

We work with $`\log N/\log P\to\infty`$ and call a loss $`P^{o(1)}`$ subpower, always uniformly on each family. The earlier [near-linear-grid](../near-linear-grid/README.md), [near-linear-pairs](../near-linear-pairs/README.md) and [single-grid](../single-grid/README.md) estimates address a different scale, where the multiplier size is at least a fixed positive power of $`N`$. Here the separation of rational arcs simplifies the proof. No prime windows occur in the estimates below. In exchange we need uniform control of frequencies, divisor expansions and level selections without any polynomial upper bound on $`N`$ in terms of $`P`$.

## 1. Allowed configurations

A centered box of rank $`r`$ at most two is

```math
\left\{\sum_{i=1}^r u_i x_i: x_i\in\mathbb Z,\ |x_i|\le M_i\right\}
  \quad\text{of volume}\quad \prod_{i=1}^r(2M_i+1)
```

with integer steps and nonnegative integral bounds. Properness is not required. When speaking of a rational enlargement of a rank-two box, take positive lengths and allow $`x\in\mathbb Q^2`$ with common denominator and norm $`\|x\|_M=\max_i|x_i|/M_i`$ both subpower. Denominators may depend on the point.

Two boxes $`(u,M),(u',M')`$ are compatible at distortion $`D`$ if some rational invertible matrix $`A`$ gives $`u'=uA`$,
$`\|Ax\|_M\le D\|x\|_{M'}`$ and $`\|A^{-1}x\|_{M'}\le D\|x\|_M`$, with a common denominator at most $`D`$ for the entries of $`A`$ and likewise for $`A^{-1}`$.

Fix positive constants $`\kappa,\rho,\epsilon<.01`$. A role is **ordinary** if no grid $`a[1,NP^\kappa]`$ contains $`NP^{-\kappa}`$ or more of its labels. A **grid role** is contained in $`a[1,NP^{o(1)}]`$ with one positive integer step $`a`$. All such intervals of indices use integers. In a product with three roles choose one of the following configurations.

1. All roles are ordinary. In at least one role no centered box of rank at most two and volume $`\le NP^\epsilon`$ contains $`NP^{-\epsilon}`$ or more labels.
2. All roles are ordinary. Two of them are in the respective rational enlargements of assigned rank-two boxes of volume $`\le NP^{o(1)}`$ which fail compatibility at distortion $`P^\rho`$.
3. There is at least one grid role and each remaining role is ordinary. Any two grid steps $`a,b`$ have reduced height $`\max(a,b)/(a,b)\ge P^\rho`$, with parentheses denoting gcd. In the presence of an ordinary role require that for some one grid step $`a`$ and some one ordinary role $`W`$,

```math
\sup_{x\in\mathbb Z}|W\cap(x+a[-NP^\rho,NP^\rho])|\le NP^{-\rho}. \tag{1}
```

4. One role is a grid of step $`a`$. The other two are ordinary and lie in translates $`x_i+a[-NP^{o(1)},NP^{o(1)}]`$, $`i=1,2`$, each $`x_i`$ a label of its role. There is no equality

```math
b_1 x_1+b_2 x_2+b_3a=0,\qquad
1\le |b_i|\le P^\rho\ (i=1,2),\quad |b_3|\le NP^\rho
\tag{2}
```

for integers $`b_1,b_2,b_3`$.

A role of size $`<NP^{-\kappa}`$ counts as ordinary even without any restriction on its support.

## 2. Exterior score estimate

Fix $`C>1`$, $`\lambda,\delta>0`$. Use at most $`P^{o(1)}`$ Cartesian products $`U=V_1\times V_2\times V_3`$, each in one of §1's configurations with labels $`\le NP^C`$. Assume

```math
\sum_U |U|=O(N^3).
```

Products may use their own coordinates, masks, scores and intervals. All role sizes are $`O(N)`$.

Take a uniform time $`t\in[0,1)`$ in each product. A hit at label $`v`$ requires $`N(vt-m_v)\in I_v`$ for an integer numerator $`m_v`$, with $`I_v`$ an interval in a fixed compact set. Its center is $`m_v/v`$. The mark at that numerator is $`p_v((m_v,v))\in[0,1]`$, nonincreasing under divisibility on divisors of $`v`$. The data may depend on the role. Write $`\alpha_v`$ for the mean mark over $`m_v\bmod v`$.

Each ordered triple receives a nonnegative measurable score at most the product of its marks, supported on hits at three distinct centers. At fixed time in a product the sum of scores through a given pair in two positions is bounded by a fixed constant. On the support require

* $`\max(v_i,v_j)/(v_i,v_j)>NP^\lambda`$ at every pair of positions;
* no primitive nonzero integer vector $`\mathbf b`$ of maximum absolute coordinate at most $`P^\delta`$ satisfies $`\mathbf b\cdot\mathbf v=\mathbf b\cdot\mathbf m=0`$.

**Theorem 1.** The sum of expected scores over all products is at most

```math
\sum_U\prod_{i=1}^3\left(\frac1N\sum_{v\in V_i}|I_v|\alpha_v\right)+o(1).
\tag{3}
```

The score may be randomized with additional data, provided the bounds hold pointwise.

For instance the winning mask for competition with arbitrary other speeds is allowed. A fixed common dilation of time within one product can be removed before applying the result when its marks and scores admit the stated formulation. If several lifts of a common angle introduce correlations between the marks, bounding those correlations is a separate step.

At fixed data one can relax the subpower hypotheses in §1 and on the number of products to sufficiently small fixed positive powers of $`P`$, allowing an arbitrary prescribed positive additional error in (3) for all sufficiently large scales. Indeed if this failed one could take a diagonal sequence with those exponents decreasing to zero, $`\log N/\log P`$ increasing to infinity, and error bounded below. The same applies to a subpower common bound on the reduced heights of the finitely many steps used to describe a single grid and its translates in configuration 4, after changing the translates as in [the reduction](scores.md).

## 3. Shorter equations

Write $`X`$ for $`P`$ in this statement. Fix $`0<\tau_0<.001`$ and $`0<\tau<\kappa/10^4`$. Take one Cartesian product in configuration 1, 2 or 3 of §1 with $`P=X`$. Require

```math
V_i\subset(Nh_i/2,Nh_i],\qquad h_i=X^{1+\tau_0+o(1)}.
```

**Theorem 2.** For some $`c>0`$, the number of pairs $`(\mathbf v,\mathbf A)`$ with $`\mathbf v`$ in the product and $`\mathbf A\in\mathbb Z^3`$ satisfying

```math
(v_1,v_2,v_3)=1,\qquad
1\le |A_i|\le X,\quad (A_1,A_2,A_3)<X^{1-\tau},
  \qquad\sum_i v_i A_i=0
\tag{4}
```

is $`O(N^2 X^{1-c})`$. The saving is uniform for fixed parameters. One may let the excess exponents in the volume and length hypotheses and in $`h_i`$ be sufficiently small fixed constants, with the same conclusion after decreasing $`c`$.

For the shorter count an ordinary role requires $`h_i\ge1`$ as above. In a grid role we allow arbitrary step. Two large grid roles have steps $`a,b`$ of size $`X^{1+\tau_0+o(1)}`$ in any unsaved contribution, by the band and distinctness. Since $`(v_i,v_j)\mid A_k`$ for every solution in (4), their reduced height is automatically at least $`X^{\tau_0-o(1)}`$.

## 4. Proof guide

1. [Peaks](peaks.md) proves the simultaneous high-value estimate at the new scale, using more angular samples to obtain a rank-one inverse. [Rows](rows.md) gives the variants for rank two and alignment, including the compatibility conclusion from simultaneous angular witnesses.
2. [Masks](masks.md) truncates marks and separates gcd tests using only small prime factors and divisors. Throughout the analytic argument labels with too many small divisors are omitted as there.
3. [Local](local.md) and [Saturation](saturation.md) estimate the residual after removing central terms at rational arcs. They treat ordinary roles and scaled grid roles. [Trilinear](trilinear.md) applies them to the terms with at most one center, with the signed integration in [Translates](translates.md) for configuration 4.
4. [Centers](centers.md) treats the remaining terms, evaluates the tensor formula and proves Theorem 2. [Scores](scores.md) reduces the marked score to these estimates and sums the tensor formula to prove Theorem 1.

The proofs use the linked estimates at earlier stages in this repository. In particular [spectral rows](../spectral-rows/README.md), [the smooth operators](../speed-energy/operators.md), [the projector](../speed-energy/projection.md) and [ordinary rows](../filtered-winners/ordinary-rows.md) provide ingredients of the local estimates, with the changes of scale described here. No covering conclusion is used.

## 5. Finite checks

Run the [checker](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The tests cover 154,968 majorant evaluations, 195,112 mask changes in the determinant identity, 552,960 filter comparisons, 744,630 central arithmetic checks and 574,938 exponent comparisons in the weighted square. These checks concern finite examples of the identities and inequalities used in the proof.
