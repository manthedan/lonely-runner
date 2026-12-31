# A route to convergence without constructing a periodic table

> **Open proposal.** These steps were outside the independent reviews. See the [scope of the evidence](../../blueprint.md).

Research draft, not independently reviewed. This is a reconstruction and specialization of the [interval transfer argument](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/transfer/) and [coefficient splitting argument](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/orbits/) written by OpenAI Codex for [Cinna Davis's collection](https://itsdavis.com/). Those arguments supply the main ideas. For the price limit alone one may replace the oscillating coefficients by **one fixed generic choice** and round on each target interval. There is then no need to approximate a nilmanifold measure by full periods of rational orbits. This route shares the initial steps of the cited proof. It should not be counted as a fully independent confirmation.

## O1. The exact implication needed

Given the fixed finite list of tests in [V2–4](limit.md), a sequence of source colorings and an error tolerance, pass to a subsequence along which all test values converge. At **every sufficiently large** target size M there should be one coloring approximating these limiting values to the prescribed tolerance. We prove this implication below using named classical inputs. It suffices for V6–8 and does not assert the periodic table conclusion of V2.

The external results used here are the [Green–Tao–Ziegler inverse theorem, statement 1.2 and Theorem 1.3](https://arxiv.org/pdf/1009.3998#page=3), the [Green–Tao quantitative Leibman theorem 2.9](https://arxiv.org/pdf/0709.3562#page=13) for a **single variable**, and the standard rational nilmanifold and polynomial-sequence facts in [Green–Tao §§2,6 and Appendix A](https://arxiv.org/pdf/0709.3562#page=11). We do not reprove those results. This argument uses no general counting lemma for non-flag systems.

## O2. Controlling the tests by interval norms

For an alphabet of size a represent a coloring by a map to vertices of the probability simplex in $`\mathbb R^a`$. For arbitrary simplex maps, define each word test by the product of the prescribed coordinates, with the same region, lattice condition and normalization as V2. Fix $`k\ge4`$ at least the maximum number of forms. Uniformly small $`U^k[M]`$ error on every coordinate implies a small change to each test.

Here are details. Extend functions by zero in a cyclic group of prime order $`p\in[AM,2AM]`$ with A fixed sufficiently large relative to the tests and $`2^k`$. Use the cyclic Gowers norm divided by the norm of the interval indicator. This is the interval norm of the inverse theorem since supported cubes lift to integer cubes. The scaled polytope lies inside the centered residue box, and all the forms on it lift correctly. The test is a cyclic average with bounded factor $`(p/M)^d`$. Its extra weight is approximable in mean absolute value to fixed accuracy by a bounded sum of characters with bounded coefficients, uniformly in M. Indeed expand the fixed residue restriction in its finite Fourier series on integer representatives. Round each frequency to the nearest multiple of $`1/p`$. The residual is a bounded-frequency phase on the scaled box. Smooth the polytope indicator in a thin boundary layer, giving mean error $`O(\text{thickness}+1/p)`$ for the fixed faces. The smoothed residual functions extended by zero on the torus are uniformly equicontinuous and bounded, so a fixed Fejér approximation suffices. Lower-dimensional pieces already have vanishing mass.

Telescope the word product. For the chosen difference factor at form $`\psi_i`$, eliminate each other factor in turn by differencing along a vector with $`\psi_j(v)=0,\ \psi_i(v)=1\bmod p`$. Such vectors exist for large p by pairwise nonproportionality. Average the translate by a uniform scalar, pull out the unchanged factor and apply Cauchy–Schwarz. At each further step all copies of the next factor are still unchanged. Pad to k differences with any direction on which $`\psi_i`$ equals one. Two differences remove the character. The remaining average is the $`2^k`$-th power of the cyclic norm, since the initial form value and all k increments are independent uniform residues. This works also for a lone nonzero form. The zero-extended cyclic norm is at most the normalized interval norm. Choose the character approximation first and then the norm tolerance.

## O3. One structured approximation for all colors

Fix the norm tolerance. From the uniform simplex vector P at every point run this iteration against the coloring C. If a coordinate of $`C-P`$ has norm above tolerance, the cited inverse theorem with $`s=k-1\ge3`$ gives a real nilsequence $`u(n)=F(g^n x)`$, $`|u|\le1`$, of correlation at least a fixed $`\rho>0`$ with this coordinate. Take a constant phase and the real part in the complex version. Only a fixed finite list of nilmanifolds is needed, with bounded Lipschitz constants for the observables. Add $`\rho u(n)`$ at that coordinate, then project in Euclidean distance onto the simplex. The mean squared error drops by at least $`\rho^2`$ by expansion before projection and nonexpansiveness. Starting error is at most one.

Pass to a subsequence with fixed choices of manifolds and coordinates in this bounded number of steps. Use the product $`G/\Lambda`$, where G is connected, simply connected and nilpotent. Absorb each starting point represented by h in a fixed compact set via $`g^nh=h(h^{-1}gh)^n`$. We obtain simplex functions $`F_M(a_M^n\Lambda)`$ with $`F_M`$ uniformly Lipschitz, hence after passage to a subsequence converging uniformly to F. The projection operations are part of the observable. By O2 the test errors are within any prescribed first portion of the tolerance.

## O4. Splitting the polynomial orbit

Use rational log coordinates for the Lie algebra $`\mathfrak g`$ and its lower central series $`\mathfrak g_i`$. The following standard consequences of Mal'cev coordinates are used. Logarithmic and ordered lattice coordinates are related by rational polynomials. Ordered integral coordinates specify the lattice. Fixed rational subalgebras exponentiate to subgroups admitting the intersection lattice. A horizontal character is a rational linear functional on the log algebra modulo one, annihilating brackets. All groups, filtrations and lattices used below become fixed on the subsequence.

After further extraction write

```math
a_M^n=h_M(n/M)\exp\left(\sum_{i=1}^s n^i b_{i,M}\right) r_M(n).
```

Here $`h_M\to h`$ uniformly on $`[0,1]`$, h continuous. The last factor modulo the lattice is a fixed word of rational cosets $`r_{n\bmod b}\Lambda`$. The middle coefficients lie in fixed rational subspaces $`S_i\subseteq\mathfrak g_i`$ with

```math
M^i\|\xi(b_{i,M})\|\longrightarrow\infty
  \quad\text{for every rational linear form nonzero on }S_i. \tag{12}
```

The norm in (12) is distance to an integer.

Start with $`n\log a_M`$. At degree i let $`u_M`$ be the current coefficient. Extract limits of $`M^i\|\xi(u_M)\|`$ in the extended half-line for all rational forms by countability. Choose a basis D of the span of the finite-limit forms from that set, with rational right inverse J. For nearest integral vectors m to $`Du_M`$ put $`e_M=J(Du_M-m),\ v_M=Jm,\ b_{i,M}=u_M-e_M-v_M`$, using zero corrections for empty D. Set $`S_i=\ker D`$. A violation of (12) along any subsequence would, after clearing denominators in $`\xi J`$, put a positive multiple of $`\xi`$ in the span of D since $`e_M=O(M^{-i})`$. This contradicts nonvanishing on the kernel.

Multiply the middle term on the left by $`\exp(-n^i e_M)`$ and on the right by $`\exp(-n^i v_M)`$, keeping the inverse factors on the corresponding outsides. The bracket formula changes only higher degrees besides i because the middle log has no constant term. Degree j stays in $`\mathfrak g_j`$. Extract convergence of the bounded $`M^i e_M`$ for the left factors. The right log-polynomials have uniformly bounded rational denominators. Their cosets have a common period because the ordered coordinates of $`r_M(n)^{-1}r_M(n+b)`$ are rational polynomials of bounded denominators vanishing at $`b=0`$, hence integral for a fixed sufficiently divisible b. Only finitely many such cosets occur, by right reduction to a compact set in rational lattice coordinates. Pass to a fixed word.

## O5. Joint distribution on a test

For forms $`(\psi_j)_{1\le j\le l}`$ let $`\mathfrak h`$ be the rational Lie algebra generated by

```math
(\psi_j(v)^i u)_{j=1}^l,\qquad v\in\mathbb Z^d,\quad u\in S_i.
```

Take $`H=\exp(\mathfrak h)`$ with filtration induced from $`G^l`$. Let $`\Lambda_0`$ be the intersection of $`\Lambda`$ with its finitely many conjugates $`r_c\Lambda r_c^{-1}`$, a finite-index sublattice by rationality. Put $`\Delta=H\cap\Lambda_0^l`$. For lattice points z in a fixed residue class modulo a common period B and $`z/M`$ in the polytope, the pairs

```math
\left(z/M,\ \exp\left((\sum_i\psi_j(z)^i b_{i,M})_j\right)\Delta\right)
```

with weight $`M^{-d}`$ converge to Lebesgue restricted to that polytope divided by $`B^d`$, times Haar probability on $`H/\Delta`$.

For a proof, subdivide the spatial region into fixed convex pieces to reduce to the Haar assertion on each positive-volume piece. Test by a fixed mean-zero Lipschitz observable. Suppose absolute discrepancy is at least a positive constant. By the cited quantitative theorem, on a line segment of length comparable with M exhibiting fixed discrepancy, a nontrivial horizontal character of bounded norm has all binomial coefficients of positive degree i within $`O(M^{-i})`$ of integers. The bounds on character norm depend only on the fixed quotient, filtration and test tolerance. They apply before choosing the direction or relative segment length. Indeed the line sequence is polynomial for the induced filtration: its log coefficients at degree j belong to $`\mathfrak h`$ by interpolation and to the j-th filtration space by expansion. Successively separate the constant and the lowest positive degrees by left multiplication and the bracket formula, using the polynomial sequence group property.

Only finitely many characters are possible. For each with functional $`\lambda`$, take the highest i for which $`\lambda((\psi_j(v)^i u)_j)\ne0`$ for some v and $`u\in S_i`$. Such i exists since brackets are annihilated. Choose one integer direction v working simultaneously by avoiding finitely many proper polynomial zero sets. On every line $`z=z_0+Bvn`$, higher terms for this character vanish identically, by polynomial identity in z. Its binomial coefficient of degree i is

```math
i!B^i\lambda((\psi_j(v)^i b_{i,M})_j).
```

This contradicts (12) for long segments. To ensure a long segment, partition the fixed residue lattice into lines of step Bv. Only $`O_v(M^{d-1})`$ meet the region, by choosing representatives in finitely many coordinate slices transverse to one nonzero component. The total contribution of lengths below $`\delta M`$ is arbitrarily small at fixed v as $`\delta`$ decreases. Hence a long segment with fixed discrepancy would have existed. The trivial H case is immediate.

## O6. A fixed generic replacement

For every i choose one fixed $`b_i\in S_i`$ such that each rational linear form nonzero on $`S_i`$ takes a nonintegral value there. This is possible by excluding countably many proper affine hyperplanes. Take zero for a zero space. At every target size M use the probability coloring

```math
F\left(h(n/M)\exp\left(\sum_i n^i b_i\right)r_{n\bmod b}\Lambda\right).
```

The constant sequence of coefficients now satisfies (12). It generates **the same** algebra in O5, whose definition used all $`S_i`$, and hence the same limiting test values. In applying O5 refine all residues by the word period and test modulus. Right multiplication by the fixed $`r_c`$ followed by passage to the original lattice is well-defined on each coordinate modulo $`\Lambda_0`$. The spatially varying left factor is continuous and the source observables converge uniformly. Thus both sets of limits integrate the same function.

Round independently at each site according to these probabilities. A test expectation changes by $`O(1/M)`$ since distinct arguments coincide on at most that fraction of normalized tuples. Its variance is $`O(1/M)`$, since two tuples can share an argument only on one of finitely many proper linear hyperplanes of the product space. A finite list of tests is therefore approximated simultaneously by some deterministic coloring for each sufficiently large M. This gives O1.

## O7. Status

Applying O1 in [V6](limit.md) avoids assumptions on deterministic periodic tables. The two derivations share the external inverse theorem, the coefficient splitting and the equidistribution argument. This page was written after the independent sprint reviews were assigned. Neither the transfer nor its application to the free-location limit has received an independent mathematical audit in this sprint.
