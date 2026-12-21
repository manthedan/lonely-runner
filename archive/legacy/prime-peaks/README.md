# Real spectral peaks identify the recurrent points

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A real spectral peak can be visible in only a few finite-coordinate cells. We give an exact law for all the peaks seen in a single cell. On averaging the real ergodic components, the distribution of peak masses per unit frequency is identical in every positive band. We deduce that the points at real locations predicted by the Kronecker factor are precisely those that have a recurring real gap to another point.

## 1. The process

Use the [all-prime law](../prime-lags/README.md#1-setting). A stationary point process $`X`$ on $`\mathbb R\times K`$ with $`K=\widehat{\mathbb Z}`$ has first intensity $`c\,ds\,d\lambda`$ for $`0<c<\infty`$ and Haar probability $`d\lambda`$ on $`K`$. The factorial pair intensity is its product square, so different points have different real times. For every prime $`p`$ and every residue $`j\bmod p`$, keep just $`\lambda\equiv j\bmod p`$ and send

```math
(s,\lambda)\mapsto(s/p,(\lambda-j)/p).
```

The result has the original law. These operations give the corresponding laws for every positive integer modulus.

Write $`X_t`$ for the time marginal. Decompose in ergodic components for **real translations**. In a component write $`\sigma`$ for the spectral measure of the centered time counts. Thus a test $`g`$ in time has centered count spectrum $`|\widehat g|^2\sigma`$, with the Fourier convention of [the amplitude construction](coefficients.md#2-coefficients-and-the-countable-frequency-list). A peak is an atom of $`\sigma`$. Write $`\gamma`$ for the displacement measure of $`X_t`$ in that component, per unit length of roots. A pair of distinct points has a recurring real gap if their difference is an atom of $`\gamma`$. Both notions use random component data. In the mean over components $`\sigma`$ is just $`c\,d\xi`$ and the nonzero gaps have measure $`c^2\,ds`$.

## 2. Results

**Theorem 1.** There is a finite measure $`\Lambda`$ on $`(0,c^2]`$ such that for every bounded Borel set $`I\subset(0,\infty)`$ and every nonnegative Borel function $`\Psi`$,

```math
\mathbb E\sum_{\xi\in I:\ \sigma\{\xi\}>0}
\sigma\{\xi\}\Psi(\sigma\{\xi\})
  = |I|\int\Psi\,d\Lambda.
```

The same assertion holds with the spectrum of several weighted counts together, using their matrix of peak masses and weighting by its trace, if the intensity hypotheses and projection laws include the extra marks defining the bounded weights. See [the joint version](scales.md#4-several-observations-together).

**Theorem 2.** The following events agree almost surely.

1. A peak occurs in the real component.
2. A nonzero real gap recurs.
3. Some point lies at an atom of $`\Theta=\mathbb E[X_t\mid\mathcal K]`$, where $`\mathcal K`$ is the real Kronecker factor within components, including the component itself.

In fact the actual points at atoms of $`\Theta`$ are exactly those that have a recurring real gap to some other point. Call this selection $`Y`$ and let $`Z=X-Y`$. Then $`\Theta`$ is the sum of the purely atomic conditional mean of $`Y_t`$ and the constant time intensity $`c_Z\,ds`$ of $`Z`$ in the component. These assertions are about linear count observations. An eigenfunction orthogonal to all those observations need not be detected.

**Theorem 3.** For each positive-rate [real class](../prime-hidden/profiles.md#2-real-classes-and-marking) let $`A_C`$ be the rational span of the coordinates of its drift vector in a rational basis. Group the classes into [blocks linked by change of scale](../prime-ratios/coverage.md#1-the-classes-to-be-removed). Then the spaces

```math
\sum_{C\in\mathcal B} A_C
```

of different blocks $`\mathcal B`$ have direct sum almost surely. The lattice rotations of the marked cosets are thus independent across blocks within a real ergodic component of their common stationary extension.

No coverage is assumed. For the interval covering problem these results permit one to condition on all the indicated rotations without changing the mean intensity of the remaining points $`Z`$. The independence conclusion does not cover the random lattices themselves or the choices of actual points from the candidate lists. This leaves the general obstruction to coverage open.


## 3. Proof guide

1. [Amplitudes](coefficients.md) extends the finite coordinates to all finite adèles. It uses the real ergodic components to construct a bounded linear map into a space with counting measure on the component frequencies.
2. [Separating the scales](scales.md) uses the [radial dilation theorem](../dilation-groups/spectral.md). A bounded multiplier records an amplitude at the finite origin. Alternating this multiplier with averages over just finitely many prime coordinates produces all powers of a peak in the limit. Each approximation commutes with simultaneous dilation at every remaining prime.
3. [The gap test](wiener.md) compares the two directions via broad frequency averages. The reverse implication uses [the gap frequency law](../prime-lags/README.md#2-proof).
4. [Predicted points](prediction.md) uses [tightness of the recurring classes](../prime-lags/README.md) to find countable lists of candidate times and [automatic product pairs](../prime-mixtures/README.md) to treat the complement. This gives the almost sure equivalence as well.
5. [Independence across blocks](rotations.md) uses the [rational map theorem](../prime-ratios/maps.md) and the effect of a single large prime on a real norm. A proper nonzero subspace prescribed by a relation between drift spaces would give a finite positive number multiplying by that prime, in a stationary law.


## 4. Finite checks

Run [the diagnostics](check.py) with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The tests exercise 48,960 finite projection cells, 165,240 mixed products of amplitudes, 19,656 smoothing inequalities with overlaps including 15,694 positive lower bounds, 560 minimally dependent plane triples with 2,240 relations and 8,040 real norm rescalings. These verify finite calculations. The measure, spectral and limiting arguments need separate proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
