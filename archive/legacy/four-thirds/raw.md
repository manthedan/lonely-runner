# Testing the original labels with a positive kernel

[Main results and proof index](README.md)

We continue with the selected levels and notation of [the finite estimates](finite.md). We use the [two-sided operator bounds](../speed-energy/operators.md) and [product paths](../speed-energy/paths.md). The point is to use two different estimates after passing to a smaller modulus. The physical count needs an input supported on units with controlled first norm. For the angular count we can discard exceptional additive frequencies, which preserves neither of these features in general.

Fix

```math
0<\zeta<\alpha.
```

Recall $`\ell=l-e+f`$ and $`p=l-\alpha\ge e`$. In particular $`\ell-\zeta>p-e`$. All subpower losses below may depend on this choice. We will obtain necessary inequalities for every such fixed choice, with auxiliary parameters allowed to depend on it.

## 1. A positive majorant

For each selected index let $`g`$ be the original projected input on residues modulo $`r`$ and the real coordinate $`x`$. Before applying any permutations define the following nonnegative density:

```math
B(b,x)=\frac1{N\Delta}
\sum_{\substack{kw'\ \text{in the role}\\ w'\equiv b\bmod r\\ (w',r)=1}}
|f(kw')|\,\Psi\left(\frac{x-w'/(NT)}{\Delta}\right),
  \qquad \Delta=P^{-\epsilon}/U.
```

