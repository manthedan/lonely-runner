# Smoothing the direction tests

[Main results and proof index](README.md)

Use the saturated list $`V`$ with $`|V+V|\lesssim N`$ obtained in [Reduction §2](reduction.md#2-additive-growth).

**Proposition 3.** Under the contradiction hypothesis in [Reduction](reduction.md), a centered progression of rank at most two and volume $`\lesssim N`$ contains $`\gtrsim N`$ elements of $`2V-V`$.

## 1. Expanding the tests on a difference

Put $`\tau=\epsilon/20`$. Choose a common $`\delta>0`$ by [Lemma 2](reduction.md#3-large-common-divisors) for

```math
\eta=\tau/2,\qquad U\in\{V-V,2V-2V\}.
```

Now take $`0<\omega<\min(\tau,\delta)/100`$ in [Reduction §1](reduction.md#1-the-samples). Thin the points by at most a constant factor for separation $`1/Y`$ and remove the exceptions in Lemma 2. At each remaining point $`u`$ let

```math
W=\{(v,n)\in V\times\mathbb Z:|n-u v|\le R\},
  \qquad \pi_j(x)=x_2+j x_1.
```

Each of $`W,2W,2W-W`$ has size $`\asymp_*N`$ by additive growth, since at any first coordinate there are $`\lesssim1`$ possible second coordinates.

For each of the $`\gtrsim L^2`$ settings $`(m,j)`$, retain its chosen prediction $`(p,a,b)`$. By (1) there,

```math
m\sum_{x\in 2W,\ y\in W}
1_{m\mid \pi_j(x-y)}1_{p^a\mid \pi_b(x-y)}\gtrsim N^2. \tag{3}
```

Indeed each original vector in $`W`$ has at least $`|W|`$ representations as $`x-y`$. This use of $`2W`$ allows us to estimate the Fourier expansion by squares while preserving a translate of $`V`$ in the sumset $`2V-V`$.

Expand $`m1_{m\mid z}`$ as $`\sum_{0\le k<m}e(k z/m)`$. Call the reduced denominator of $`k/m`$ its conductor. For fixed $`(p,a,b)`$ and $`U=W`$ or $`2W`$ put

```math
H_U(m,j)=
  \sum_{\substack{0\le k<m\\ m/\gcd(k,m)>N^\tau}}
\sum_{w\bmod p^a}
  \left|\sum_{\substack{x\in U\\\pi_b(x)\equiv w\bmod p^a}}
e(k\pi_j(x)/m)\right|^2.
```

By Cauchy the absolute contribution of these conductors to (3) is at most $`\sqrt{H_W H_{2W}}`$.

## 2. Discarding the large conductors

Choose a common upper bound $`L_+\asymp_*L`$ for the original $`m`$. Then

```math
\sum_{m\le L_+}\sum_{j\bmod m} H_U(m,j)
  \lesssim L^2\sum_{x,x'\in U}
\sum_{\substack{N^\tau<d\le L_+\\ d\mid x_1-x'_1}}
  \frac{\gcd(d,x_2-x'_2)}d. \tag{4}
```

Indeed for each $`d\mid m`$, the frequencies of conductor $`d`$ use all units modulo $`d`$. Summing over $`j`$ imposes $`d\mid x_1-x'_1`$ with factor $`m`$. The remaining sum is a Ramanujan sum at $`x_2-x'_2`$, bounded in modulus by $`\gcd(d,x_2-x'_2)`$ by the prime power formula. Drop the common residue restriction at $`p^a`$ after taking this bound. Summing $`m`$ over multiples of $`d`$ costs $`O(L_+^2/d)`$.

Pairs with $`x_1=x'_1`$ contribute $`\lesssim NL`$ inside the outer factor $`L^2`$. For other pairs the number of possible $`d`$ is $`\lesssim1`$. Each ratio on the right is at most $`N^{-\tau/2}`$ unless the difference has content at least $`N^{\tau/2}`$. There are at most $`N^{1-\delta}`$ such differences by our choice of $`u`$, since $`4R\le N^\delta`$ eventually, and each has $`\lesssim N`$ representations. This bounds (4) by

```math
\lesssim L^2 N^2 (L/N+N^{-\tau/2}+N^{-\delta}).
```

Multiply by $`O(P^3)`$ to allow all predictions. The result saves a fixed power over $`L^2N^2`$. Hence we retain $`\gtrsim L^2`$ settings at which (3) holds with the sum restricted to conductors $`d\le N^\tau`$.

## 3. A small modulus at each setting

For each such $`d\mid m`$ the contribution on a single pair is the Ramanujan sum at $`\pi_j(x-y)`$ times the extra congruence indicator. Use the elementary upper bound

```math
\left|\sum_{k\bmod d}^{*}e(k z/d)\right|
  \le\sum_{\substack{s\mid d\\s\mid z}}s,
```

where the star takes units. By the divisor bound and (3), at some $`s\mid m`$, $`s\le N^\tau`$, there are $`\gtrsim N^2/s`$ pairs with both $`s\mid\pi_j(x-y)`$ and $`p^a\mid\pi_b(x-y)`$. Each difference has $`\lesssim N`$ representations. Thus we have $`\gtrsim N/s`$ distinct $`z\in2W-W`$ satisfying

```math
s\mid\pi_j(z),\qquad p^a\mid\pi_b(z),
  \qquad \nu_p(s)<a\le2. \tag{5}
```

Select a common dyadic band $`D\le s<2D`$ retaining $`\gtrsim L^2`$ settings at each of $`\gtrsim h`$ points. There were at most $`\lesssim (L/D)^2`$ original settings per $`(s,j\bmod s)`$ by counting multiples and lifts. Keep just one prediction per such reduced setting. This gives $`\gtrsim D^2`$ settings and $`\gtrsim ND`$ incidences in (5) at each point. Here $`1\le D\le N^\tau`$.

## 4. Predicting an extra digit

For a fixed nonzero $`z`$ of content $`c`$, at most $`\gcd(s,c)`$ residues of $`j`$ modulo $`s`$ work in (5). Summing over $`s`$ costs $`\lesssim D`$ by the divisor bound on $`c`$. Vectors with $`z_1=0`$ cost $`\lesssim D^2`$ incidences altogether, negligible. Apply Lemma 2 again to $`U=2V-V`$, now with threshold $`\eta\downarrow0`$ sufficiently slowly, after fixing $`\omega`$. We may retain $`\gtrsim h`$ points with $`\gtrsim ND`$ incidences of subpower content at each. Indeed, for each fixed $`\eta`$ the exceptional points are negligible and other points lose $`\lesssim DN^{1-\delta}`$ incidences to contents $`\ge N^\eta`$, using $`3R\le N^\delta`$ eventually.

Fix $`c`$ and $`g=\gcd(c,s)`$ separately at each retained point, retaining $`\gtrsim ND`$ incidences. Write $`x=z/c`$, $`q=s/g`$. Then $`p\nmid c`$ since $`p\ge N^\omega`$. We have

```math
q\mid\pi_j(x),\qquad p^a\mid\pi_b(x),\qquad a>\nu_p(q).
```

Primitivity gives $`\gcd(x_1,pq)=1`$. At a given $`q\asymp_*D`$ and direction $`j\bmod q`$ there are at most $`g\lesssim1`$ tests $`(p,a,b)`$, from lifting $`j`$ to modulus $`s`$. Thus [Joint Large Values, Prediction §1](../joint-large-values/prediction.md#1-primitive-components) applies with $`D`$ replacing its $`L`$. The decomposition only needs the displayed strict inequality for $`a`$.

This gives the bounds (8) and the hypothesis (9) of [Cluster Heights, Prediction §1](../cluster-heights/prediction.md#1-parameters-and-conclusion) on some common dyadic band $`J\lesssim D`$ at $`\gtrsim h`$ points. In detail, for each vector sum the signed contributions from the dyadic bands over compatible predictions, before taking absolute values. Their sum is the nonnegative incidence count divided by $`D`$. It sums to $`\gtrsim N`$ over $`\lesssim N`$ vectors. As the bound per vector per band is $`\lesssim1`$ by (8), this gives (9) by pigeonholing.

The parallelogram $`|x_1|\le3Y`$, $`|x_2-u x_1|\le3R`$ has area $`\lesssim N^{1+\beta}`$ with $`\beta=1-\epsilon`$. If $`j_*=[J]>0`$, the proof of that prediction lemma applies unchanged. Its only use of $`\beta<2/3`$ is to choose in its (10) a fixed integer $`k`$ with $`\beta<kt<1`$ for $`t=j_*`$ and $`t=j_*+r\omega`$, $`r=1,2`$. Here $`0<t\le\tau+2\omega<\epsilon`$, so take $`k=\lfloor\beta/t\rfloor+1`$. Thus $`J\lesssim1`$.

By [Prediction §2](../joint-large-values/prediction.md#2-small-components), some fixed $`(p,a,b)`$ per point is compatible with $`\gtrsim N`$ vectors. Hence at $`\gtrsim h`$ separated points $`u`$ we have

```math
\|z_1(u+b)/p\|\lesssim1/P
  \qquad\text{for }\gtrsim N\text{ labels }z_1\in2V-V.
```

Use [the centered row inverse](../joint-large-values/transfer.md#2-a-version-of-the-row-inverse) with $`3Y`$ in place of $`Y`$. Its [weight hypotheses](../spectral-rows/README.md#1-statement) allow signed integer locations, with the indicator of $`2V-V`$ divided by $`\max(1,|2V-V|/N)\lesssim1`$. This proves Proposition 3.
