# One prime at a time

[Main results and proof index](README.md)

Use [the narrow window](narrow.md) and fix $`0<\eta<1/10`$. For an integer $`u\ge1`$ let $`h_U(u)`$ count primes $`p\mid u`$ for which $`p^{\nu_p(u)}\ge U`$, where $`U\ge1`$ is real. We prove

```math
\begin{aligned}
  Q^2\mathbb E\left[
    1_{\{R_Q\le\ell^{40}\}}\sum_{x,y,z}
    h_U\left(\frac{(x,y)}{(x,y,z)}\right)\right]
    \ll_{\eta,C,T}
    \frac LQ+\ell^{60}\sqrt Q\min(L U^{-1/2+\eta},L^{1/2+\eta}).
\end{aligned} \tag{6}
```

The sum is over ordered triples of narrow hits at three distinct centers.

## 1. The two counts

Fix $`p`$. Use $`\rho_{2,e}`$ for the number of ordered distinct label pairs $`x,y`$ with $`\min(\nu_p(x),\nu_p(y))=e`$, divided by $`N^2`$. Use $`\rho_{1,f}`$ for the number of labels $`z`$ with $`\nu_p(z)=f`$, divided by $`N`$. Thus these definitions count labels, independently of hits. Write $`\rho_p`$ for the number of labels divisible by $`p`$, divided by $`N`$. We have

```math
\sum_{e\ge1}\rho_{2,e}\le \rho_p^2,\qquad
\sum_{f\ge0}\rho_{1,f}\le C,\qquad
\sum_p\rho_p\ll_C L. \tag{7}
```

The last bound uses only polynomial height.

Take $`e>f\ge0`$ and write $`j=e-f`$. Let $`F_e`$ count ordered narrow pairs at distinct centers of the indicated valuation $`e`$, truncating the count at $`\ell^{80}`$. This is a function of $`p^e t\bmod1`$, since shifts of time by $`1/p^e`$ translate both centers by that amount and preserve both errors. By [(2)](narrow.md#1-probabilities-at-one-pair),

```math
\mathbb E F_e\ll \rho_{2,e}/Q^2,\qquad
\|F_e\|_2\ll \ell^{40}\sqrt{\rho_{2,e}}/Q.
```

Let $`G_f`$ count narrow hits at labels of valuation $`f`$, using a label at a center only if its rank among the full list of multiples of the reduced denominator there is at most $`\ell^{40}`$. At any center this rule admits at most $`\ell^{40}`$ labels. We have $`\mathbb E G_f\ll\rho_{1,f}/Q`$. On $`R_Q\le\ell^{40}`$ neither count has lost any contributing hits, because every lower rank gives another hit whenever the label of higher rank hits. Thus $`F_e G_f`$ on this event bounds from above the desired triple count for $`p,e,f`$. We may then average the product over all times.

## 2. The conditional variance

Put $`\bar G_f=\mathbb E[G_f\mid p^e t\bmod1]`$. We claim

```math
\operatorname{Var}\bar G_f
  \ll_{\eta,C,T}\ell^{40}
  \frac{\rho_{1,f}}{Q}p^{-j(1-2\eta)}. \tag{8}
```

For each allowed label $`z`$ and reduced denominator $`b\mid z`$, take all the reduced fractions of denominator $`b`$. They have the same rank test at $`z`$. Under multiplication by $`p^e`$ their images run over all reduced fractions of denominator $`b/(b,p^e)`$ with equal multiplicities. This follows from surjectivity of the unit group reduction map and multiplication by the remaining factor, a unit at the image denominator. Conditional averaging gives a row at that denominator with weight the multiplicity divided by $`p^e`$. The intervals have radius $`p^e T/(QN z)`$ and are periodized with multiplicity even for large radius. Indeed the function in the image variable is the density obtained by pushing each original interval forward.

At a fixed image center, any preimage center contributing here has denominator of $`p`$-valuation at most $`f`$. All these preimage centers differ by multiples of $`1/p^e`$. Their differences also have denominators of $`p`$-valuation at most $`f`$, so there are at most $`p^f`$ possible preimage centers modulo one. It follows that the sum of row weights at an image center is at most $`\ell^{40}p^{-j}`$.

Apply [Projection cuts, (3)](../projection-cuts/scales.md) with interval $`[-1,1]`$, exponent $`2\eta`$, total half-mean $`M=\mathbb E G_f/2`$ and maximum weight parameter $`w\le\ell^{40}p^{-j}`$. The bound $`wM(1+M/w)^{2\eta}`$ increases with $`w>0`$, and $`M\ll\rho_{1,f}/Q\ll1`$. This gives (8), including the trivial case of zero weights.

## 3. Summation

By conditioning and Cauchy,

```math
\begin{aligned}
  Q^2\mathbb E F_eG_f=Q^2\mathbb E F_e\bar G_f
    \ll \rho_{2,e}\rho_{1,f}/Q
    +\ell^{60}\sqrt{Q\rho_{2,e}\rho_{1,f}}\,p^{-(1/2-\eta)j}.
\end{aligned}
```

The contribution to $`u=(x,y)/(x,y,z)`$ has exact $`p`$-valuation $`j`$ when $`e>f`$. Sum over $`p`$ and over $`e>f\ge0`$ with $`p^{e-f}\ge U`$. The first terms cost $`\ll\sum_p\rho_p^2/Q\ll L/Q`$ by (7), since each pair of indices occurs once. For the errors at fixed $`p,j`$,

```math
\sum_{f\ge0}\sqrt{\rho_{2,f+j}\rho_{1,f}}
  \le\sqrt C\,\rho_p
```

by (7). The geometric sum in $`j\ge1`$ with $`p^j\ge U`$ gives $`O(\max(p,U)^{-1/2+\eta})`$. Finally

```math
\sum_p\rho_p\max(p,U)^{-1/2+\eta}
  \ll \min(L U^{-1/2+\eta},L^{1/2+\eta}).
```

For the first bound use (7). For the second, sum $`O(p^{-1/2+\eta})`$ over all integers up to $`L`$ and use (7) for the rest. This proves (6), with no upper bound assumed on the exponents in $`u`$ or on the number of primes dividing it.
