# A strict correlation at one time

[Main results and proof index](README.md)

The joint miss of the two groups must favor the exterior count, by an amount bounded away from zero. This remains true when the exterior mean tends to one. We prove this using the gaps for [packing](../torus-lines/packing.md#1-statement) and for [changes of retained intervals](../uniform-turnover/product.md).

## 1. The assertion

Use the [hypotheses of §1](README.md#1-statement), including the size restrictions, and fix $`\kappa>0`$. In this chapter assume also the [height representation (5)](../two-resonances/comparison.md#1-setup), with both groups nonempty. We can first make the scale change of [§2 there](../two-resonances/comparison.md#2-keeping-a-common-scale), which leaves the groups unchanged. Let $`C_i`$ count the intervals won in $`W_i`$ alone, let $`Z`$ count exterior intervals won in the original list, and put

```math
A_i=\mathbf1_{\{C_i=0\}},\qquad \mu_i=\mathbb E C_i,\qquad
\gamma_i=2|W_i|/N,\qquad \beta=\mathbb E Z.
```

Expectations are at uniform time $`t`$ modulo one. If $`\beta\le1+o(1)`$ then

```math
\liminf_N \mathbb E[(Z-\beta) A_1 A_2]>0. \tag{1}
```

Only a single time is used in the conclusion. The lower bound can be taken to depend on $`\kappa`$ alone, even if $`\beta\le1+\delta`$ for a sufficiently small $`\delta>0`$ depending on $`\kappa`$.

## 2. Shifted estimates

Let $`Z_b`$ count the individual retained exterior intervals containing both $`t`$ and $`t+b`$ for $`b\ge0`$, using real lifts at the same center. Write

```math
D_b=Z-Z_b,\qquad
S(b)=\mathbb E D_b=\sum_{v\in E}\omega_v\min(v b,2/N)
```

where $`\omega_v`$ is the fraction of centers won in $`V`$. Both $`D_b`$ and $`S(b)`$ are nondecreasing in $`b`$.

For $`i\ne j`$, take $`F_i`$ to be any fixed bounded function of a fixed finite number of translates of $`C_i`$, allowing the shifts to depend on $`N`$. We use

```math
\begin{aligned}
  \mathbb E[F_i C_j(t+a)]&=\mu_j\mathbb E F_i+o(1),\\
  \mathbb E[F_i D_b]&=S(b)\mathbb E F_i+o(1),\\
  \mathbb E[F_i D_b C_j(t+a)]&=S(b)\mu_j\mathbb E F_i+o(1).
\end{aligned} \tag{2}
```

The errors are uniform in all shifts. These are the first two [mixed estimates (5)](../three-credit/mixed.md#4-fourier-estimates), with the following details for translations.

* As in [the exterior comparison](../two-resonances/comparison.md#3-reducing-to-absolute-matches), use $`Z`$ and $`Z_b`$ separately, the latter centered at $`t+b/2`$. The phase radii of $`Z_b`$ are $`\lambda_v/N`$ for $`\lambda_v=(1-N v b/2)_+`$. Split positive $`\lambda_v`$ into intervals of a fixed mesh and use upper and lower counts on each sublist with the original masks. For fixed positive endpoints, smoothing changes constants by bounded factors. At the zero endpoint use the zero count.
* The [divisor errors](../three-credit/mixed.md#3-small-divisors-and-positive-errors) apply to independently translated counts. Indeed for subgrids at speeds $`v/d,w/e`$ the displacement grid is translated. The sum of intersection lengths is at most

```math
O\left(\frac1{N^2de}+
  \frac{\gcd(v,w)}{N\max(v,w)}\right).
```

The first term comes from the integral of the overlap and the second from its peak times $`\gcd(v/d,w/e)`$, by summing on either side of the peak. The second term is paid exactly as for equal centers there, using the same pointwise bounds on the total coefficients per speed and [the shared-center sum](../three-credit/mixed.md#2-shared-centers).
* Translation multiplies the Fourier coefficients by phases. The separation bounds here allow $`R^{o(1)}`$ losses in spacing. Work with $`R_0=R^{o(1)}`$ as in [the scale convention](../two-resonances/comparison.md#2-keeping-a-common-scale), choosing it large enough that these losses are $`R_0^{o(1)}`$. The separation in the other direction is at least $`R^{1-o(1)}`$. The resulting frequency bounds therefore still give errors tending to zero.
* For the test, squared differences under translation are bounded by a fixed multiple of the sum of squared differences for the translated counts, since they are integer valued. Thus the logarithmic moment and variation estimates used in [the replacement step](../three-credit/mixed.md#5-passing-back-to-the-counts) apply. The same is true for a clipped translate of $`C_j`$, as used in [the uniform integrability argument](../three-directions/triple.md#5-replacing-the-tests). The counts with smaller radii have bounded second moments by domination by a translate of the full count. Thus that argument applies at fixed mesh. The mesh can now be removed since the upper and lower means differ in total by at most twice its width. For the product use the proved formulas with nonnegative tests for the upper and lower families, then subtract for a signed test.

These observations give (2), including $`C_j`$ from its own election and exterior counts from the original election.

## 3. Using more than one future time

On $`A_1 A_2=1`$ there is a winning exterior hit apart from an event of measure $`o(1)`$, since the discarded speeds cost $`o(1)`$ and the full list almost covers. Also $`\mathbb E[A_1A_2]\ge4\kappa^2-o(1)`$ by $`A_2\ge1-C_2`$ and (2). If (1) fails, pass to a subsequence with

```math
\beta\to1,\qquad
\mathbb E[A_1A_2\,|Z-1|]\to0.
```

Indeed the negative part of $`Z-1`$ on this event costs $`o(1)`$ and $`\beta\le1+o(1)`$.

Take limits in the means, using the same notation for these limits. Then $`\gamma_1+\gamma_2\le1`$. Choose $`i`$ with $`\gamma_i\le1/2`$, and let $`j`$ be the other index. Put

```math
a=1-2\mu_i,\qquad X=\mathbf1_{\{C_i\ge2\}}.
```

We have $`a\ge0`$ and

```math
a+\mathbb E X\ge c>0 \tag{3}
```

eventually for an absolute constant. Indeed if $`\mu_i<1/4`$ this is immediate. Otherwise take a fixed total raw length $`1/8`$ on group $`i`$ by narrowing all its intervals. The [packing gap](../torus-lines/packing.md#1-statement) and monotonicity of the raw excess give

```math
\gamma_i-\mu_i+\mathbb E(C_i-1)_+\ge c_0-o(1).
```

Here the raw union and the retained union agree. Use $`\gamma_i-\mu_i\le a/2`$ and Cauchy's inequality with the bounded second moment of $`C_i`$ to obtain (3).

Write $`F_l(b)=A_l(t)A_l(t+b)`$ for either group. Pointwise,

```math
F_i(b)\ge1-C_i(t)-C_i(t+b)+X(t).
```

Here and below $`a`$ uses the limiting mean, with finite differences absorbed in the $`o(1)`$ of (4). This follows by using $`A_i(t)\ge1-C_i(t)+X(t)`$ and $`1-A_i(t+b)\le C_i(t+b)`$. Multiplying by $`F_j(b)D_b`$ and using (2) gives

```math
\mathbb E[F_i(b)F_j(b)D_b]
  \ge\mathbb E[(a+X)F_j(b)D_b]-o(1). \tag{4}
```

For a fixed integer $`J`$ and any $`u>0`$, sum (4) over $`b=ku`$, $`1\le k\le J`$. Using $`D_{ku}\ge D_u`$, the sum is at least

```math
\mathbb E[(a+X)A_j D_u]-2\mathbb E[\mathbf1_{B} D_u]-o(1),
```

where $`B`$ is a miss of $`j`$ at $`t`$ with no further miss at $`t+ku`$, $`1\le k\le J`$. Its first $`J+1`$ translates by this step are disjoint, so $`\Pr(B)\le1/(J+1)`$. The second line of (2) applies to this event. For the first term use $`A_j\ge1-C_j`$ and both estimates involving $`D_u`$ in (2). We obtain

```math
\sum_{k=1}^J\mathbb E[F_i(ku)F_j(ku)D_{ku}]
  \ge S(u)\left((a+\mathbb E X)(1-\mu_j)-2/(J+1)\right)-o(1).
\tag{5}
```

Choose $`J`$ sufficiently large in terms of $`\kappa`$ that the parenthesis is at least $`c\kappa`$.

## 4. The upper bound from changes

Let $`K_b`$ count the retained exterior intervals containing exactly one of the two times. On the joint misses at both times, the term $`D_b`$ costs at most $`|Z-1|`$ if $`Z_b\ge1`$. Otherwise it costs at most $`|Z-1|+1`$, and if there is an exterior hit at each time then $`K_b\ge2`$. The alternative that an endpoint lacks a hit on these misses costs $`o(1)`$ in probability. Hence uniformly in $`b`$,

```math
\mathbb E[F_i(b)F_j(b)D_b]
  \le\tfrac12\mathbb E[K_b(K_b-1)]+o(1).
```

Choose a small fixed $`s>0`$ and $`h>0`$ with $`S(h)=s`$, using continuity and $`\beta\to1`$. Average (5) over $`u`$ uniform on $`[h,2h]`$. Since $`S(kh)\le k s`$, the [product bound for changes](../uniform-turnover/product.md) gives, with $`\gamma=1/10000`$,

```math
c\kappa s\ll J^2s\left((Js)^\gamma+N^{-\gamma}\right)+o(1).
```

The masks are the full-list winners restricted to $`E`$, so that bound applies. Sending $`N`$ to infinity contradicts a sufficiently small fixed $`s`$.

The gap is uniform for fixed $`\kappa`$. In the argument above, if the excess in (1) has limiting value at most $`e`$ with $`e>0`$ small and $`\beta\le1+\delta`$, then $`1-\lim\beta\le e/(4\kappa^2)`$ after extraction and the upper bound in §4 gains at most $`e+\delta+o(1)`$ per summand. We may choose $`i`$ with $`\gamma_i\le1/2+e/(8\kappa^2)`$. Use $`a=(1-2\mu_i)_+`$ in (3)–(5), costing at most $`e/(4\kappa^2)+o(1)`$ per summand in (4). The packing proof still gives (3) with half its original constant for sufficiently small $`e`$. Fixing $`J,s`$ first and then taking $`e,\delta`$ sufficiently small gives the same contradiction.
