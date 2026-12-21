# Neighbors at the left endpoint

[Overview](README.md) · [New short vectors](extensions.md)

Use the marked process and one chosen color, or a group of colors controlled by one lattice as specified below. Call the other points the complement. Their intensity per unit time is $`c`$, and their total mean interval length per unit time is $`m_0=1+v`$. Use constants $`0<a_0\le b_0`$ such that the interval length $`\ell_i=2/x_i`$ of every point belongs to $`[a_0,b_0]`$. Write

```math
Z(t)=\sum_{i\text{ in the complement}}
1_{\{L_i\le t\le R_i\}},\qquad
L_i=s_i-\ell_i/2,\quad R_i=s_i+\ell_i/2.
```

In each real component put $`G=\Pr(Z(0)=0)`$ and $`O=\mathbb E (Z(0)-1)_+`$. Since the first intensity is fixed in every component,

```math
O=v+G. \tag{8}
```

## 1. The gap and overlap calculation

Assume that, whenever the ordinary real lattice $`\Gamma`$ of one selected color has a nonzero vector of length below $`\epsilon_0`$, the component satisfies

```math
G\le\gamma. \tag{9}
```

All the bounds below are at fixed component restrictions as in [the data](lattice.md#1-the-data-in-a-real-component), so $`\epsilon_0`$ need only be a positive constant on this restriction.

Fix $`0<\delta<a_0/2`$. For each $`0\le t<a_0`$, call a complement root $`i`$ successful if a different complement interval $`j`$ satisfies

```math
L_i-\delta\le R_j\le L_i+t. \tag{10}
```

Select just one such $`j`$ by earliest right endpoint. All centers are distinct and starts are distinct, as are endpoints, by the factorial pair law and countable exhaustion. The rule is translation equivariant. Denote the count of successful roots per unit time in a component by $`C(t)`$, using expectation.

The component satisfies

```math
O\ \ge\ \int_0^{a_0}
  \left(c-G/\delta-C(t)\right)_+\,dt. \tag{11}
```

To prove this, roots with the entire interval $`(L_i-\delta,L_i)`$ uncovered by the complement have rate at most $`G/\delta`$. Indeed these open intervals are disjoint since each root interval has length exceeding $`\delta`$. At any other unsuccessful root, there is an interval starting strictly earlier and covering $`L_i+t`$. In fact an interval covering a left point ends beyond $`L_i+t`$ by failure of (10). At each real time $`s`$, among all complement intervals covering $`s`$, the earliest starting one cannot have this property at $`t=s-L_i`$. Hence at most $`(Z(s)-1)_+`$ of these intervals have the property. Integrate over time and take expectation to prove (11). Here and below the expected rates per unit endpoint time and per unit center time agree by stationarity, or by counting over long windows and bounding the two ends.

A second observation applies to any selected roots which have a complement neighbor with **earlier center** at distance at most $`D<a_0/2`$. They have rate at most

```math
\frac{O}{a_0-2D}. \tag{12}
```

Indeed throughout the central segment of each such root of length $`a_0-2D`$ its neighbor also covers. At each instant the earliest center of the covering intervals cannot be counted, proving the bound as before.

## 2. Testing the chosen pair at primes

Take $`u<\epsilon_0`$ and the logarithmic average and masses from [the lattice estimates](extensions.md#1-three-lattice-estimates). For an observation $`F`$ on components use the probability average

```math
\langle F\rangle_u=
  \frac{\displaystyle\mathcal A_u
  \frac{\mathbb E 1_{A_\epsilon} F}{B(\epsilon)}}
{\displaystyle\mathcal A_u
  \frac{\Pr(A_\epsilon)}{B(\epsilon)}}.
```

By (4) the denominator tends to one as $`u\downarrow0`$. We claim that for every fixed $`t,\delta`$ as in §1,

```math
\limsup_{u\downarrow0}\langle C(t)\rangle_u
  \le c^2(t+\delta)+\frac{v+\gamma}{a_0}. \tag{13}
```

Insert the sum of agreements of the chosen pair at primes $`q\le X`$, divided by $`L(X)`$. Its insertion costs $`o(1)`$ as $`X\to\infty`$ at fixed $`u`$, since the test is bounded and chosen pairs are dominated by all pairs in the compact gap range. Use the same Haar second moment as for (7).

For the part where some short vector fails agreement, namely $`E_{q,\epsilon}`$ of (7), use that bound, dropping the choice of neighbor. In the notation of (7) the range is

```math
-(\ell_i+\ell_j)/2-\delta\le s_j-s_i
  \le -(\ell_i+\ell_j)/2+t
```

for complement points. Thus $`C_I=c^2(t+\delta)`$, accounting for the first term in (13).

For all remaining contributions to $`A_\epsilon`$ there is a nonzero vector of length below $`\epsilon`$ with physical finite coordinate divisible by $`q`$. Project the chosen pair to its common residue modulo $`q`$. By [the chosen-root bound](lattice.md#3-change-of-scale-for-ordered-pairs) with ratio $`1/q`$, we may count roots in the ordinary target. The target lattice has a nonzero vector in the ball of radius $`\epsilon`$ compressed by $`q`$ in the physical coordinate. Indeed the vector survives in $`H_q`$ and transforms by $`D(1/q)`$. This implies (9) in the target. Also the transformed partner has earlier center by (10) and $`t<a_0`$. Its distance is at most $`D_q=(b_0+\delta)/q`$.

Consequently the count for this prime, before dividing by $`B(\epsilon)`$, is at most

```math
\frac{B(\epsilon)}q\cdot
  \frac{v+\gamma}{a_0-2D_q}
```

by (12), (8) and the compressed-ball probability from §1 of the lattice estimates. This holds for all sufficiently large primes. The finitely many other primes have zero limiting contribution at fixed $`u`$. Sum over the primes, divide by $`L(X)`$ and take the limits as specified to get (13).

## 3. The numerical inequality

Average (11) using $`\langle\cdot\rangle_u`$, recalling $`O\le v+\gamma`$ on the event in the average. Use convexity of the positive part, then Fatou's lemma as $`u\downarrow0`$ and (13). We obtain

```math
v+\gamma \ \ge\
\int_0^{a_0}\left(c-\frac{\gamma}{\delta}
  -c^2(t+\delta)-\frac{v+\gamma}{a_0}\right)_+dt. \tag{14}
```

When (9) is available for arbitrarily small $`\gamma>0`$ with unchanged $`v,c,a_0,b_0`$, (8) gives $`v\ge0`$. Take $`\gamma\downarrow0`$ and then $`\delta\downarrow0`$. With $`z=a_0c`$, this proves

```math
v\ge\int_0^1 (z-v-z^2 t)_+\,dt. \tag{15}
```

Put $`\theta=a_0/b_0`$ and let $`\kappa`$ be the positive solution of $`2\kappa(1+\kappa)^2=1`$. We claim $`v\ge\kappa\theta`$. Otherwise $`z\ge\theta(1+v)`$ gives

```math
v/z < \frac{\kappa}{1+v}\le\kappa<1/3.
```

If $`z-v>z^2`$ then (15) gives $`v\ge z-v-z^2/2>(z-v)/2`$, impossible. In the other case the integral is the area of a triangle, so

```math
v\ \ge\ \frac12(1-v/z)^2
  > \frac12(1-\kappa/(1+v))^2.
```

The rightmost expression equals $`\kappa`$ at $`v=\kappa`$ and has derivative bounded above by $`\kappa<1`$ on $`v\ge0`$. This contradicts $`v<\kappa`$ and proves the claim.