Here $`f(kw')`$ denotes the label weight, separate from the exponent $`f`$. The fixed nonnegative smooth compactly supported $`\Psi`$ dominates the absolute value of the smoothing function in [Sparse §3](../sparse-paths/finite.md#3-simultaneous-projection-bounds). We drop the additional restriction $`(w',d_0)=1`$. Use the expansion of the exact conductor projector into unit permutations from [the preceding chapter](finite.md#3-removing-exceptional-frequencies-from-the-character-estimate), replacing their coefficients by absolute values. Applied to $`B`$ this gives a nonnegative $`\widetilde B\ge |g|`$. In fact the projector is supported on units and there we have just used the triangle inequality. The sum of the absolute coefficients is $`H^{o(1)}`$.

Both densities have fixed compact real support away from zero and satisfy the individual bounds

```math
\|\widetilde B\|_1,\quad
(r/T)\|\widetilde B\|_2^2\lesssim\mu_k
```

and likewise for $`B`$. Indeed $`NT\Delta\gg r`$ so the supremum norm is $`\lesssim T/r`$ by counting integers in a residue class, and the first norm bound follows by summation.

Write $`\mathrm e(z)=\exp(2\pi i z)`$. Take $`W=H^\zeta`$ and use the nonnegative test

```math
K(\theta)=\mathbb E_{\substack{W\le a_0\le 2W\\(a_0,r)=1}}
  \left|\frac1J\sum_{b_0=1}^J \mathrm e(a_0 b_0\theta)\right|^2,
  \qquad J=\left\lfloor\frac{L H^{-\varepsilon}}{100W}\right\rfloor,
```

where $`\varepsilon>0`$ tends to zero sufficiently slowly. There are $`W H^{o(1)}`$ available $`a_0`$ by inclusion-exclusion, since $`r`$ is polynomially bounded. This coprimality requirement will keep the entire first factor when we reduce the modulus.

The phase is $`\theta=bc/r+u'x/L`$ at residue $`b`$ and angular point $`(c,u')`$. As in [the positive kernel estimate](../speed-energy/operators.md#excluding-saturation-by-a-positive-kernel), the smooth inner average has absolute value bounded by a constant times $`K`$ up to an error smaller than any required fixed power of $`H^{-1}`$. Indeed the test is bounded below by a positive constant for $`\|\theta\|\le H^\varepsilon/L`$. Outside this interval use rapid decay, first fixing $`\varepsilon`$ and then decreasing it slowly. We may use either sign of the phase. Thus throughout the original chosen angular level the integral of $`K`$ against $`\widetilde B`$ is $`\gtrsim\delta_1`$. Its constant term costs $`\lesssim 1/J=o(\delta_1)`$ by $`\ell-\zeta>p-e`$.

## 2. Selecting a quotient

Every nonconstant multiplier, up to sign, is $`n=a_0 b_0`$ with $`1\le b_0<J`$, with coefficient $`\lesssim 1/L`$ by the divisor bound. Split by sign, dyadic range $`n\asymp X`$, and exact value $`g_0=(n,r)`$. At each index there are only subpower many pieces. Some piece contributes in absolute value $`\gtrsim\delta_1`$ on a subset of measure $`\gtrsim S`$ by the triangle inequality and pigeonholing over the angular sets. The density in this argument uses the **entire** positive sum of unit permutations. There is no selection of a permutation.

Retain a subpower fraction of the $`Z_0`$ indices with common dyadic sizes of $`X,g_0`$ and common sign. Write

```math
R=r/g_0,\quad X'=X/g_0,\quad U'=\max(1,UX/L),\quad
u''=(X/L)u',\quad c'=c\bmod R.
```

On a subsequence take

```math
\log_H(g_0,L/X',RU')\to(\gamma_0,h_0,C').
```

Then

```math
0\le\gamma_0\le h_0\le\ell-\zeta,\qquad
C-h_0\le C'\le C-\gamma_0. \tag{1}
```

Indeed $`X\ll L`$ and $`g_0\mid b_0`$, so $`X'\gg W`$. Each $`n_0=n/g_0`$ is a unit modulo $`R`$. It is a product of two units in intervals $`a_0\asymp W`$ and $`b_0/g_0\asymp X'/W`$.

Let $`B'`$ be the sum of $`\widetilde B`$ over the fibers of reduction modulo $`R`$. Its first norm is unchanged, it is supported on units, and

```math
(R/T)\|B'\|_2^2\lesssim\mu_k
```

by Cauchy over at most $`g_0`$ lifts.

The selected piece equals $`X'/L`$ times the following operator at the new parameters, up to conjugation:

```math
{\mathcal{H}}(c',u'')=\sum_{b\bmod R}\int B'(b,x)
  \frac1{X'}\sum_{n_0\asymp X'} d_{n_0}
\mathrm e\left(n_0 b c'/R+n_0 u''x/X'\right)\,dx.
```

Here $`|d_{n_0}|\lesssim1`$ and its support has the factorization just described. Each unit permutation in the input acts on the quotient through its reduction.

Reduction loses at most $`g_0`$ in the angular count, and the real Jacobian is $`X/L`$. Thus for every retained index there is a level of measure $`S'\gtrsim S X'/L`$ in counting measure times $`du''`$, with

```math
|{\mathcal{H}}|\gtrsim\delta'=\delta_1 L/X',\qquad
S'(\delta')^2\gtrsim (T/X') H^{p+f-\xi_0-y}. \tag{2}
```

The last assertion uses [the preceding chapter (2)](finite.md#2-the-two-denominator-bounds). The new angular parameter satisfies $`|u''|\asymp U'`$ with fixed sign when $`U'>1`$, and is bounded if $`U'=1`$. Only the unsubtracted estimates in [the operator bounds (5)](../speed-energy/operators.md#bounds-using-all-residues) will be used here. These are valid for arbitrary subpower multiplier weights. In particular the orthogonality and real Fourier decay in those estimates require no smoothness of $`d_{n_0}`$.

## 3. The physical count on the quotient

Keep $`B'`$ intact. Write $`D'=RU'`$. Partition each real coordinate into bins of length $`1/U'`$ and let $`\lambda_i`$ be the mass at bin $`i`$, including its residue. Then

```math
\sum_i\lambda_i^2\le\frac{\|B'\|_2^2}{U'}
  \lesssim (T/D')H^{-y}.
```

As in [the physical estimate on rational arcs](../energy-exponent/rational.md#4-two-sided-estimates-with-only-the-individual-bound-on-m), take a contributing dyadic class of comparable positive masses. To see this directly, discard bins with individual mass below a sufficiently large fixed inverse power of $`H`$. Their total contribution is negligible even pointwise since the number of bins is polynomial and the threshold in (2) is at least an inverse power. Apply Cauchy over the logarithmically many classes to the operator **before** squaring and integrating. For one class, the full angular square integral is at least the right side of (2) up to subpowers.

Let $`M`$ be its number of bins and $`B_2`$ the sum of their squared masses. On a subsequence write

```math
B_2=(T/D')H^{-y-\beta+o(1)},\qquad \beta\ge0.
```

We have $`M B_2\ll\|B'\|_1^2\lesssim H^{-2y}`$. Let $`J_{\mathrm{ph}}`$ count the physical product matches for the bin centers and multipliers of size $`X'`$, as in [the path bound](../speed-energy/paths.md#statement). The physical inequality (5) of the operator bounds gives the upper estimate

```math
\lesssim\frac{D'}{(X')^2}\frac{B_2}{M}J_{\mathrm{ph}}
```

for the square integral, up to negligible errors. This just uses $`\lambda_i\lambda_j\ll B_2/M`$ on the class. The centers can be taken in a fixed positive interval by starting the bins at the lower endpoint of the support.

Comparison now gives

```math
\lim\log_H M\le C'-t-y+\beta,\qquad
J_{\mathrm{ph}}/(X'M)\gtrsim H^{p+f-\xi_0+\beta}. \tag{3}
```

The last exponent is positive by [the first exponent calculation](exponents.md#1-the-available-inequalities). This is the physical input to [the bound on the common divisor](exponents.md#2-the-common-divisor-in-the-factored-test).

## 4. Removing frequencies on the quotient

We return to the whole family selected in §2. For each fixed $`k`$ take all the **distinct** moduli $`R`$ there. By [the finite estimates (3)](finite.md#2-the-two-denominator-bounds), and because each original conductor $`r`$ produces at most a subpower number of quotients,

```math
\sum_R RU\lesssim T H^{2-\alpha-j-\gamma_0}.
```

Use the original smoothing width throughout this step. Mark $`b/R`$ with $`b`$ a unit modulo $`R`$ when another distinct reduced fraction in these ranges is within $`4V/(NT)`$, with $`V=UP^{2\epsilon}`$. By the same difference count as for [the original frequencies](finite.md#3-removing-exceptional-frequencies-from-the-character-estimate) the total number $`E'`$ of marked fractions at fixed $`k`$ satisfies

```math
E'U\lesssim\frac{V^2}{NT}\left(\sum_R R\right)^2
  \lesssim T H^{2\omega_0-2\gamma_0}. \tag{4}
```

First push $`B`$ onto $`R`$, before the unit permutations. Split this density on the full residue space into the unmarked reduced additive frequencies, the marked reduced ones, and all the others. In the operator of §2 the last part vanishes, even after the permutations, since $`n_0c'`$ is a unit. Apply the positive sum of permutations to the first two parts and denote the resulting inputs by $`B'_1,B'_2`$. They still have the same compact real support. Their sum has the same action as $`B'`$.

Put $`\mathcal P'_1=(R/T)\|B'_1\|_2^2`$. We have

```math
\sum_{k,R}\sup\mathcal P'_1\lesssim\mu, \tag{5}
```

where the supremum includes all original $`r`$ and other choices at the prescribed $`k,R`$. Indeed the permutations cost only a subpower in the norm. Expand the remaining condition $`(w',r)=1`$ into divisibilities $`e'\mid w'`$ with $`e'\mid r`$ using Möbius inversion. Cauchy over these divisors costs only a subpower per choice of $`r`$, after which we may sum over all allowed $`e'`$. For each $`k,e'`$ the unmarked part of [the real Plancherel estimate](../sparse-paths/finite.md#3-simultaneous-projection-bounds) bounds the sum over $`R`$ by $`\lesssim\mu_{ke'}`$. In detail, the input there now uses $`|f(kw')|`$ and the fixed smooth $`\Psi`$. For $`|t'|\le V`$ the intervals traced by $`b/R+t'/(NT)`$ are disjoint. The tails are negligible by $`\Delta V=P^\epsilon`$ and rapid decay. This proves (5) by the assumed divisor bound $`\sum_{k,e'}\mu_{ke'}\lesssim\mu`$. Individually $`\mathcal P'_1\lesssim\mu_k`$ by contraction before the permutations.

At fixed $`k,R`$ there are at most $`H^{j+\gamma_0+o(1)}`$ original indices. Indeed $`r=Rg_0`$ allows at most $`H^{\gamma_0+o(1)}`$ choices and $`d`$ costs at most $`H^{j+o(1)}`$. Thus for all but a vanishing fraction of the retained indices,

```math
\mathcal P'_1\lesssim H^{-\xi_0-y+\gamma_0}. \tag{6}
```

For $`z_0>j`$ this follows by (5) and averaging over $`H^{z_0+o(1)}`$ indices. Otherwise the individual bound suffices.

Write $`\mathcal H_i`$ for the contribution of $`B'_i`$. For each multiplier $`n_0`$ and unit permutation, the reduced additive frequency in $`\mathcal H_2`$ traverses the units once as $`c'`$ varies. Before permutations the absolute contribution of each marked frequency is $`\lesssim\mu_k`$ by the first norm of $`B`$. The total absolute multiplier weight is $`\lesssim1`$. Using $`U'\le U`$ up to constants, (4) and the same multiplicity bound, we obtain

```math
\sum_{\text{retained indices}}\sum_{c'\in U_R}
\int_{|u''|\ll U'} |\mathcal H_2(c',u'')|\,du''
  \lesssim T\mu H^{j+2\omega_0-\gamma_0}.
```

The total scale of the chosen levels is at least $`Z_0 S\delta_1`$ up to subpowers, since $`S'\delta'\gtrsim S\delta_1`$ at each index. The latter product with $`Z_0`$ is $`\gtrsim T\mu H^{1-2\alpha}`$ and $`1-2\alpha-j-2\omega_0>0`$. Hence for some retained index satisfying (6), $`|\mathcal H_1|\gtrsim\delta'`$ on a set of measure $`\gtrsim S X'/L`$.

## 5. The angular count on the quotient

In the following calculation $`M_*`$ denotes a number of angular points. We have $`\sigma>\ell`$ already by (7) and (8) of [the finite estimates](finite.md), as detailed in [the exponent calculation](exponents.md#3-choosing-the-short-factor). Choose separated points on the last level with

```math
M_*=H^{m_*+o(1)},\qquad m_*=\sigma-h_0>0.
```

Indeed a maximal sample with real separation one within each residue has size at least a constant times the measure, and we can thin it. Write $`t_i=u_i''/U'`$. For $`U'=1`$ we may replace all $`t_i`$ by one in the counts below, keeping bounded multiplicity within each residue.

Apply angular Cauchy to $`\mathcal H_1`$ as in the unsubtracted inequality (5) of the operator bounds. The input is on all residues, which is allowed since orthogonality there uses the whole residue space. This gives

```math
M_*^2(\delta')^2\lesssim
\mathcal P'_1 T J_{\mathrm{ang}}/(X')^2,
```

where $`J_{\mathrm{ang}}`$ counts matches

```math
n_i c'_i=n_j c'_j\bmod R,\qquad
U'|n_i t_i-n_j t_j|\le X' H^{o(1)}
```

using only the permitted products of §2 for $`n_i,n_j`$. Indeed Fourier decay in the smooth majorant of the real support permits this real tolerance. For $`U'=1`$ the replacement above just enlarges it by a bounded factor. Comparing with (2) and (6), using $`M_*\gtrsim S X'/L`$, gives

```math
J_{\mathrm{ang}}/(X'M_*)\gtrsim H^{p+f-\gamma_0}. \tag{7}
```

To split the count take

```math
X_1=W,\quad X_2=X'/W,\qquad
\ell_1=\zeta,\quad \ell_2=\ell-h_0-\zeta.
```

Let $`P_i`$ be counting measures on all units in the two positive integer intervals of §2, mapped to residue and logarithm in $`U_R\times\mathbb R`$. Let $`F`$ be the sum over our points $`(c'_i,\log|t_i|)`$ of translates of a nonnegative $`L^2`$-normalized interval function, of width $`H^{o(1)}/U'`$. Choose a large enough subpower enlargement so that matching products in (7) have logarithmic distance at most half the width. This is possible since $`|t_i|\asymp1`$ and $`n_i\asymp X'`$. Thus each match contributes at least $`1/2`$ to the squared convolution norm below.

By Plancherel and Cauchy against $`|\widehat F|^2`$,

```math
J_{\mathrm{ang}}/2\le\|F*P_1*P_2\|_2^2
  \le\|F*P_1*P_1\|_2\ \|F*P_2*P_2\|_2.
```

Take $`A_i`$ to be the limiting exponent of

```math
\frac{\|F*P_i*P_i\|_2^2}{M_* X_i^2}
```

on a subsequence. The numerators are positive and polynomially bounded, and $`X_1 X_2=X'`$. Therefore

```math
2(p+f-\gamma_0)\le A_1+A_2. \tag{8}
```

Each numerator is bounded up to subpowers by the ordinary product path count with multiplier length $`X_i^2`$, point exponent $`m_*`$ and total exponent $`C'`$. In fact overlapping translates imply the required real tolerance by the mean value theorem, and the products in either squared interval have subpower multiplicity by the divisor bound. Thus every positive $`A_i`$ satisfies [the path inequalities](../speed-energy/paths.md#statement) at length exponent $`2\ell_i`$.

Together (1), (3), (8) and those path inequalities give precisely the inputs to [the final exponent argument](exponents.md). The physical and angular bounds apply to the same dyadic sizes and exponents. In particular we may take the physical class of §3 at the very index chosen at the end of §4.
