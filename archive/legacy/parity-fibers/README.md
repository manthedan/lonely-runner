# A three-dimensional limit at the exact Davenport threshold

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Our [asymptotic result](../parity-limit/) gives $`D(C_p^2\oplus C_{2p})=(4+o(1))p`$ along odd primes. The proposed exact value is $`4p-2`$. Here we prove two restrictions on any sequence of counterexamples to that value. The full upper bound remains open in this paper.

Suppose that, along primes $`p\to\infty`$, lists of $`4p-2`$ indexed terms in $`\mathbb F_p^3\oplus C_2`$ have no nonempty zero sum. Call the two components the projection and the mark.

## 1. Results

**Full dimension.** On a subsequence, after invertible linear changes of the field coordinates, all but $`o(p)`$ positions admit integer representatives of their projections with bounded average norm. The projection argument cannot terminate with only one or two bounded coordinates. The fixed vectors $`v_i`$ of positive limiting multiplicity $`\lambda_i`$ in units of $`p`$ span a rank-three lattice $`\Gamma`$, with

```math
\sum_i\lambda_i=4,\qquad \sum_i\lambda_i\|v_i\|<\infty.
```

The marks of the positive-mass types agree with one nonzero character $`\chi:\Gamma\to C_2`$. There is no finite nontrivial nonnegative dependence among the $`v_i`$. There are no finitely supported counts $`0\le t_i<\lambda_i`$, some positive, with

```math
\sum_i t_i v_i=\sum_{i:t_i>0} n_i v_i,
  \qquad n_i\in\mathbb Z,\qquad
\sum_{i:t_i>0}n_i\chi(v_i)=0.
```

**Collinearity.** Put $`Z=\sum_i[0,\lambda_i]v_i`$. In every translate $`z+\Gamma`$ the set

```math
Y_z=(z+\Gamma)\cap\operatorname{int} Z
```

is nonempty. Whenever $`\chi`$ vanishes on the differences in $`Y_z`$, the points in $`Y_z`$ are collinear. This applies to the ordinary lattice, where all interior points are odd. It also applies to every limiting translate needed to complete a subset of the exceptional positions in the proof.

The [line bound](../parity-planes/tools.md) gives limiting mass at most one on each line through zero. For some absolute $`\epsilon>0`$, the [plane and mark bounds](../parity-planes/) give mass at most $`3-\epsilon`$ on each linear plane and total even mass at most $`2-\epsilon`$. The [two frequent projections theorem](../two-stocks/) independently rules out two distinct vectors with $`\lambda_i=1`$.

## 2. Proof map

1. [Compactness at equality](compact.md). Carry the projection argument to the exact threshold. In the planar case, compressing the columns and estimating widths of sections leaves a specific family. We use adjustable subsets in the third coordinate to control all exceptional positions and finish by a Boolean degree contradiction.
2. [Collinearity in every monochromatic translate](parallel.md). A single noncollinear triple would force one common plane for differences, including matching boundary points. A normal to this plane gives an integer subset weight. We use a binomial coefficient in that weight and alternate separately for each exceptional subset.

The proofs use the earlier papers linked above, including their applications of [Gao, Geroldinger, Wang and Zeng, v5](https://arxiv.org/pdf/2611.24775v5).

## 3. Finite checks

Use standard Python 3.10 or later with assertions enabled from this directory.

```sh
python3 -IB check_compact.py
python3 -IB check_parallel.py
```

* The [planar checks](check_compact.py) cover 724,185 and 82,782 width cases, 84,930 correction targets and 32,767 multiplicity compositions for the disjoint switches.
* The [translated sections and subset sums check](check_parallel.py) tests 567 zonotopes on a grid of translates in thirds. The common-plane test includes 43,412 interior points and 30,896 matching boundary points. A signed subset-sum calculation tests cancellation on 99 lists with 480 choices of exceptional subset.

These are consistency checks. Neither proof depends on a finite search.
