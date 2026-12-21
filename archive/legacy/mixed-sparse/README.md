# A raw three-hit estimate at exponent 2.702

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We reach the exponent $`2.702`$ in the [arbitrary-height three-hit estimate](../central-unbounded/README.md#1-the-interval-estimate) while allowing multiple representatives at a center and charging the product only on the tested triples.

## 1. Theorem

Take three lists of $`O(N)`$ distinct positive integers each, allowing overlaps. At a uniform time $`t`$ modulo one, use hits

```math
|vt-n_v|\le r_v/N,\qquad 0\le r_v\le K
```

with fixed $`K`$ and prescribed radii in each list. For a triple $`(x,y,z)`$, one label in each list, take a measurable periodic score $`0\le S(x,y,z;t)\le1`$. Require three hits at distinct centers $`n_v/v`$ modulo one whenever the score is positive. At each time and each fixed pair of labels in two positions assume a constant bound on the sum of scores over the remaining position. No election is required.

Suppose at least one list $`V`$ has additive energy $`o(N^3)`$, counting ordered solutions of $`a+b=c+d`$ in $`V`$. On any family $`\mathcal T`$ of triples with

```math
D=\frac{\max(x,y,z)}{\gcd(x,y,z)}
  \ge N^{2.702-o(1)}
```

uniformly, we have

```math
\sum_{\mathcal T}\mathbb E S(x,y,z;t)
  \le \sum_{\mathcal T}\frac{8r_xr_yr_z}{N^3}+o(1).
```

If each triple is assigned a primitive nonzero integer vector $`a`$ perpendicular to it and its score is supported at level $`a\cdot(n_x,n_y,n_z)=0`$, then the total expectation is $`o(1)`$. In this level-zero statement we can replace the energy hypothesis by divergence of the least normal height. Use any common lift of time.

For example, in the general estimate the same inequality holds on any family if all but $`o(N^2)`$ pairs between two specified roles have reduced height at least $`N^{2.702-o(1)}`$. Indeed triple height dominates pair height, and the [distinct-center pair bound](../polynomial-height/denominators.md) and completion cap make the exceptional pairs negligible.

## 2. Proof

Use the [short-path comparison](../mixed-orders/README.md) with the following changes. Its first schedule places any possible obstruction inside a narrow range. A sparse subgraph argument rules out that range.

1. [The fixed graph](parameters.md) uses the losses from both sides of the matrix to control the parameters in this range.
2. [Factoring the columns](factors.md) removes common divisors in a thin subgraph. The gain from using smaller slopes in the spacing estimate pays for the extra choices when restoring those divisors.
3. [A two-matrix determinant](minors.md) combines a prime-power divisibility bound with a real approximation by a lower-rank matrix.
4. [Sparse recovery](schedules.md) shortens the auxiliary-prime schedules in the [ordered-slot argument](../ordered-slots/sparse.md), using only projective data within each column. The contradiction excludes every large light family. Hence [the list and entropy steps](../central-unbounded/polynomial.md) prove the level-zero statement. The other levels give the general estimate by [the individual charges](../central-unbounded/charge.md#1-two-charges-on-individual-triples).

## 3. Exact checks

Run the [arithmetic check](check_sparse.py) using the Python standard library.

```sh
python3 -IB check_sparse.py
```

The script checks the two schedule margins on the triangle of possible losses, the numerical bounds in the factor argument and the rank exponents. It also constructs one exact integer example per rank split attaining the stated determinant valuation at $`1009`$. The asymptotic conclusions use the proofs above.
