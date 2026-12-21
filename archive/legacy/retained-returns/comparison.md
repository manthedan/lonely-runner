# From retained intervals to the rational grid

[Main results and proof index](README.md)

## 1. Two-time comparison

Continue with [the notation and estimates for masked hits](masks.md). All retained outside tests use [the thinned masks](credit.md#3-the-masks-to-count-at-a-rational-approximation) on $`cO`$. Write $`\delta>0`$ for a small absolute constant and use $`\delta_0<\delta/2`$ in the charge test there. Let $`F(t)`$ be the indicator of an **ordinary** miss of $`C`$ in normalized time $`t`$, and put

```math
O=W_r\cup W_f,\quad
M=\frac2N\sum_{v\in O}\beta_v\le1+\delta,\qquad
S(h)=\sum_{v\in O}\beta_v\min(vh,2/N).
```

The upper bound on $`M`$ holds for large $`N`$ by the charge estimate. The event $`Z_h`$ requires a retained interval of some speed in $`cO`$ covering both $`T`$ and $`T+h/c`$, with the same real center. Suppose along a subsequence that $`\mathbb E F`$ is bounded below by a positive constant.

Use the decision $`B`$ of [the conditioning argument](masks.md#3-conditioning-on-avoidance) with restriction on $`t`$ given by $`F(t)=1`$, exclusion of the exceptional set there and $`\sum_z c_{z,0}(t)\le K`$. By (5), the latter condition excludes measure at most $`2/K`$. Take $`K`$ fixed sufficiently large along the subsequence, so the remaining set has measure at least $`1/K`$. Use $`B_h`$ requiring $`B`$ at both times. For this $`K`$ and each fixed $`\lambda>0`$ sufficiently small, $`\Pr(B)\gg_K1`$. By (7) and the [narrowed far estimate](../weighted-returns/far.md#4-narrowing-with-fixed-masks) as explained in [§1 on averaged masks](masks.md#1-averages-over-the-lifts),

```math
\Pr(B_h\cap Z_h)
  \le (M-S(h))\Pr(B_h)+O(\lambda^{1/4})+o_{K,\lambda}(1).
\tag{9}
```

For the far term average $`j`$ and test at normalized midpoint $`t+m'\vartheta+h/2`$, substituting $`t=x-h/2`$ into the decision $`B_h`$ in the midpoint variable $`x`$. Its ideal integral is $`\Pr(B_h)+o_{K,\lambda}(1)`$ by the interval sieve. All estimates are uniform in $`h`$. Thus we may send $`\lambda\to0`$ sufficiently slowly to make the total error $`o(1)`$ and retain $`\Pr(B)\ge e^{-4K}/(2K)`$.

On $`B`$, except with probability $`o(1)`$, there is an actual hit from $`cO`$ with the thinned masks. Indeed $`U`$ with its original masks almost covers, discarded speeds cost $`o(1)`$ and the approximated ordinary core misses. The additional deletions cost $`O(b\lambda)+o(1)`$ before sending $`\lambda`$ to zero, by [the estimate for removed tests](../weighted-returns/comparison.md#2-the-tests-removed-because-of-core-speeds). To see this with arbitrary masks, at any projected center $`z`$ of a removed hit at $`v`$ the corresponding $`u\le bv`$ in the core satisfies $`u z\in\mathbb Z`$, since $`u r_v`$ and $`uj`$ are integral. Also $`|t-z|\le b/(Nu)`$ up to the shift error. Heavy centers at $`t`$ are excluded up to negligible error. For each possible light center the probability of any match is at most $`(1+A/H)\lambda`$ by counting residues. The number of possible centers of the indicated core speeds integrates to at most $`2b`$. This proves the cost estimate without a condition on the lift $`j`$. Translation invariance under $`(t,j)\mapsto(\{t+h\},j+\lfloor t+h\rfloor\bmod c)`$ yields such hits at both times on $`B_h`$ up to error $`o(1)`$.

Taking $`h=0`$ in (9) shows $`M\ge1-o(1)`$, hence $`|C|\le(1/2+o(1))N`$. The [common-start bound](../torus-lines/README.md#the-direction-that-almost-covers) now gives an absolute positive lower bound on $`\mathbb E F`$. We may restart with an absolute $`K`$, obtaining $`\Pr(B)\ge b_0>0`$ with an absolute $`b_0`$.

Let $`K_h`$ count retained intervals from $`cO`$ containing exactly one of the two actual times. Whenever both times have such outside hits and $`Z_h`$ fails, $`K_h\ge2`$. Thus

```math
(S(h)-\delta)\Pr(B_h)\le
  \tfrac12\mathbb E K_h(K_h-1)+o(1).
```

The [product bound](../uniform-turnover/product.md) on the **original** list $`cO`$ with masks fixed gives, for every $`a>0`$,

```math
\mathbb E_{h\in[a,2a]}\mathbb E K_h(K_h-1)
  \ll S(a)(S(a)^\gamma+N^{-\gamma}),
  \qquad \gamma=1/10000.
```

Actual time is uniform modulo one and the original displacement varies from $`a/c`$ to $`2a/c`$, giving exactly the sum $`S(a)`$.

Fix an integer $`l>2/b_0`$. For $`0<\delta<1/4`$ take $`a>0`$ with $`S(a)=2\delta`$ by continuity and saturation at $`M`$. Average on $`h\in[a,2a]`$. For every integer $`1\le i<l`$ we have $`2\delta\le S(ia)\le2l\delta`$ by monotonicity and concavity, hence

```math
\mathbb E_h\Pr(B_{ih})\ll(2l\delta)^\gamma+o(1).
```

But repetitions of $`B`$ at the times $`t,t+h,\ldots,t+(l-1)h`$, keeping the integer shift fixed and using periodicity in $`t`$, have mean count at least $`lb_0`$. An ordered pair of occurrences with forward displacement $`ih`$ has probability at most $`\Pr(B_{ih})`$ by definition. For the count $`Z`$ of occurrences, $`Z(Z-1)\ge2(Z-1)`$ gives

```math
2(lb_0-1)\le 2\sum_{i=1}^{l-1}(l-i)\mathbb E_h\Pr(B_{ih})
  \ll l^2(2l\delta)^\gamma+o(1).
```

This is impossible for a sufficiently small absolute $`\delta`$ fixed before taking the limit. Consequently the ordinary core almost covers.

## 2. A rational direction

Apply the [integer lift](../period-grid/transfer.md#4-the-integer-lift) on $`C`$. To recall the argument, $`a'_v=v r_v`$ is integral there and

```math
|vD\alpha-a'_v|\le D/(NH^*Y^2)\le1/N.
```

Thus the forms $`v t+a'_v x`$ almost cover the two-torus at tolerance $`1/N`$ since replacing $`a'_v`$ by $`vD\alpha`$ costs at most $`2D/(H^*Y^2)=o(1)`$ in measure. Here $`x,t`$ are independent uniform variables on $`[0,1)`$. By the [torus theorem](../torus-lines/README.md#the-direction-that-almost-covers), on a line of rows still almost covering, $`a'_v=vD r'`$ for a common rational $`r'`$. The first coordinates of those rows almost cover, by the uniformity of a nonzero primitive form and its nonzero first coefficient times a uniform time. In particular there are at least $`m`$ rows on the line.

## 3. Fixed constants and the original masks

Use [the final grid argument](../weighted-returns/normalization.md#3-using-one-rational-direction), with the following precise identifications. The reduced list $`W`$ in that argument is the list $`W`$ here. All bounds there on the resulting denominator and on $`B_*|\theta-r|`$, where $`r=r'/c`$, follow from the same estimates on $`v\in U=cW`$ proved in [the reduction](remainder.md#1-two-gaps). Therefore for every $`0\le\rho\le1/(NX)`$, each $`w\in U`$ with $`\|w\theta\|\le\rho`$ satisfies

```math
wr\in\mathbb Z,\qquad |w(\theta-r)|\le\rho.
```

Choose an absolute $`\tau>0`$ such that the mean retained count on $`U`$ is at least $`1+\tau`$ eventually. This is possible by the [two consecutive values result](../uniform-turnover/README.md#3-the-number-of-occupied-intervals), which applies to the original masks since they almost cover on $`U`$. For the theorem, take $`0<\delta<\min(\delta_0/2,\tau/4)`$ below half the allowance in the [simultaneous theorem for this charge](credit.md#1-simultaneous-restrictions). This $`\delta`$ may be smaller than the auxiliary constant of §1.

Suppose the [upper inclusion and success bounds](README.md) with these constants had no fixed $`K,\eta`$. Take counterexamples with $`K=i!`$, $`\eta=1/i`$ and $`\log\log N>K^2`$ along $`i\to\infty`$. Then $`X=(\log N)^K`$ has the required growth. Put $`\alpha=c\theta`$ and $`T_0=U\cap T_\rho(\theta)`$. By [restriction](credit.md#2-restriction-to-the-smaller-list),

```math
C_b(f|_U,T_0)\le1+\delta+o(1).
```

Increasing the tolerance to $`1/(NX)`$ can only decrease this charge, so the line exists by §§1–2. All speeds in $`T_0`$ satisfy the exact conclusion above. Since $`M_f(U)\ge1+\tau`$ and $`M_f(U)\le C_b(f|_U,T_0)+b M(T_0)`$, we have $`M(T_0)\ge\tau/(2b)`$ eventually. This gives at least $`\tau N/(4b)`$ speeds. With the stronger hypothesis $`M_f(V\setminus T_\rho(\theta))\le1+\delta`$ we directly have $`M_f(T_0)\ge\tau/2`$.

Writing $`s=\operatorname{den}(r)`$, the charge on $`U`$ for $`s\mid w`$ is at most $`1+\delta+o(1)`$ because the multiples include $`T_0`$. The same holds for $`w\le\rho/|\theta-r|`$ when $`\theta\ne r`$, in which case $`\rho>0`$. Apply the simultaneous theorem on $`U`$ with losses $`\lfloor\sqrt i\rfloor!`$ for the divisor and $`i`$ for this size bound, using the maximum speed as a vacuous cutoff if $`\theta=r`$. At least $`m`$ speeds survive since the result almost covers in the ordinary sense. As in [the fixed-constant argument](../weighted-returns/normalization.md#4-the-upper-inclusion-at-fixed-constants), this yields

```math
s\mid Kg_*,\qquad B_*|\theta-r|\le i\rho,
```

and $`r`$ is the unique nearest grid point. This contradicts the chosen counterexamples. The lower inclusion follows directly by the [ordinary lower inclusion](../uniform-turnover/grid.md#3-the-reverse-inclusion), since failing on at most $`N-m`$ speeds costs at most $`2(N-m)/N`$ in retained mass.
