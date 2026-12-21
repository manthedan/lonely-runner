# Two translated lists and a grid

[Theorem](README.md#1-the-result) · [Reduction](reduction.md) · [Averaging](projection.md)

## 1. Hypotheses

Maintain $`V_3\subset g\mathbb Z`$, $`g\asymp_*h_3`$. Suppose that for $`i=1,2`$ we have

```math
V_i\subset b_i+g[-N,N],\qquad b_i\in V_i.
```

We prove (5) with a fixed power saving. If any list has size at most $`N H^{-\chi}`$ for fixed $`\chi>0`$, (4) at $`\beta<\chi/4`$ and (3) on that list and one more suffice immediately. Therefore we can argue under

```math
|V_i|\gtrsim N\qquad(i=1,2,3).
```

Indeed any counterexample sequence retaining a normalized contribution $`\gtrsim1`$ must have these bounds. The fixed choices below are independent of the subpower size losses. We take $`\kappa<1/4`$ by decreasing it if needed.

## 2. Small integer relations

Fix $`0<\sigma<\kappa/10000`$. For large $`N`$ there is no relation

```math
\begin{aligned}
  &r_1 b_1+r_2 b_2+r_3g=0,\\
  &0<\max(|r_1|,|r_2|)\le H^{100\sigma},\qquad
    |r_3|\le N H^{100\sigma}
\end{aligned} \tag{9}
```

in integers. Indeed if $`r_2\ne0`$, say, all labels in the three lists would have representations $`(g x+b_1 y)/|r_2|`$ with $`|x|\lesssim N H^{100\sigma}`$, $`|y|\lesssim H^{100\sigma}`$.
Use the index basis in [Cut Harmonics, Expansion §1](../cut-harmonics/expansion.md#1-the-scales) to obtain a common centered integer progression of volume $`\lesssim N H^{500\sigma}`$, a contradiction.

The sizes, label intervals and grid exclusions give

```math
g\lesssim h_i,\qquad (g,b_i)\le h_i H^{-\kappa/2}
  \quad(i=1,2).
```

For the first claim count members of one residue class up to $`N h_i`$. For the second, a larger common divisor supplies a forbidden grid. Therefore for these roles

```math
q\nu_{i,q}\lesssim e_i (g,b_i)+q/N\lesssim h_i H^{-\kappa/2}
```

on the central arcs, as in [Reduction §3](reduction.md#3-the-individual-cutoffs). Hence $`\|Z_i\|_2^2\lesssim H^{-\kappa/2}D/N`$.

When $`D\le H^\sigma`$, replace $`R_1,R_2`$ by $`G_1,G_2`$ at cost $`\lesssim H^{\sigma-\kappa/4}D/N`$ by (3) and $`|G_3|\lesssim D`$. The resulting integral vanishes. Indeed

```math
e_1 k v_1+e_2 l v_2+e_3 m v_3=0
```

on the three multiplier supports would give (9) with $`r_1=e_1 k,r_2=e_2 l, |r_3|\lesssim DN`$. In what follows take $`D>H^\sigma`$ and the parameter $`\gamma<\sigma/10`$ in the central subtraction.

## 3. Shifts at a good starting point

Use the shifted point $`u'=u+j/g+r S`$ from [Projection §1](projection.md#1-hypotheses), with $`S=H^{-\sigma}/(N g D)`$. In the first two roles use the cutoffs $`F_i^+=F_{V_i}-T_\xi(F_{V_i})`$ on each whole list. Write

```math
P_i(y)=\sum_k\psi_i(k/M_i) F_i^+(e_i k y).
```

For sufficiently small fixed $`0<\xi<\sigma/10`$,

```math
\Pr_{y}\{|R_i(y)-P_i(y)|\ge H^{-c}\}\ll H^{-c} D/N,\qquad
\int|P_i|^2\lesssim D/N \tag{10}
```

for some fixed $`c>0`$. This follows from [Slice Peaks Theorem 1](../slice-peaks/README.md#2-results), using the bounds of §2 on the whole translated list after multiplying by $`e_i`$. One can take the lower multiplier exponent $`\sigma/2`$ as in [Cut Harmonics, Branches §2](../cut-harmonics/branches.md#2-the-invariant-exclusions). The square bound is the single-part estimate of [Cutoffs §4](../cut-harmonics/cutoffs.md#4-two-different-square-costs).

Call a multiplier $`k`$ in the support of the role $`i`$ active at $`u`$ if

```math
|F_{V_i}(e_i k u)|\ge H^{-\xi}/4.
```

Apart from an exceptional set of starting points of measure $`\ll H^{-c}D/N`$ after decreasing $`c`$, every active multiplier satisfies $`(k,g)\le H^\sigma`$ and every two active multipliers have reduced ratio height at most $`H^\sigma`$.
Indeed use the same divisor count and Paired Peaks estimate as in the cited Branches §2, choosing $`\xi`$ sufficiently small for both. This includes comparisons within a list and both signs. Call the complement good. At a good point there are $`O(H^{2\sigma})`$ active multipliers, by their possible ratios to any one of them. The set where there is any activity has measure $`\lesssim H^{2\xi} D/N`$ by Parseval on each multiplier.

We have

```math
\begin{aligned}
  F_i^+(e_i k u')&=e\big(e_i k b_i(j/g+r S)\big) A_{ik}(u,r),\\
  A_{ik}(u,r)&=(\operatorname{id}-T_\xi)
    \left( \frac1N\sum_{v\in V_i}c_i(v)
    e\big(e_i k(vu+(v-b_i)r S)\big)\right).
\end{aligned}
```

This uses the single residue modulo $`g`$ and the equivariance of $`T_\xi`$ under complex rotations. The argument of the cutoff and its derivative in $`r`$ are $`\lesssim1`$ and $`\lesssim H^{-\sigma}`$, respectively, since $`|v-b_i|\le Ng`$. The same bounds hold for $`A_{ik}`$ by the uniform derivative bound of the taper. In particular for **all** $`j`$ and $`|r|\le1`$, only multipliers active at $`u`$ can contribute, since $`H^{-\sigma+o(1)}=o(H^{-\xi})`$.

## 4. The two averages

At each good $`u`$ consider the frequencies

```math
f_{kl}=e_1 k b_1+e_2 l b_2
```

from active pairs in $`P_1P_2`$. Let $`f`$ be such a frequency, or the difference of frequencies from two different pairs. If $`g\mid f`$, then

```math
|f|>N g D H^{50\sigma}. \tag{11}
```

To see this let $`p`$ be the positive gcd of the two or four multipliers used. Dividing each multiplier by $`p`$ leaves absolute value at most $`H^{3\sigma}`$ by taking least common multiples of the ratios to the pair gcds. In particular $`p\gtrsim D H^{-3\sigma}`$ and $`d_0=(p,g)\le H^\sigma`$. Now

```math
f=p(\lambda_1 b_1+\lambda_2 b_2)
```

with integers $`\lambda_i`$ of size $`\lesssim H^{3\sigma}`$ not both zero. If (11) fails, take $`r_i=d_0\lambda_i`$ for $`i=1,2`$ and $`r_3=-d_0 f/(pg)`$. The last coefficient is an integer since $`g\mid f`$. Its absolute value is $`\lesssim N H^{54\sigma}`$. This contradicts (9).

Consequently, setting $`P=P_1P_2`$, we have

```math
\int_{\mathrm{good}} |\mathbb E_{j,r}P(u')|\,du
  \lesssim H^{-30\sigma} D/N,\qquad
\int_{\mathrm{good}} \mathbb E_{j,r}|P(u')|^2\,du
  \lesssim D/N. \tag{12}
```

Indeed in the first average and in every off-diagonal term of the second, averaging $`j`$ gives zero unless $`g\mid f`$. Then one integration by parts against $`e(f S r)`$ in the fixed smooth density gives a bound $`\lesssim H^{-49\sigma}`$ by (11) and the derivative bounds. There are $`O(H^{8\sigma})`$ terms at each good $`u`$, and all vanish outside a set of measure $`\lesssim H^{2\xi}D/N`$. For the diagonal part of the square, drop the restriction to good $`u`$ and bound by

```math
\lesssim \sum_{k,l}\int_{\mathbb T}
|F_{V_1}(e_1 k y)F_{V_2}(e_2 l y)|^2\,dy
  \lesssim D/N.
```

Here $`y=u'`$ is uniform without restrictions, and the last bound follows as in [Cut Harmonics (23)](../cut-harmonics/branches.md#3-orthogonality-at-the-retained-points) by the divisor count. This proves (12).

## 5. Restoring the residuals

Integrate over uniform $`u`$ and the two shifts. The integral of $`R_1 R_2 G_3`$ at $`u'`$ is the required integral. Retain only the good starting points where $`|G_3(u)|\le H^\beta`$, taking $`0<\beta<\min(c,\sigma)/10`$. Also retain shifts where $`|G_3(u')-G_3(u)|\le1`$. These exclusions have measure $`\lesssim H^{-2\beta}D/N`$ in the product space by (3), (7) and §3. A set of this measure contributes a power saving for the original integrand by (4) at level $`H^{\beta/4}`$ and the bound $`H^{3\beta/4}`$ below this level.

Replace $`R_1R_2`$ by $`P`$ at $`u'`$ on this restricted set. Off the two exceptions of (10) the integrated error is $`\lesssim H^{-c}D/N`$ by (3), (10) and Cauchy–Schwarz. On those exceptions the original integrand is negligible as just proved, while the replacement costs

```math
\lesssim H^\beta (D/N)^{1/2}(H^{-c}D/N)^{1/2}
```

by (12) since $`|G_3(u')|\le H^\beta+1`$. Next replace $`G_3(u')`$ by $`G_3(u)`$ at cost $`\lesssim H^{-\sigma} D/N`$ by (7), (12) and Cauchy–Schwarz. The excluded shifts where the absolute difference exceeded one can now be restored at cost $`\lesssim H^{\beta-\sigma}D/N`$, by the same two bounds and the cutoff on $`G_3(u)`$.

The remaining restrictions depend only on $`u`$. Applying the first estimate in (12) bounds the resulting integral by $`\lesssim H^{\beta-30\sigma}D/N`$. All errors save a fixed power against $`D/N`$, proving (5) in the last case.
