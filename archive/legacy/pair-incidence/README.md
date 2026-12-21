# Two arbitrary index marks in progression lattices

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

The returns of a generalized arithmetic progression are recorded by points in a lattice. Attach an arbitrary mark to each index of the progression, such as a bit saying whether the speed was selected. At two independent points the marks are **conditionally independent** given the ordinary lattice with its full congruence information. This remains true if we also observe polynomial data with values in nilmanifolds.

A second result allows an arbitrary joint weight on the two indices. It identifies the additional data that such a weight can bias. In a single lattice these are the polynomial coefficients on the two-dimensional span of the points. There is no sparsity or speed bound.

## 1. Presentations and observations

Use finitely many pairwise noncomparable presentations as in [Bases §§1–2](../progressions/bases.md). In one such factor write $`d\ge1`$, $`D=d+1`$, $`r\ge0`$. The original extended frame at time $`t`$ is

```math
M_N(t)(j,n,k)=\big(Bj,\ N((aBj+h^Tk)t+n),\ k\big),
  \qquad (j,n,k)\in\mathbb Z^d\times\mathbb Z\times\mathbb Z^r.
```

Here $`\det B=1/N`$, the columns of $`B`$ tend to zero, $`aB`$ and $`h`$ are integral and the minimum size of $`(Bj,k)`$ among nonzero relations $`aBj+h^Tk=0`$ tends to infinity. Use uniform time modulo $`N!`$. The ordinary observation records the extended lattices and **all** principal levels. Thus, in a local integral frame, each column has a real position and the full original coordinates at the finite primes. The latter are a vector of profinite integers, with the fixed layer $`k`$ appended.

