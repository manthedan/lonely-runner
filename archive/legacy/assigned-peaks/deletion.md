# After removing individual large values

[Single large values](README.md) · [Sampling](sampling.md)

## 1. Statement

Use the exponent $`\alpha`$ of [Active Lifts Theorem 1](../active-lifts/README.md#1-results), decreasing it if needed so $`\alpha<.37`$. Take fixed $`C>3`$, $`0<\gamma<1`$ and $`0<\eta<\min(1/20,\gamma)/4`$, with

```math
H^{1/\alpha}\le N\le H^C,\qquad
H^\gamma\le M\le H,\qquad 1\le h\le H.
```

Write $`Y=Nh,\ X=YM,\ K=hM^2`$. Let $`V\subset[Y/2,Y]`$ have at most $`N`$ positive integer labels and satisfy (4) for some fixed $`\kappa>0`$. One may instead use the exclusion at length $`N H^{\kappa'}`$ and count $`N H^{-\kappa'}`$ for fixed $`\kappa'>0`$, by taking $`\kappa=\kappa'/C`$.

Use $`F`$ as in [Theorem 2](README.md#2-large-fourier-values) with complex coefficients. Assume $`\psi`$ smooth with common compact support away from zero and uniformly bounded derivatives of each fixed order. Put

```math
G(t)=\sum_m\psi(m/M)F(mt),\qquad
G_\xi(t)=\sum_{m:\ |F(mt)|\le H^{-\xi}}\psi(m/M)F(mt).
```

Use the same subtraction $`Z`$ for both. On each arc

```math
t=a/q+u/X\bmod1,\quad (a,q)=1,\quad
q\le h M H^\eta,\quad |u|\le H^\eta
```

take the part of $`G`$ with $`q\mid v`$. Elsewhere take $`Z=0`$. The arcs are disjoint since $`hM H^{3\eta}=o(N)`$.

**Corollary 4.** For some fixed $`\xi_*>0`$ and every fixed $`0<\xi\le\xi_*`$, there exists a fixed $`c>0`$ with

```math
\Pr\{|G_\xi(t)-Z(t)|\ge H^{-c}\}
  \le H^{-c} M/N \tag{6}
```

eventually. One can take $`c`$ uniformly if $`\xi`$ is bounded below by a given positive constant. No bound on additive energy is assumed. The conclusion controls the measure at one threshold. The third moment after restoring the removed values requires separate estimates.

More generally the multiplier terms in $`G`$ may be multiplied by measurable functions of $`m,t`$ with uniformly subpower absolute bounds, equal to one for $`|F(mt)|<H^{-\xi_*}`$ and zero for $`|F(mt)|>H^{-\xi}`$. In this version let $`G_\xi`$ denote the resulting sum, again subtracting the original $`Z`$.

## 2. Rational assignments

First the full residual $`G-Z`$ cannot have magnitude $`\gtrsim1`$ on a rational assignment in the sense of (2), of measure $`\gtrsim K/X`$ and cost $`\lesssim K`$. This is [Wiener Cubics Residual §3](../wiener-cubics/residual.md#3-rational-assignments). We record the hypotheses used there. The degree restriction on $`M`$ is a fixed positive lower exponent and the angular comparisons follow from $`N\ge H^{5/2+1/20}`$. We have the required exclusion of translated progressions by (4). The argument in that section uses this exclusion and applies independently of the energy and Fourier norm assumptions elsewhere in the cited chapter. Divide coefficients by a common subpower bound as needed, and reduce the assigning fractions to lowest terms. The denominators after reduction still have total cost $`\lesssim K`$ by the divisor bound since the new denominators divide the old ones. Split into dyadic bands of denominators and offsets as there.

By [the square bound after subtraction](../raw-center-tail/fourier.md#1-the-subtraction) we have $`\int|G-Z|^2\lesssim M/N`$. Consequently for some fixed $`d>0`$,

```math
\mathcal A(\{|G-Z|\ge H^{-d}\};X,K)
  \lesssim H^{-d}. \tag{7}
```

Indeed failure for $`d`$ tending to zero gives a sequence where the event has measure $`\lesssim K/X`$ but the assignment ratio is $`\gtrsim1`$. This yields a family with cost $`\lesssim K`$ covering $`\gtrsim K/X`$ measure of the event. Choosing a witnessing assignment per covered angle, then splitting denominators and offsets as above, contradicts the preceding exclusion. All diagonal choices with varying tests may keep the fixed derivative bounds. For exponents independent of these bounds, on the $`j`$th sequence take $`H`$ so large that the bounds through order $`j`$ are at most $`H^{1/j}`$ and divide $`\psi`$ by $`H^{1/j}`$, preserving the contradiction.

By (5) the set where $`G_\xi`$ may differ from $`G`$ has assignment ratio $`\lesssim H^{-d'}`$ for some fixed $`d'>0`$ if $`\xi_*`$ is sufficiently small. Indeed the event requires at least one $`|F(mt)|\ge H^{-\xi_*}`$ on the support and $`H\le N`$. The scales satisfy (1). Thus any measurable set $`S`$ with $`|G_\xi-Z|\gtrsim1`$ throughout has a power saving in its assignment ratio by (7) and subadditivity. This also applies to the general measurable removal rule of §1.

## 3. Sampling the remaining multipliers

Suppose (6) fails, taking $`c`$ tending to zero and $`\xi`$ bounded below by a fixed positive constant. Thus we have a sequence of sets $`S`$ as above with $`|S|\gtrsim K/X`$. On a subset still of this measure we have $`|G_\xi|\gtrsim1`$. Indeed otherwise we could retain this measure with $`|Z|\gtrsim1`$. On the subtraction arc, [the Poisson estimate for $`Z`$](../wiener-cubics/residual.md#3-rational-assignments) is, for each fixed $`j`$,

```math
|Z|\lesssim M\mu_q(1+|u|)^{-j},\quad
\mu_q=N^{-1}\#\{v\in V:q\mid v\},\quad
q\mu_q\le h,\qquad \sum_q\mu_q\lesssim1.
```

Hence $`|u|\lesssim1`$ and $`q\lesssim h M`$ with $`\lesssim M`$ choices of $`q`$. These arcs have cost $`\lesssim K`$, impossible on such a measure by §2.

In $`G_\xi`$ take one sign of multiplier and a dyadic range $`|F(mt)|\asymp1/\ell`$ contributing $`\gtrsim1`$ in absolute values on a subset of measure $`\gtrsim K/X`$, with the same sign and range across that subset. This is possible since values below $`H^{-3}`$ contribute negligibly. Thus

```math
H^\xi\lesssim\ell\lesssim M,
```

and at each angle of this subset there are $`\gtrsim\ell`$ distinct multipliers of that sign with $`|F(mt)|\gtrsim1/\ell`$.

The subset retains the assignment bound by monotonicity. Since $`K\ge H^{2\gamma}\ge N^{2\gamma/C}`$, [Lemma 3](sampling.md) supplies $`\asymp_*K`$ spaced rows satisfying the discrete assignment bound with a fixed exponent. Reflect rows if the chosen sign was negative, preserving this bound.

For bins $`B`$ of an equal partition of width comparable to $`1/Y`$, the one-dimensional supremum estimate on each interval gives

```math
\sum_B\sup_{s\in B}|F(s)|^2
  \ll Y\int_{\mathbb T}(|F|^2+Y^{-2}|F'|^2)
  \lesssim h
```

by Parseval. Thus all images in use lie in $`\lesssim h\ell^2`$ bins. This contradicts [Active Lifts Theorem 1](../active-lifts/README.md#1-results) with $`P=M`$ since $`\ell`$ grows by a fixed power. This proves the corollary.
