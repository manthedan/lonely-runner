# The central expansion

[Main theorem](README.md) · [One central term](single.md)

Set $`Y=\max_i Y_i`$, $`P=H`$. Use the notation $`G_i,R_i,Z_i`$ of [Product Residuals](../product-residuals/README.md#1-hypotheses) at a fixed $`\tau=.001`$, with the deterministic subtraction. Thus

```math
G_i(t;M)=N^{-1}\sum_{v\in V_i}c_{i,v}\sum_m\psi_i(m/M)e(m v t),
  \qquad e(x)=\exp(2\pi i x).
```

Take $`k`$ and the intervals of [Rational Products](../rational-products/README.md#1-statement), with $`u_*`$ to be decreased as needed.

## 1. The residual term

By orthogonality the left side of (2) is the tensor average of

```math
\frac{N}{H}\sum_d\zeta_d\sum_{b\mid d}\mu(b)
\int_{\mathbb T}\prod_{i=1}^3 G_i(e_i t;P_i/e_i)\,dt,\qquad
(e_1,e_2,e_3)=(d,b,1),
\tag{6}
```

restricting lists 2 and 3 to labels prime to $`d`$ separately in each summand. Indeed the last divisor sum implements the restriction $`(d,m_2)=1`$ on the original multiplier.

Write each factor as $`R_i+Z_i`$. The term with three residuals is power saving after summing, by the coprimality variant of Rational Products and the joint exclusion verified in [Unequal angular parameters §2](angles.md#2-high-counts). Taking the tensor average is harmless since the estimate holds with a common power saving over the separate weight choices. Indeed failure of uniformity would give a choice of weights for each of a subsequence contrary to that estimate.

We make precise a different convention for the terms involving at least one $`Z_i`$. We prove a power saving on their total error after subtracting the main term, **for each** $`d,b`$, with no summation over $`d`$ yet. It suffices to rule out a sequence with $`u\to0`$ on which the absolute normalized error at one $`d,b`$ is $`\gtrsim1`$. In fact failure of a common positive saving for all sufficiently small fixed $`u`$ would allow successively smaller $`u`$ and savings tending to zero, then a sufficiently late diagonal. The fixed bounds and exclusions persist, choosing the diagonal late enough for every subpower bound. Conversely, a common positive saving permits a further decrease in $`u_*`$ to cover the sum since the number of $`d,b`$ is $`\lesssim N^u`$.

On that diagonal all $`e_i`$ are subpower. Use the same sequence convention to justify each fixed-power estimate in what follows. In particular, absence of a sequence attaining a lower bound $`\gtrsim1`$ in a normalized error gives a power saving by another subsequence contradiction.

## 2. Individual scales

Replace the lists by those of

```math
w_i=e_i v_i,\qquad L_i=e_iY_i,\qquad M_i=P_i/e_i.
```

Use the notation $`G_i(t)`$ with the new labels and profiles at $`M_i`$, and $`Z_i(t),R_i(t)`$ on these lists with arcs

```math
t=a/q+\theta,\quad(a,q)=1,\qquad
q\le (L_i/N) M_i N^\tau,\qquad
|\theta|\le N^\tau/(L_i M_i).
\tag{7}
```

Thus $`Z_i`$ uses just the labels satisfying $`q\mid w_i`$. In this chapter all lists have the relevant coprimality to $`d`$ imposed as in (6). They retain ordinariness when required after decreasing $`\kappa`$, since division of a grid by $`e_i`$ gives a grid on the labels satisfying that divisibility. The inherited plane exclusion follows from [Unequal angular parameters §2](angles.md#2-high-counts). The pair gcd condition on the tensor average is inherited.

Arcs of different reduced centers cannot intersect, even across lists. The product of two upper bounds on denominators, multiplied by a corresponding radius, is at most $`N^{2(3/8)+3\tau-1+o(1)}`$. On (7), for every fixed $`J>0`$,

```math
|Z_i(t)|\lesssim_J M_i\nu_{i,q}
(1+L_iM_i|\theta|)^{-J},\qquad
\nu_{i,q}=N^{-1}\#\{w_i:q\mid w_i\}.
\tag{8}
```

Indeed within the arc the nearest integer is the one from the center, and the other terms in Poisson summation are negligible to every fixed power. By counting multiples and divisors,

```math
q\nu_{i,q}\le L_i/N,\qquad
\sum_q \nu_{i,q}\lesssim1.
```

For all three kinds of factors the squared integral is $`\lesssim H/N`$, by (8) and Parseval with the divisor bound.

These definitions give the full sums in (6) exactly. For the central parts (7) may include additional terms. Indeed at a fraction of denominator $`q`$ the transformed angle $`e_i t`$ uses denominator $`q'=q/(q,e_i)`$. The original test in (6) has the same radius after pulling back, selects $`q'\mid v_i`$ equivalently to $`q\mid w_i`$, but requires $`q'\le Y_i M_i N^{\tau-1}`$. Every original arc pulls back into (7). The extra terms on (7) have absolute value $`\lesssim N^{-\tau}`$ by the size of $`q'`$ when that last inequality fails. Changing one factor at a time and using two squares makes the resulting normalized error power saving. The square bound for the original subtraction also follows from the same single-list proof at $`e_i t`$ by invariance.

## 3. At least two central factors

Take the tensor average in this calculation, so the labelwise pair gcds are $`\lesssim1`$ on its support. On any contribution of two or more central factors the reduced centers coincide. The denominator $`q`$ therefore divides a pair gcd, so $`q\lesssim1`$. Since at least two $`L_i\asymp_*NH`$, the intersection requires $`|\theta|\lesssim N^\tau/(NH^2)`$. If there is one residual, its contributing labels cannot be multiples of $`q`$ within the corresponding arc (7). Any such multiple outside that arc has multiplier sum negligible to every fixed power, since $`M_i w_i|\theta|>N^\tau/2`$ while $`w_i|\theta|\ll N^{2\tau}/H`$. For a nonmultiple the distance to an integer at the center is at least $`1/q`$, again giving negligible contribution. This uses Poisson summation and suffices even after all polynomially bounded summations.

For three central terms each common numerator at a denominator dividing $`(w_1,w_2,w_3)`$ contributes the same leading integral. There are $`(w_1,w_2,w_3)`$ such fractions modulo one. On these labels

```math
(w_1,w_2,w_3)=(v_1,v_2,v_3),
```

since $`(d,v_3)=1`$.
 Put $`s=NH^2\theta`$. The three cutoffs include $`|s|\le N^{\tau/2}`$ eventually, and the integral of the leading term extends to all real $`s`$ with negligible error by one fast role and rapid decay. The normalized integral per triple and fraction, before the $`N^{-3}`$ and label weight, is

```math
\frac{N}{H}\frac1{NH^2}\prod_i M_i
\int_{\mathbb R}\prod_i\widehat\psi_i
  \left(-\frac{w_i M_i}{NH^2}s\right)ds
  =\frac{\mathcal K(\mathbf v)}{d b}.
```

Thus the sum over $`b\mid d`$ gives $`\varphi(d)/d^2`$ times the kernel, since $`\sum_{b\mid d}\mu(b)/b=\varphi(d)/d`$. The remaining task is exactly [the one-central calculation](single.md).