We may include finitely many [polynomial coefficient observations](../nil-incidence/README.md#1-setting), with the scalar independence condition imposed jointly in each ordinary factor. In brief, the physical coefficient $`u`$ in a factor is a polynomial map into a nilpotent group. In the original coordinates its value at a point of horizontal index $`j`$ is

```math
\exp\left(\sum_i P_{i,N}(j)Y_i\right),
```

where the homogeneous polynomials of positive degree satisfy [scalar independence](../nil-marks/reduction.md#2-independent-scalar-coefficients). In any integral frame the observation is modulo the corresponding [polynomial periods](../nil-marks/coefficients.md#2-the-observation) at all levels. This setup includes bounded-degree polynomial nilmanifold marks after the [reduction](../nil-marks/reduction.md#1-setup), using the enlarged observation there. We use the full coefficient groups. Write $`Z`$ for the observations retained, either ordinary alone or including these coefficient groups.

## 2. Conditional independence

Choose two nonzero integral extended columns $`b_1,b_2`$ in local frame charts, at prescribed layers. They may be in two different factors. If they belong to the same factor require that they are linearly independent as extended columns. When both belong to the zero layer of the same factor require $`d\ge2`$. In all other cases allow $`d=1`$.

At the original horizontal indices $`j_1,j_2`$ of the columns take any two marks $`f_N(j_1),g_N(j_2)`$ in $`[0,1]`$. The marks may depend arbitrarily on $`N`$ and on the respective fixed layers. They do not use the original vertical integers. Take any joint limiting law retaining these marks and $`Z`$.

**Theorem.** The two marks are conditionally independent given $`Z`$ and the chosen columns. In particular

```math
\mathbb E[fg\mid Z,b_1,b_2]
  =\mathbb E[f\mid Z,b_1,b_2]\,
\mathbb E[g\mid Z,b_1,b_2]. \tag{1}
```

The same statement holds for bounded continuous functions of either mark separately, giving conditional independence by approximation.

One can equivalently use incidence measure, summing over eligible pairs in bounded physical windows. Locally on compact lattice charts this involves only finitely many column indices. The assertion at a fixed pair follows by testing in its chart, and conversely one can partition into countably many charts and column choices. Thus after taking limits the choice of pair can depend measurably on $`Z`$. Each mark may record a bounded observable of a finite list of decisions at rational multiples on its own line. Use the primitive integral representative, test the horizontal indices of the desired multiples, and read any vertical integrality conditions from the ordinary congruences. The theorem concerns two lines and makes no assertion of mutual independence for larger families.

## 3. An arbitrary joint weight

More generally take any bounded deterministic weight $`H_N(j_1,j_2)`$ on the pair of original horizontal indices, possibly also using their fixed layers. Take limits of the weighted incidence measures against ordinary or enlarged observations on bounded windows. They have bounded densities relative to unweighted limiting incidence. For signed or complex weights apply the assertions by linearity.

**Joint weight theorem.** Given the ordinary observations and the chosen columns, the limiting density is determined by the two real positions and original finite vectors. It is obtained from the joint horizontal empirical limit. The two real vertical errors and two original finite vertical integers supply independent Lebesgue and integral Haar coordinates.

With polynomial coefficients included, the density may additionally use the restriction to the span in each factor containing a chosen column. In the same factor let $`Y`$ be the matrix with the two real extended positions as columns. This restriction records the whole polynomial

```math
t\longmapsto u(Yt),\qquad t\in\mathbb R^2,
```

modulo the two-variable periods at **all** levels. In separate factors use the two one-variable line restrictions. All these restrictions are deterministic functions of the original horizontal indices before taking limits.

More explicitly, in bounded horizontal windows count the two original indices independently with mass $`1/N`$ per index. Retain their physical horizontal coordinates $`Bj_i`$, their original finite horizontal coordinates, and, in the enlarged case, the polynomial restrictions just described. Form this empirical measure both unweighted and with $`H_N`$. The density of the second limiting measure with respect to the first is the density for the entire incidence observation in the theorem. Use convergent subsequences throughout. For the product of two separate marks the density factors into single densities using their respective line restrictions.

These conclusions use the inverse limit of the principal levels. At a bounded level the unsupplied residues can carry joint constraints from the integral structure of the pair.

## 4. Proof map

1. [Position and residue calculations](positions.md) give uniform integrability for distinct-center pairs. The full unweighted pair intensity implies that almost all pairs of labels have reduced height greater than every fixed multiple of $`N`$.
2. [The ordinary fiber](fiber.md) separates the linear columns and the layers whose positions determine offsets on a finite cover. The same description handles one or two chosen factors.
3. [Prime lifts](lifts.md) reduce the problem to an average over the extra choices at one prime. When common prime powers interfere, rational shifts reduce the observation.
4. [Mixing on the fiber](ordinary.md) removes all remaining ordinary bias beyond the two positions and finite vectors. In quotient dimension one certain offset frequencies require summation over primes before taking absolute values.
5. [Polynomial data transverse to the span](plane.md) remove extra coefficient directions. A nontrivial frequency requires a third independent narrow return, whose cost is estimated in the reference law.
6. [Mixed coefficients on the plane](polarization.md) use four independently sampled horizontal indices. The argument also proves that for product marks the joint density factors as in (1).

The [one-column consequence](polarization.md#3-conditional-independence-and-one-column-laws) holds even for a zero-layer point of horizontal dimension one without a second factor in the original system.

## 5. Finite checks

The proof above is independent of the computations. The following diagnostics use Python 3 and its standard library.

```sh
python3 -IB check_coefficients.py
python3 -IB check_fibers.py
python3 -IB check_lifts.py
```

* [Coefficient and line checks](check_coefficients.py) enumerate 22,056 prime lines outside a plane, run 112 mixed-monomial support checks in degrees through seven, and test 5,000 seeded Heisenberg examples of simultaneous extensions on the four coordinate planes.
* [Affine fiber checks](check_fibers.py) test 21,212 affine lifts in linear dimensions two and three and 53,024 transports of the solved offset through a prime enlargement.
* [Prime lift checks](check_lifts.py) test 82,944 signed label and numerator combinations, 24,440 shear cases, 23,328 saturation calculations by integral minors and 306 finite frequency comparisons.
