# The exact Davenport constant of two cyclic groups of order p and one of order 2p for large primes

**AI-assisted computational preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

For a finite abelian group $`G`$, the Davenport constant $`D(G)`$ is the least length at which every list of terms of $`G`$ has a nonempty subset of indexed positions summing to zero. Repetitions are allowed.

**Theorem.** For all sufficiently large primes $`p`$,

```math
\boxed{D(C_p\oplus C_p\oplus C_{2p})=4p-2.}
```

The proof gives no effective threshold. It uses two finite enumerations with integer arithmetic. The proof and code are provided for independent checking. No formal verification or priority claim is made.

The lower bound is immediate. Use $`p-1,p-1,2p-1`$ copies of the three respective cyclic generators. For the upper bound, since $`p`$ is odd we can write the group as $`\mathbb F_p^3\oplus C_2`$. Thus the assertion is that any $`4p-2`$ field vectors with arbitrary binary marks contain a nonempty zero sum using an even number of marked terms.

The [asymptotic bound](../parity-limit/) left an error $`o(p)`$. At the exact threshold the limiting lattice problem has total weight four, right at the equality case of the earlier selection theorem. We use where the lattice points lie and which columns can actually represent them. The proof splits according to whether one line through zero carries a quarter of the limiting mass.

## 1. Reduction to two cases

Suppose for a contradiction that along primes tending to infinity there are zero-sum-free lists of length $`4p-2`$. A projected zero means a nonempty subset summing to zero in the field coordinates. Every projected zero has odd total mark.

Apply [full-rank compactness](../parity-fibers/compact.md) and [collinearity](../parity-fibers/parallel.md). On a subsequence, in suitable field coordinates, fixed integer vectors $`v_i`$ of positive limiting multiplicities $`\lambda_i`$ in units of $`p`$ generate a rank-three lattice $`\Gamma`$. Work in its basis, a fixed rational change of coordinates invertible at large primes. The list of types can be countable. The marks of the positive-mass types are given by a nonzero character $`\chi:\Gamma\to C_2`$. The model has the following properties.

* $`\sum_i\lambda_i=4`$, $`\sum_i\lambda_i\|v_i\|<\infty`$, and no nontrivial finite nonnegative dependence exists.
* The [line bound](../parity-planes/tools.md) and [plane and mark gaps](../parity-planes/) give line mass at most one, plane mass at most $`3-\epsilon`$ and total even mass at most $`2-\epsilon`$ for some $`\epsilon>0`$. Line and plane masses refer to linear subspaces. These bounds transfer by reducing any finite collection of the fixed columns modulo large primes and then exhausting the support.
* The ordinary lattice points in the interior of $`\sum_i[0,\lambda_i]v_i`$ are nonempty and collinear.

A final property is the absence of a **supported even selection**. There are no counts $`0\le t_i<\lambda_i`$ with finite nonempty positive support $`J`$ for which

```math
b=\sum_{i\in J}t_i v_i=\sum_{i\in J}n_i v_i,\qquad
n_i\in\mathbb Z,\qquad \chi(b)=0.
```

The integers may be negative. A point $`b`$ represented as above without the parity requirement is a supported site. Every such site is odd.

Any line of mass one consists of a single vector of that mass. Indeed all its multiples have the same orientation. If they are distinct, take a finite subset generating their line lattice with weighted length above one in primitive units of this lattice. This is possible since the masses sum to one and at least one multiplier exceeds one. Scaling the capacities on this finite set to length one gives open counts of total strictly below one representing the generator. Multiply by $`p`$, round, and correct the bounded error with a fixed integral combination on the same columns. For large primes this gives a nonempty projected zero of length below $`p`$, contrary to the [minimum length](../parity-planes/tools.md) of $`p+1`$.

Thus two such lines would give two distinct projections each occurring $`p-o(p)`$ times, excluded by the [two frequent projections theorem](../two-stocks/). It remains to exclude zero or one line of mass one.

## 2. No line of mass one

The [proof of this case](no_line.md) is a contradiction between two geometric conclusions. A perturbation increasing the mass while keeping all even lattice points out of the interior must exist, and the restrictions on planes prevent any such perturbation.

