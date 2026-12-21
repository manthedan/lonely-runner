# Exactly when capped triples obey the independent upper bound

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Three lists of integer rows need not be sparse in additive energy. A different count decides whether every capped sum of three simultaneous small hits costs at most its independent charge. Count the triples solving each fixed integer relation. For instance the three lists $`(j,1),(j,N),(j,N^2)`$, $`1\le j\le N`$ in each, all have additive energy of order $`N^3`$. Yet every fixed relation involving all three positions is impossible for large $`N`$, by its second coordinate. The upper bound holds for these lists.

## 1. The criterion

Let $`N\to\infty`$, with three lists each of at most $`N`$ distinct nonzero rows in $`\mathbb Z^d`$. They may overlap, and $`d`$ and all data may vary with $`N`$. Take one row from each list and consider only ordered triples $`T=(X_1,X_2,X_3)`$ on pairwise distinct lines through zero.

At a uniform $`t\in\mathbb T^d`$ write $`X_i\cdot t=m_i+x_i`$ with $`m_i`$ the nearest integer, using any real lift and breaking ties arbitrarily. Set

```math
e_i=\gcd(m_i,k_i),\qquad k_i=\gcd(X_i)
```

where $`k_i>0`$ is the content of the integer row. The tuple $`e`$ and the signed errors $`x_i`$ are independent of the lift.

Fix $`K>0`$. Choose weights $`\psi_T(e)\in[0,1]`$ and intervals $`I_{i,T}(e)\subseteq[-K,K]`$, possibly empty. These may depend jointly on the three gcds. A score is any nonnegative measurable function satisfying

```math
S_T(t)\le \psi_T(e)\prod_{i=1}^3
\mathbf1_{\{N x_i\in I_{i,T}(e)\}}.
```

At fixed time and any two specified labels in specified positions, impose a cap $`K`$ on the sum over all completions. There is no election requirement at a shared center.

**Theorem 1.** For these lists the comparison

```math
\sum_T\mathbb E_t S_T(t)
  \le N^{-3}\sum_T\mathbb E_{\mathrm{ind}}
  \left[\psi_T(e)\prod_i |I_{i,T}(e)|\right]+o(1)
\tag{1}
```

holds for every fixed $`K`$ and all the indicated tests and scores if and only if

```math
\#\{T:a_1 X_1+a_2 X_2+a_3 X_3=0\}=o(N^2)
```

for each fixed triple of nonzero integers $`a_i`$. On the right of (1) the numerators $`m_i\bmod k_i`$ are independent uniform residues. The error is uniform in the tests and scores for fixed $`K`$ and the given sequence of lists.

For example the criterion follows if one list has additive energy $`o(N^3)`$, counting ordered pairs of equal two-term sums. Indeed the squared sum of the multiplicities of a sum of two dilates, one from this list and one from either other list, is bounded by the geometric mean of their energies by Cauchy on differences. A second Cauchy against the third list proves the criterion. Thus (1) strengthens [the comparison for three masks](../angle-products/README.md#1-the-comparison) even with that hypothesis.

## 2. A specified family

**Theorem 2.** If (1) is asked only on a given family $`\mathcal T`$ of triples, the exact criterion has two parts.

1. Each fixed relation as above occurs on $`o(N^2)`$ members of $`\mathcal T`$.
2. For each fixed $`C`$, no planar box of size at most $`C N`$ contains all three rows of more than $`o(N^3)`$ members of $`\mathcal T`$, uniformly over the boxes.

A planar box is the image of $`([-L,L]\times[-M,M])\cap\mathbb Z^2`$ under an injective rational linear map to the ambient space, with $`L,M\ge1`$ and size $`LM`$. Only integral rows in the image count. Both theorems allow arbitrary ambient dimension and height.

The two tests in Theorem 2 are independent. For three copies of $`(j,1)`$, $`1\le j\le N`$, take just the nonconstant three-term progressions as the family. This fails only the first condition. Instead keep all triples on distinct lines except those satisfying any relation of height at most $`N^{1/4}`$, with height the largest coefficient magnitude. We removed $`O(N^{3/4}N^2)=o(N^3)`$ triples since two entries determine the third for each relation, so only the second condition fails.

## 3. Proofs

* [Joint arithmetic weights](angular-raw.md) proves (1) first with one list sparse in energy. Fourier analysis gives the independent charge off the short primitive relations. Inside a rational chart for the short relations, conditioning on any two rows gives an extra divisibility test. It excludes growing chart denominators by the completion cap and a divisor-window estimate. This works also when one direction carries many triples.
* [Bounded relations](criterion.md) treats the zero integer level by the first condition and obtains an actual planar box in both of the remaining cases. [The family criterion](families.md) shows that this box obstruction is necessary on the tested family itself. The countertest uses a signed window at integer level one. Three independent vectors in a bounded lattice region ensure the cap.
* [The box lemma](box-density.md) proves that in a planar box with three arbitrary dense subsets giving a positive fraction of transverse triples, some bounded relation occurs on a positive fraction of the pairs. This makes the second test redundant for the full family. The proof models the fixed linear counts jointly, then chooses integer coefficients obeying the real and congruence restrictions. A separate convolution argument treats a bounded side with one subset on the central line.

## 4. Exact checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_boxes.py
python3 -IB check_joint.py
```

The [first check](check_boxes.py) verifies kernel parametrizations and marginals modulo composite integers, and the bounded determinant records in the signed obstruction. The [second](check_joint.py) compares joint Fourier coefficients with direct enumeration of 18,001,984 residue triples and tests 11,874 divisibility windows. These computations illustrate finite steps. The asymptotic statements use the written proofs.
