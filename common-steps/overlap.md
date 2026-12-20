# Overlaps of rational arcs

[Main theorem](README.md#1-statements) · [Denominator divisors](steps.md)

## 1. Natural widths of the residuals

Work under the hypotheses of Theorem 1. The square bound

```math
\int(|G_i|^2+|Z_i|^2)\lesssim
\rho_i M_i/N,\qquad \rho_i=|V_i|/N
```

holds by Parseval, Poisson summation and the divisor bound as in [Conditional Peaks §2](../conditional-peaks/deletion.md#2-from-one-large-residual-to-assignments). Since $`|S|\gtrsim M/N`$, this implies $`\rho_i\gtrsim1`$, $`h_i\gtrsim1`$ and $`|S|\asymp_* M/N`$.

For each $`i`$, $`S`$ is covered by $`\lesssim K_i`$ cells in an equal partition of the circle into intervals of width comparable to $`1/X_i`$. Indeed $`G_i`$ has degree $`O(X_i)`$, so

```math
\sum_{\text{cells }B}\sup_{t\in B}|G_i(t)|^2
  \ll X_i\int(|G_i|^2+X_i^{-2}|G'_i|^2)
  \lesssim X_i M_i/N=K_i
```

by the fundamental theorem of calculus and Parseval. Where $`|Z_i|\gtrsim1`$ we have

```math
|u|\lesssim1,\qquad q\lesssim h_i M_i
```

on its defining arc, and there are $`\lesssim M_i`$ possible denominators, by [the Poisson bound (7)](../conditional-peaks/deletion.md#2-from-one-large-residual-to-assignments). These arcs also occupy $`\lesssim K_i`$ cells.

Choose a family witnessing $`\mathcal A(S)\gtrsim1`$. It has $`\sum q w\lesssim M/N`$ and covers $`\gtrsim M/N`$ measure of $`S`$. We can restrict to $`q<X_1`$. Indeed for $`q\ge X_1`$ the arcs have width $`w\le1/X_1`$ eventually, and each covering cell for role 1 meets $`O(q/X_1)`$ such arcs.
Thus these denominators contribute $`\lesssim(K_1/X_1)\sum q w\lesssim(M/N)^2`$. At smaller $`q`$ reduce the fractions to lowest terms. Even covering by all reduced numerators of every divisor at the old radius costs at most a subpower factor by the divisor bound. Merge equal denominators.

Choose one such assignment per covered angle. Offsets below $`N^{-10}`$ cost $`O(X_1^2 N^{-10})`$ in measure and can be discarded. By dyadic selection on denominators and actual absolute offsets we may keep

```math
t=a/q+\theta\bmod1,\quad (a,q)=1,\quad
q\in\mathcal D\subset[Q,2Q],\quad |\theta|\asymp W, \tag{1}
```

assigned on a subset of $`S`$ of measure $`\gtrsim M/N`$, with

```math
(\#\mathcal D) Q W\asymp_* M/N. \tag{2}
```

Indeed the lower bound follows by taking the union length. The upper bound follows because each retained denominator originally had radius at least a constant times $`W`$.

## 2. Separation and overlaps

For fixed positive integers $`q,r`$ and $`0<\ell<1/2`$, the number of ordered unequal pairs of fractions $`a/q,b/r`$ on the circle within distance $`\ell`$ is at most

```math
2\ell q r. \tag{3}
```

The homomorphism $`(a,b)\mapsto r a-q b\bmod q r`$ has kernel of size $`(q,r)`$ and image the multiples of $`(q,r)`$. The zero difference is excluded, proving the bound. This also gives an upper bound when only reduced fractions are allowed.

For each role,

```math
U_i=X_i W\gtrsim1. \tag{4}
```

Indeed if $`W\ll 1/X_i`$, count at each covering cell the number $`n_B`$ of reduced fractions from (1) within $`O(1/X_i)`$, allowing a fixed constant large enough to include the centers of all contributing arcs. The number of incidences $`\sum_B n_B`$ is $`\gtrsim (M/N)/W\asymp_*K_i/U_i`$.
If $`U_i`$ were smaller than one by a fixed power along a subsequence, Cauchy–Schwarz would give

```math
\sum_B n_B(n_B-1)\gtrsim K_i/U_i^2.
```

A pair in this sum corresponds to distinct points since all fractions are reduced. Each is counted at most a bounded number of times. Applying (3) to every pair of denominators gives the upper bound

```math
\ll \frac{(\#\mathcal D)^2 Q^2}{X_i}
  \lesssim \frac{K_i^2}{X_i U_i^2},
```

a contradiction by $`K_i/X_i=M_i/N`$. This proves (4).

Another consequence of (3) is that distinct reduced centers in any two arc families of costs $`\lesssim M/N`$ give intersection of measure $`\lesssim(M/N)^2`$. For a pair $`(q,w),(r,v)`$ of denominator and radius data we have $`w+v<1/2`$ eventually, and (3) bounds the total length of overlaps from unequal centers by

```math
4(w+v)\min(w,v) q r\le 8q w r v.
```

Sum over the families.

In particular, if $`U_i`$ grows by a fixed power, we can ensure $`|G_i|\gtrsim1`$ throughout the retained assignments after discarding negligible measure. In fact the arcs used by $`|Z_i|\gtrsim1`$ in §1 have cost $`\lesssim M/N`$. Their centers cannot agree with the assigned center at such a point, by $`X_i|\theta|\asymp U_i`$ and $`|u|\lesssim1`$ on these arcs. Hence the preceding overlap estimate excludes $`|Z_i|\ge |R_i|/2`$ except on a negligible subset. This works for each of the fixed number of roles. We now use [the common family](steps.md) to find the step.
