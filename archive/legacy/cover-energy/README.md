# Covering costs and fourth moments in a graph of prime multiples

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Consider many points of the circle with many prime multiples in a short list of bins. A simultaneous rational approximation to the points gives a family of rational values at the bins. We count these values before and after one more multiplication. This improves [the covering bound of Rectangles](../rectangles/covers.md#1-distinct-denominators-at-a-bin) and, by testing a positive majorant against a convolution of the original test, also improves the fourth moment bound. At a second level of multiplication the fourth moment can reach the order of the zero frequency alone.

## 1. Graph and covers

Let $`P\to\infty`$ and allow uniform factors $`P^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$. All sizes are polynomial in $`P`$ and we may take subsequences. Write $`\|\cdot\|`$ for distance to the nearest integer. On $`\mathbb T=\mathbb R/\mathbb Z`$ a list at resolution $`X`$ has mutual distances $`\gtrsim1/X`$. Use fixed exponents

```math
\begin{gathered}
0<\beta<1,\qquad 0\le t<1-\beta/2,\qquad
\max(\beta,2t)<k<3+\beta,\\
K\asymp_*P^k,\quad \ell\asymp_*P^{1-t},\quad
R=K(\ell/P)^2,\qquad Y\asymp_*K P^{1-\beta},\qquad X=P Y.
\end{gathered}
```

Take $`\asymp_*K`$ rows $`x`$ at resolution $`X`$ and $`\lesssim R`$ bins $`b`$ at resolution $`Y`$. Each row has $`\asymp_*\ell`$ distinct prime labels $`p\asymp_*P`$, each giving one edge $`(x,p,b)`$ with $`\|p x-b\|\lesssim1/Y`$. Assume each bin receives $`\lesssim P^{1+t}`$ edges.

A **cover** uses pairs $`(d,U)`$ with $`d`$ a positive integer and $`U\ge1`$. It covers $`\gtrsim K`$ rows by arcs of radius $`U/X`$ centered at all fractions of denominator $`d`$, for all the pairs. Its cost is the sum of $`dU`$. When $`t=0`$ assume no cover of cost $`\lesssim K`$ exists even on a subsequence. For $`t>0`$ there is no initial cover assumption.

**Theorem 1.** Put

```math
\eta=\min(1-\beta,1-\beta/2-t)>0. \tag{1}
```

Every cover has cost $`\gtrsim K P^\eta`$.

Thus at $`\beta=1/3`$ this gives exponent $`2/3`$ through $`t=1/6`$, and $`5/6-t`$ thereafter. [The proof](classes.md) uses pairs at the same row and a variant of [the product classes of Rational Assignments](../rational-tags/closure.md#2-counting-classes-of-product-bins).

## 2. Fourier energy

For a measurable $`f`$ write

```math
\widehat f(n)=\int_{\mathbb T} f(y)e^{-2\pi i n y}\,dy,\qquad
E(f)=\sum_{n\in\mathbb Z}|\widehat f(n)|^4
```

using Haar probability. Set $`\alpha=R/Y\asymp_* P^{\beta-1-2t}`$. Fix any uniform subpower enlargement of the bin radius $`1/Y`$, and any threshold $`P^{1+t-o(1)}`$ for the number of edges at a bin.

**Theorem 2.** We may delete $`o(K)`$ rows so that for every measurable $`0\le f\le1`$ supported in the enlarged bins that still meet the threshold,

```math
E(f)\lesssim\alpha^3 P^{-\eta}. \tag{2}
```

The bins and the test may be chosen after deletion. The same bound holds for complex tests with $`|f|\le1`$ on this support.

[The proof](energy.md) applies to the original bin indicators without a smoothing assumption. [Two levels](products.md) treats the unrestricted multipliers of the mixed graph, where the exponent in (2) at the second level gives the fourth power of the density.

## 3. Two levels

In the graph of §1 assume also

```math
k>1+\beta,\qquad \beta<2t<1+\beta.
```

Put $`Q=Y/P`$, $`\mu=R/Q\asymp_*P^{\beta-2t}`$. Take $`\lesssim R`$ further bins $`z`$ at resolution $`Q`$ and $`\gtrsim RP`$ distinct links $`(b,r,z)`$ with

```math
r\asymp_*P\text{ prime},\qquad
\|r b-z\|\lesssim1/Q.
```

Require subpower multiplicity at given $`(r,z)`$ and $`\gtrsim P^{1+t}`$ incoming original edges at every $`b`$ used.

**Corollary 3.** We can retain $`\asymp_*R`$ further bins, each with $`\gtrsim P`$ incoming links, so that every measurable $`g`$ with $`|g|\le1`$ supported in their intervals of radius $`1/Q`$ satisfies

```math
E(g)\lesssim\mu^4. \tag{12}
```

Any prescribed common subpower enlargement of these radii is allowed. For the indicator of the union this is sharp up to subpower factors by the zero frequency and spacing.

[The proof](products.md) applies in particular to the mixed construction at $`\beta=1/3,\ 1/4\le t\le1/3,\ 8/3\le k\le3`$ when the exponent of the multiplicity at $`(r,z)`$ is zero.

## 4. Finite checks

Run with Python 3.10 or newer and assertions enabled.

```sh
python3 -IB check_energy.py
```

[The standard-library script](check_energy.py) gives [the recorded output](../../../scripts/verify_preprints.py) and tests finite parts of the arguments.

* With 5,830 original edges it checks 590 nonzero cross determinants at common bins and 768 classes of product bins. There are 78 incidences in pairwise class intersections, all with the required divisibility. Splitting at the square root of the vertex count gives 20,524 ordered pairs in the smaller classes and 18,088 in the larger ones, with maximum multiplicity one for fixed ordered vertices at the product bin.
* There are 4,996 paths of four distinct labels in the second fixture. They give 3,276 distinct endpoint and product records. Every residual is nonzero and 340 exceed the square of the reference scale in absolute value. The script checks the congruence and the strip with its explicit width.
* On the cyclic group of order 19 it checks 4,845 Fourier identities for the image majorant using formal exponents modulo 19. In 646 nonempty tests it checks the energy identity and the positive convolution comparison, with 631 strict comparisons.
* A mesh of exponents in steps of $`1/24`$ with even multiples for $`\beta`$ gives 198 class threshold checks, 89,012 band endpoint checks including 39,184 with $`b<0`$, and 4,277 second projection comparisons.

These diagnostics do not establish the limiting estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
