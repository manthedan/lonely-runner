# A frequency interchange at the ordinary prime-count coefficient

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The [prefix argument](../prime-prefixes/README.md) for the mixed
third moment uses bounds and symmetries of a marked incidence
operator on a sparse Gram space. We show that these properties
alone cannot prove the identity for independent limiting divisibilities
of means $`1/p`$. The space in our example comes from sparse lists
of polynomial height. The operator is constructed abstractly. We
make no claim that a mark in the actual time experiment realizes it.

## 1. The operator problem

Use [the incidence notation](../marked-annuli/incidence.md#2-an-abstract-hilbert-space).
For a sparse list $`W_N`$ of at most $`N`$ positive integer labels of
polynomial height and additive energy $`o(N^3)`$ take functions

```math
F_N(y,a)=\sum_{w\in W_N}\phi_w(wy)
1_{\{wa\in K\}} R_w(wa),\qquad
(y,a)\in\mathbb R\times\mathbb A_f,\qquad
K=\widehat{\mathbb Z}, \tag{1}
```

in measure $`dy\,da/N`$ with $`\operatorname{vol}(K)=1`$. The
tests $`\phi_w`$ are
indicators of intervals in a fixed bounded range, allowing empty intervals, and $`R_w`$ uses
the election of the least speed at each rational center, optionally
with fixed numerator residue restrictions. For the election at
$`wa`$ use the least $`w'`$ with $`w'a\in K`$.

Take a countable family of such tests including the one specified
below, all their copies $`F_N(qy,qa+b)`$ for fixed
$`q\in\mathbb Q_{>0}, b\in\mathbb Q`$ and fixed positive rational
real rescalings. Use a joint subsequential limit of the
inner products, quotient by null vectors and complete. Write
$`\mathcal V`$ for the resulting Hilbert space. As usual include
enough tests for strong continuity in the real rescalings, for
example interval indicators and their fixed continuous
approximations. Also keep the limits of $`L^1`$ norms on a dense
linear span. These are finite by (1) and define a seminorm
$`\|f\|_{\mathrm{mass}}`$ there. We use the countable span over complex
rationals first and then finite linear combinations by continuity
in their coefficients. Null vectors have zero mass since on any
fixed finite span the supports have uniformly bounded measure.

Use the vertical variables $`(z,l)\in\mathbb R\times\mathbb A_f`$
with Haar measure and the Hilbert space of $`\mathcal V`$-valued
functions over them. All other base coordinates, if included, are
passive. Take profinite structural speed one. This is possible in
the [progression setting](../free-colors/README.md#1-substitution-lemma).
For example take a shrinking box of sides $`N^{-1/2}`$ in the two
horizontal directions and layer value
$`1+d_N(j_1+N^3j_2)`$ with $`d_N`$ a factorial tending to infinity
and $`d_N=N^{o(1)}`$. The two horizontal coefficients tend profinitely
to zero, the offset is one and there is no nonzero relation on any
fixed enlargement with bounded offset index.

Consider the following requirements on a self-adjoint contraction
$`C`$.

* It commutes with all bounded base multipliers and with all the
  pullbacks

```math
(y,a,z,l)\longmapsto(qy,qa+b,qz,ql+b)
  \qquad(q\in\mathbb Q_{>0},\ b\in\mathbb A_f). \tag{2}
```

* In each fiber, up to null sets, it has the bound

```math
|\langle C_{z,l} f,g\rangle|
  \le \|f\|_{\mathrm{mass}}\|g\|_{\mathrm{mass}} \tag{3}
```

  on the dense span. In particular this implies
  [the physical size bound (16)](../marked-annuli/incidence.md#4-a-size-bound-in-the-original-variables)
  on the original counts.

The properties in the first bullet and the cited size bound are
the operator inputs obtained from the common-center subtraction
in [the incidence construction](../marked-annuli/incidence.md#3-removing-the-diagonal),
up to an absolute normalization. We ask if they force a zero
pairing on the original tests with bounded error windows.

**Theorem.** There are lists $`W_N`$ as above, with limiting
divisibility profiles $`(1_{\{p\mid w\}})_p`$ distributed as
independent Bernoulli variables of means $`1/p`$, for which a
self-adjoint contraction satisfying (2)–(3) and base commutation
has

```math
\langle C F,F\rangle>0, \tag{4}
```

where $`F`$ is the full elected test of (1) with every
$`\phi_w=1_{[0,20]}`$, no extra numerator restriction, and vertical
factor $`1_{[1,e]}(z)1_K(l)`$. The construction works after adjoining
any countable family of the stated tests and taking a further Gram
extraction if necessary.

Since simultaneous dilation in the **real** coordinates alone
would force this pairing to zero by (3), the conclusion also
gives an obstruction to inferring that invariance. This places
a limitation on an approach to
[(5) of the mixed subcover setup](../mixed-subcover/setup.md#2-counts-and-conditioning).
Proving or disproving the actual mixed moment identity at these
profiles requires additional information.

## 2. Construction

* [Sparse blocks](blocks.md) realizes a measure on a logarithmic
  denominator and an independent sequence of signed prime
  valuations. The two sides of each valuation have equal geometric
  tails.
* [The interchange](swap.md) introduces a second real coordinate
  and swaps two real frequencies. At a single prime the two
  spectral densities are exactly equal, so the local unitary
  intertwines the two representations and fixes a reference vector.
* [The physical kernel](kernel.md) adjusts the matrices at large
  primes by contractions preserving the intertwining relation.
  Their entries become one-sided series whose products have
  uniformly bounded coefficients.
* [The pairing](pairing.md) gives (2)–(4) on the elected tests.


## 3. Finite checks

Run [the checks](check.py) with Python 3.10 or later and assertions
enabled.

~~~sh
python3 -IB check.py
~~~

The script verifies 5,550 elected denominators, 150 local measure
identities, 990 Laurent recurrences, 8,670 matrix entries including
the shift relation and 510 reference-vector equations including
their geometric tails. It checks 130 local series coefficients and
32,768 product bounds. It also compares the two-frequency formula
with the physical kernel on 134,067 choices in finite cyclic groups,
including 3,123 nonvanishing terms. These finite identities supplement
the measure and operator arguments.

OpenAI Codex and collaborating AI agents developed this construction
and the checks under human direction. The project [license](../../../LICENSE)
covers code and excludes the written mathematics.
