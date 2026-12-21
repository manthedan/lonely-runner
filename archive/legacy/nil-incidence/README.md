# One arbitrary index mark and polynomial data on other lines

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

At a lattice point we allow a test depending in any manner on the original horizontal index. We show that in a limiting incidence count, the only polynomial coefficient data this test can bias are the data on the line of that point. Thus if we tilt the probability using nilmanifold marks on a different line, the conditional intensity of the selected points off that line is unchanged.

This extends the [ordinary incidence calculation](../progressions/incidence.md). It applies without any size bound on the speeds, sparsity condition or covering hypothesis.

## 1. Setting

Use finitely many noncomparable presentations in the [nilmanifold setup](../nil-marks/reduction.md#1-setup). The original extended frame of one presentation is

```math
M_N(t)(j,n,k)=\big(Bj,N((aBj+h^Tk)t+n),k\big),
  \qquad (j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r.
```

Here $`B`$ has determinant $`1/N`$ and shrinking columns, the speed row is integral and the shortest nonzero relation in coordinates $`(Bj,k)`$ tends to infinity. Observe the extended lattices with all principal levels, at uniform time modulo $`N!`$. Denote the ordinary observations by $`Z`$.

Add any fixed finite collection of the [polynomial coefficient observations](../nil-marks/coefficients.md#2-the-observation) satisfying the independence condition of [the reduction](../nil-marks/reduction.md#2-independent-scalar-coefficients) jointly within each factor after collecting the marks. We recall the relevant notation in [the proof](proof.md). In particular the physical coefficient $`u`$ in a frame $`M`$ is a nilpotent-group-valued polynomial map defined up to right multiplication by a lattice of polynomial maps in frame coordinates. These enlarged observations cover bounded-degree polynomial nilmanifold marks after the reduction there, including on any fixed finite set of layers and at fixed denominators. We use the full coefficient groups before taking any lower central quotients.

In a local frame chart a primitive extended column $`b`$ is an integral vector with gcd of its entries one, with real position $`y=Mb`$. Its **line observation** at level $`m`$ is the restriction

```math
\tau\longmapsto u(\tau y)
```

modulo the image of the level-$`m`$ period group under this restriction. It records the coefficients of the whole one-variable polynomial map in that quotient. In particular at sufficiently divisible levels one can read the nilmanifold marks at any fixed finite list of rational multiples of the point, with the ordinary positions and residues. See also [the formula for recovering marks](../nil-marks/coefficients.md#2-the-observation). Use the primitive representative for a rational line, with either fixed choice of sign.

## 2. The incidence theorem

In one factor choose a fixed layer $`k_0`$ and consider the primitive integral points on this layer. Require $`d\ge2`$ if $`k_0=0`$. Give an original column $`(j,n,k_0)`$ a weight

```math
H_N(j,k_0)\in[0,1]
```

independent of the vertical integer $`n`$. It may depend on $`N`$ without regularity assumptions. Work under incidence measure, summing over these primitive points as well as integrating over time, locally on the real position space. We may take any joint limit including the weight. The ordinary point and all the coefficient observations are retained.

**Theorem.** Given the ordinary data and the distinguished column, the conditional mean of the weight given all the coefficient observations is a function only of its own line observation. This holds at every common finite level $`m`$ for the ordinary and coefficient data, as well as in the full inverse limit.

**In particular**, given all ordinary data and this column, revealing the line observation of one other rational line in the same factor does not change the mean of the weight. One may even reveal all line observations within a rational subspace of the frame coordinates that does not contain the distinguished column. One may simultaneously reveal all the coefficient observations of all other factors.

The same last assertion applies to a prescribed nonzero rational column of bounded denominator, with a mark at its horizontal index and fixed layer, using the same dimension requirement when the layer is zero. Any integrality condition on its original vertical coordinate is then read from $`Z`$.

## 3. What a change of probability preserves

For example, use $`Z`$ to choose a primitive point on the linear layer of one or more factors, one per factor. Weight by any bounded nonnegative test of $`Z`$ and of the coefficient restrictions along those chosen lines. Conditional on $`Z`$, the expected number of selected points **off the chosen lines** in any ordinary window, counted with the original marks above, is unchanged wherever the conditional weight has positive mean. Here each summand has just one arbitrary mark. The same holds if the choices are made by summing nonnegative weights over possible distinguished points, taking the exclusion of their lines separately in each summand.

Indeed the [proof of the theorem](proof.md) gives the conditional identity term by term. In a compact chart and with fixed denominator bounds a compact window involves only finitely many columns. Exhaust the charts, windows and denominator bounds by positivity. For the rational version write the column as a fixed nonzero rational scalar times an integral primitive column, up to a countable partition. The horizontal test becomes an arbitrary deterministic mark on that primitive column. Fixed residue decisions on the original column use ordinary levels.

By [the ordinary incidence formula](../progressions/incidence.md#1-conditional-counts), disjoint selections within one class can therefore be counted off the distinguished line by their original horizontal densities with real and finite coordinates. This applies also to an increasing union of selections on bounded-denominator layers, using monotone convergence. The statement makes no claim about simultaneous arbitrary marks at several independent points.

The proof uses two facts. First, the kernel of restriction to a line has a filtration by polynomial degree. A nontrivial frequency at any stage forces a **second independent short vector** after a prime change of time. Second, the unweighted intensity of such pairs in the original narrow window is at most a constant times the inverse square of the prime. This allows the prime average to remove every term varying in the kernel.

## 4. Finite checks

Run [the finite tests](check_incidence.py) using Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_incidence.py
```

These check interpolation on independent lines, the degree filtration in a Heisenberg example and the transverse period calculation on diagonal enlargements. They illustrate the algebra. The limiting arguments are in [the proof](proof.md).
