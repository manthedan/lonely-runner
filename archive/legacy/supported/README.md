# Supported selections with marks modulo three

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

In a lattice of rank three, give each column a positive real capacity and a mark modulo three. If the capacities sum to more than five, we can choose nonnegative real counts below the capacities, some positive, whose vector sum has an integer representation of mark zero using only the selected columns. We impose no upper bound on the total capacity on a line or plane.

## Statement

Let $`v_1,\ldots,v_n`$ be nonzero columns generating a lattice $`\Gamma`$ of rank $`1\le r\le3`$. Give them arbitrary marks $`c_i\in C_q=\mathbb Z/q\mathbb Z`$, where $`q\ge1`$, and positive real capacities $`\lambda_i`$. Set $`L=\sum_i\lambda_i`$ and write $`\lambda(U)`$ for the capacity on a set $`U`$. A *supported selection* consists of real counts $`0\le t_i<\lambda_i`$, some positive, and integers $`n_i`$ such that

```math
\sum_i t_i v_i=\sum_i n_i v_i,\qquad
t_i=0\ \Longrightarrow\ n_i=0.
```

The common vector may be zero. Let $`\mathcal A`$ be the set of all marks $`\sum_i n_i c_i`$ of supported selections. Negative integers are allowed.

**Theorem.** For $`m=1,2`$ at any order $`q`$, and for $`m=q=3`$,

```math
L>r+m-1\quad\Longrightarrow\quad
0\in\mathcal A\text{ or } |\mathcal A|\ge m. \tag{1}
```

In particular for marks modulo three, $`L>r+2`$ guarantees a supported selection of mark zero. Each threshold is sharp when $`m\le q`$. Take a basis, assign mark one to its last vector and zero to the others, and use capacities $`1,\ldots,1,m`$. All counts of a supported selection must be integral. Only last counts $`1,\ldots,m-1`$ occur, giving exactly $`m-1`$ nonzero marks.

The support condition matters. For example, in $`\mathbb Z^3`$ the point $`(1,1,0)`$ lies in the open segment sum on $`(1,0,0)`$ and $`(1,3,0)`$ with capacities one. Its coefficients are $`2/3,1/3`$. It has no integer representation on these two columns since its second coordinate is one. Adjoining $`(0,0,1)`$ and $`(0,1,1)`$ makes the generated lattice all of $`\mathbb Z^3`$, yet no real representation of this point with nonnegative counts can use either new column. The example illustrates the issue at a particular point. The theorem guarantees a suitable choice of point.

We use the [cyclic counting theorem and its supported corollary](../cyclic-colors/README.md), [saturation of differences](../three-colors/saturation.md), and [global selection at prime-power index](../three-colors/prime-power.md). By [strict covering](../lattice-trace/moments.md) an open sum $`\sum_i (0,\lambda_i)v_i`$ meets every translate of a lattice containing the columns when the capacity outside each proper subspace exceeds its codimension.

## Proof map

1. [Minimal failures and two marks](minimal.md). A selection of cost at most one permits induction on the number of marks. In a minimal failure at most three columns lie in any plane. This gives the midpoint condition needed to apply saturation in the two-mark case.
2. [Zeros on the boundary](projection.md). For order three, the prime-power theorem supplies a global zero. Projection forces it onto a facet where its class has nontrivial order a power of three modulo the lattice generated there. We obtain two rules for low-cost sites in that facet.
3. [Replacing a column by its third](facets.md). No column on any facet is divisible by three. Otherwise the replacement would have a smaller convex hull, hence a supported zero. Its possible coordinates contradict the two rules or give a zero by projection.
4. [A planar rectangle argument](rectangle.md). A box on three primitive directions with an extra lattice point also contains one at cost at most one. This rules out the remaining facet configurations and proves the theorem.

## Finite checks

Use standard Python 3.10 or later in this directory with assertions enabled.

```sh
python3 -IB check_boxes.py
python3 -IB check_supported.py
python3 -IB check_bounds.py
```

* [Direct enumeration](check_boxes.py) computes 11,216 global sites in 175 lists, including 2,335 sites without a supported integer representation. It tests 136,242 character assignments for two marks and 3,132 for mark zero modulo three. In 339 of the last tests all supported zeros lie on the boundary. The three sharp examples are also checked.
* [Planar arithmetic](check_supported.py) tests 43,680 splits, 14,632 diagonal splits, 339,886 rectangles and 12,733 replacements by thirds. The final cases include 253,664 removals, 49,675 small-height reductions and 1,840 first-third tests.
* [Linear bounds](check_bounds.py) uses exact Fourier–Motzkin elimination for 101 strict and weak inequalities from the facet arguments.

The finite checks do not enter the proof.
