# Large sums of prime dilations at a marked column

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A sparse list can have large spectral peaks because it contains many labels with ratios close to one made up of large primes. We prove that a class of these peaks contributes very little to a mixed moment with an arbitrary horizontal selection. The argument applies to two arbitrary sparse lists, without a hypothesis on their rational groups or on their limiting divisibility profiles.

## 1. The estimate

Use two lists of at most $`N`$ distinct positive integers each, of polynomial height with additive energy $`o(N^3)`$. Use the least-speed election at each center in each list, an arbitrary sublist with election unchanged, and scaled interval tests depending on the speed in fixed bounded windows. Use one fixed layer of an [observed presentation](../marked-profiles/README.md#1-counts-and-profiles) of horizontal dimension $`d\ge2`$ with polynomial speed bounds in fixed windows. Take a bounded horizontal window and an arbitrary horizontal selection bit $`r`$. Use $`D=d+1`$. Work in joint limiting laws, with all fixed tests made before taking $`N\to\infty`$.

Use the [recentered covariance](incidence.md), integrated in the horizontal position and all finite coordinates, with finite numerator restriction $`m\mid l`$ for any fixed $`m\ge1`$. Write $`C_S`$ for this operator, restricting the marker speed to units at all primes of a finite set $`S`$ not dividing $`m`$. Use the prime dilations $`U_q`$ of the incidence chapter, for positive rationals supported on $`S`$. These commute with $`C_S`$. The vectors $`f,g`$ are the two sparse count vectors multiplied by fixed smooth marker factors compactly supported on $`\mathbb R^*`$. The measure in the scaled marker error $`z`$ is $`dz/|z|`$.

Fix $`P\ge2`$ and $`0<\delta\le1`$, and take $`S\subset[P,P^{1+\delta}]`$. Give each prime a coefficient $`a_p`$ in a common complex Hilbert space of arbitrary dimension, with $`\sum_{p\in S}\|a_p\|^2\le1`$. In the joint spectral theorem write $`Z_p`$ for the phase of $`U_p`$. Define

```math
t_p=\frac{\log(p/P)}{\delta\log P},\qquad
A(u)=\sum_{p\in S}a_p e^{iu t_p}\overline{Z_p},\qquad
E^2=\int_{\mathbb R}\|A(u)\|^2\frac{du}{\pi(1+u^2)}.
```

In particular $`E`$ dominates $`\|A(0)\|`$ up to an absolute factor by [the differentiation bounds](filter.md#1-the-symbol). The letter $`E`$ also denotes the corresponding nonnegative operator.

**Theorem.** Fix an integer $`M\ge 200 D^2`$. For any $`L\ge1`$ and any fixed integer $`j\ge1`$ we have

```math
\left|\left\langle C_S
  \left(\frac{E^2}{E^2+L^2}\right)^M f,g\right\rangle\right|
  \ll_{M,j} L^{-1}+\delta^j+P^{-1/10}. \tag{1}
```

The constant may also depend on fixed enclosing windows, the marker factors and the presentation dimension. It is independent of the sparse lists and sublists, the prime set and the coefficients. In particular the estimate allows one block of primes with a fixed dyadic ratio by taking $`\delta=(\log 2)/\log P`$.

The estimate is for the indicated signed pairing. It does not assert any tail bound for the ordinary unmarked spectral measures of $`f,g`$. It leaves open the contribution where the displayed multiplier is small.

## 2. Proof

Use the vector multiplier

```math
H=\frac{A^{\otimes M}}{(E^2+L^2)^{M/2}},
```

where the output space is a tensor power of the space of square-integrable coefficients in $`u`$ with the indicated probability weight. The scalar in (1) equals $`\langle C_S H f,Hg\rangle`$, extending $`C_S`$ by the identity on this output space. This is because $`C_S`$ commutes with the prime phases.

* [Incidence](incidence.md) gives the projection $`\Pi`$ onto invariance under integral translations at the primes in $`S`$. It fixes both original vectors. The failure of $`\Pi`$ to commute with $`A`$ has norm at most one, independently of the size of $`A`$ itself.
* [Filtering](filter.md) shows that the failure to commute with $`H`$ costs $`O_M(1/L)`$. Up to the other errors of (1) we may use $`\Pi H f,\Pi H g`$ where $`H`$ is replaced on both sides by a finite linear combination of $`U_q`$ with

```math
P^{-3M/2}\le q\le P^{-M/2},\qquad
\text{sum of coefficient norms at most }\exp(O_M(P^3)).
```

* [Broad windows](broad.md) proves the pairing of these projected combinations is $`O_M(P^{-1/10})`$. Translation invariance permits one sparse test independent of the column. The large tensor power gives enough concentration to pay for the large sum of coefficients.

Together these statements give (1).
## 3. Finite checks

Run [the exact tests](check.py) with `python3 -IB check.py` on Python 3.10 or later with assertions enabled. They test the averaging over residue classes, orthogonal leakage from the integral projection, the real scale cutoff and positivity of the truncated expansion. The estimates in limiting laws are proved separately above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
