# Identifying the constants

[Results](README.md) · [Short vectors](short.md)

## 1. Dual rows

We use the [Euclidean coordinates of the statement](README.md#1-the-lattices). For each fixed integer $`m\ge1`$ let $`0\le h(\omega,w)\le1`$ be a test in the [allowed field](../phase-returns/scaling.md#1-allowed-tests) on components and rows. Suppose for each component that on $`\Gamma^*`$ it depends on the row only modulo $`m\Gamma^*`$. Write $`\bar h`$ for its componentwise average over those $`m^r`$ residues. We prove

```math
\mathbb E\left[1_E\sum_{w\in\Lambda^*\setminus\{0\}}
  h(\omega,w) f(w)\right]
  =\mathbb E[1_E\bar h\Delta]\int f. \tag{3}
```

For example one can prescribe returns at any fixed list of [regular primes](../phase-returns/README.md#2-results), using also an indicator of their regularity. Those tests are allowed by the cited field description. On that event the all-return residue fraction is exactly the reciprocal of the product of the primes by the Chinese remainder theorem.

In our coordinates $`\|b_w\|_2`$ belongs to the allowed field since it is the root mean square of $`b_w`$ on the original body. The row multiplies by $`p`$ as the body divides by $`p`$ under the transformations defining the field outside the users of the real place. Also the original hidden dual norm $`\sup_{K_\infty}|b_w|`$ is bounded by $`2^r\|b_w\|_2`$. Indeed on a copy of the body shrunk by $`1/4`$ toward a maximizer the functional is at least half its supremum by symmetry and convexity.

Fix a ball $`D`$ about zero in the last $`r-1`$ coordinates, of positive radius $`R`$. First count rows with $`\xi_w\in(0,t]`$ and $`b_w\in D`$. Require also $`a_B>\delta`$ at a fixed $`B\ge 2^{r+1}R`$ with $`B\ge1`$ and some $`\delta>0`$. The expectation is exactly proportional to $`t`$ by [the frequency interval result](../phase-returns/README.md#2-results), using the component and row tests.

At a fixed lattice, in any one residue class of $`m\Lambda^*`$ the count divided by $`t`$ tends as $`t\to\infty`$ to

```math
\Delta\,|D|/m^r. \tag{4}
```

Indeed the unit flow in the first coordinate is equidistributed in the torus modulo $`m\Lambda^*`$. Every nonconstant character averages to zero directly since no nonzero vector of $`\Lambda/m`$ has vanishing first coordinate. Trigonometric approximation and then continuous upper and lower approximation give convergence for bounded functions continuous off a Haar null set. Apply it to the periodization of the indicator of $`[0,1)\times D`$ with the appropriate shift. Integrating along a segment of length $`t`$ counts the required rows with error bounded by their number in two end strips of bounded length. Each such number is bounded at the fixed lattice by spacing. The periodization has integral $`|D|\Delta/m^r`$ for Haar probability, proving (4).

The normalized count for $`t\ge1`$ is bounded by twice the number of rows in $`[-1,1]\times 2D`$. Indeed split the interval into unit strips and subtract one point in each nonempty strip. With the overlap cut this majorant is integrable by the frequency interval result, counting zero separately. Hence (4) gives (3) on the cut for interval times ball tests. This proves the integrability assertion of Theorem 1 as well, by using $`B=1`$ and a small enough ball. Reflection of rows, replacing $`h(\omega,w)`$ by $`h(\omega,-w)`$, gives negative intervals. Increasing to all components by $`\delta\downarrow0`$ removes the cut since $`a_B>0`$ almost surely. On each restriction $`a_1>\delta'`$ both sides are locally finite. Uniqueness of measures in the variables $`(\xi_w,\|b_w\|_2)`$ therefore proves (3) for arbitrary nonnegative tests as stated, by exhaustion.

## 2. Original vectors

First restrict to $`E\subseteq\{a_1>\delta\}`$ as above. Use

```math
g_{\alpha,\beta}(x,y)=
  \exp(-\pi\alpha x^2-\pi\beta\|y\|_2^2)
  \qquad(\alpha,\beta>0).
```

Write $`g=g_{\alpha,\beta}`$. Gaussian Poisson summation gives

```math
\Delta\sum_{v\in\Lambda}g(v)=
  \sum_{w\in\Lambda^*}\widehat g(w).
```

Here the Fourier transform with negative sign and factor $`2\pi`$ is $`(\int g)g_{1/\alpha,1/\beta}`$.

On the right the nonzero rows contribute $`\mathbb E[1_E\Delta]`$ after restriction and expectation by (3), exactly canceling the zero vector on the left. The zero row on the right gives $`\Pr(E)\int g`$, proving the second line of (1) for these tests. All the expectations here are finite by the restriction.

This determines the measures of $`(x^2,\|y\|_2^2)`$. Indeed weight both by $`g_{1,1}`$ to make them finite. The identities at positive integral parameters give every monomial moment after mapping the two nonnegative variables by $`t\mapsto\exp(-\pi t)`$. Polynomials determine finite measures on the unit square. Undo the map and weight, then use the symmetry in $`x`$ of the measures after taking $`\|y\|_2`$. This gives all the stated tests. Remove the restriction by increasing limits to complete (1).