1. [Finite reduction](finite.md) replaces the countable model by finitely many of its columns. It preserves the ordinary interior sites and the absence of supported even selections, including on proper faces.
2. [Equality at total four](endpoint.md) puts all supported sites on a common affine plane avoiding zero. A complementary choice of capacities and an auxiliary prime force at least eight distinct directions.
3. [Three planes](three_planes.md) shows that at most two planes can have mass at least two. For two varying integer heights, we match slices on a circle. Equality in the width estimate severely restricts the possible matchings.
4. [Perturbing the zonotope](perturb.md) constructs the required perturbation by contradiction. If blocked, the columns must be shortest vectors in a common norm. This bounds all their determinants by four, and the [finite classification](check_compress.py) leaves one orientation class whose necessary lattice contacts contradict parity.
5. The [interior difference theorem](../lattice-trace/trace.md) and the [one-parity theorem](../parity-limit/sites.md) force exactly two planes of mass above two in the perturbation. [Matching the perturbed slices](no_line.md#2-matching-levels-in-one-residue-class) makes an interior site agree with a sum of two odd sites modulo the even intersection line. This contradicts its odd mark.

## 3. One line of mass one

The copies of the single vector on this line are called the stock. Remove the stock to obtain a residual list of mass three. In this case we keep the actual lists and their possibly countable limit together.

1. [Projection along the stock](one.md) first rules out an even stock. An odd stock forces the residual sum to be hollow, meaning its interior contains no lattice point. A residual plane of mass at least two gives two possibilities according to the height of the stock above it. Height one gives two planar forms with a final integer-weight comparison. [Larger heights](one.md#6-a-stock-of-height-at-least-two) give a consecutive row of lattice points whose length contradicts bounds on the width of a section.
2. [The strictly balanced case](balanced.md) treats residual mass below two on every plane. The [nearest-point argument and enumeration](shell.md) give at most five distinct residual vectors or a supported site represented at cost one. Both possibilities give the same distribution into rows by [ordinary flag stability](https://arxiv.org/pdf/2611.24775v5#page=27). Pairing in the last row and using a [planar lemma](planar.md) rules out cost one and reduces the five-vector case to explicit coordinates.
3. [Comparing integer weights](balanced.md#4-the-carry-comparison-in-these-coordinates) for fixed exceptional subsets permits a Boolean polynomial argument at the exact list length. Its alternating sum is zero by degree and nonzero by the empty-set contribution. This excludes the last possibility.

This exhausts the two cases in Section 1 and proves the theorem.

The argument uses Gao, Geroldinger, Wang and Zeng's [v5 preprint](https://arxiv.org/pdf/2611.24775v5), especially Theorem 4.1, Lemmas 4.3 and 4.6, and Theorem 5.9. It complements the [large-cofactor result](../rank-three/). It does not decide the general rank-three conjecture.

## 4. Reproducing the computations

Run the following in this directory with standard Python 3.10 or later and assertions enabled. The first two programs are part of the proof. They use exact integer arithmetic and require no external packages or solvers.

```sh
python3 -IB check_compress.py
python3 -IB check_shell.py
```

* [The norm classification](check_compress.py) gives the table in [Section 3 of the perturbation proof](perturb.md#3-exact-finite-reduction), starting with six residue groups and 3,717 systems. The last obstruction uses the four explicit contact normals displayed there.
* [The nearest-site classification](check_shell.py) produces the table in [Section 3 of the nearest-point proof](shell.md#3-finite-check). There are 948 surviving pairs of a nearest set and direction set before the two sign choices. All 44 surviving tests with a sign choice and translation force a midpoint. The two choices can agree on a direction set, leaving 32 distinct oriented configurations.
* Independent implementations are included for both enumerations. [A second norm calculation](check_norm.py) starts with Hermite forms and uses elimination of linear inequalities. It keeps both overall signs, doubling the final two counts in each row. [A second nearest-site calculation](check_nearest.py) includes an optional `--list` flag to print the configurations.

For all supplementary checks, run the following commands.

```sh
python3 -IB check_norm.py
python3 -IB check_nearest.py
python3 -IB check_three_planes.py
python3 -IB check_one.py
python3 -IB check_pairs.py
python3 -IB check_large_normal.py
python3 -IB check_balanced.py
```

The [three-plane tests](check_three_planes.py) include 375,732 slice sums and 642 arc families. The [one-stock comparison](check_one.py) checks 71,501 residue triples. The [pair inequalities](check_pairs.py) and [horizontal-row tests](check_large_normal.py) include 290,137 pair comparisons and 132,858 interpolation inequalities. The [balanced residual checks](check_balanced.py) include 152,328 target classes and 288 finite lists. These additional checks test individual steps of the proof.
