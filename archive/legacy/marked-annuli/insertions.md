# Bounding the changes in the original count

[Main results and proof index](README.md)

[Realization](realization.md) · [The theorem](README.md#1-theorem)

Use the prime block and real tests (20) of [Realization §1](realization.md#1-prime-blocks-and-truncations) and [Profiles §3](profiles.md#3-the-real-tests). Fix the cutoff $`C_0`$ throughout. We prove that the completion of [Annuli §2](annuli.md#2-the-completed-pairing) has negligible total cost, including the terms with **expanding** real windows.

## 1. Truncation and the terms with a gain

Multiply each $`g(s)`$ by a smooth cutoff equal to one for $`|s|\le H_0^5`$ and zero for $`|s|>H_0^5+1`$, with bounded first two derivatives. By (21), the difference has $`L^2`$ norm and first derivative norm $`O(\exp(-c H_0^{5/2}))`$. This costs $`o(1)`$ in the original pairing. It also costs $`o(1)`$ after completion by (8) of [Annuli](annuli.md#2-the-completed-pairing), summed as in [Realization §5](realization.md#5-summing-over-the-projections), and Plancherel, even on summing over the pairs of sizes. We can thus use the truncated tests on both sides. Below take

```math
K=\exp(C(1+H_0^5))
```

for a sufficiently large fixed $`C`$. Each real test as a function of its sparse error $`X`$ and marker error $`z`$ has support in $`[-K/2,K/2]^2`$, and its size and first two $`z`$ derivatives are bounded by a fixed power of $`K`$. Constants may depend on the original fixed tests and window.

For a pair of subsets $`B,B'`$ with $`|B|=b\ge b'=|B'|`$, expand the corrections in Annuli. Let $`D_L,D_R`$ be the respective sets of changed shells, so that $`D_L\subseteq B\setminus B'`$ and $`D_R\subseteq B'\setminus B`$. Write $`a(S)=\prod_{p\in S}p`$ for any subset. The monomials produce simultaneous real dilations $`D_c`$, where

```math
c=\frac{a(F)}{a(D)},\qquad
D\subseteq D_L,\qquad F\subseteq B'\setminus B.
```

Indeed a growing window is only introduced by the term $`-s_R Z`$ in a left shell change, and a shrinking window only by $`s_R Z^{-1}`$ on the right. The number of terms and all coefficients at one pair of subsets are bounded by $`\exp(O_{C_0,\epsilon}(H))`$. With no shell change and no dilation the coefficient is exactly one, by the size multiplier. That is the original pairing.

Write $`\mu_B,\mu'_{B'}`$ for the limiting numbers of labels on the two subsets in units of $`N`$, before imposing (22). The incidence bound (16) and [the exact reduced lists](realization.md#2-realizing-a-change-of-annulus) give for the absolute value of each term before its coefficient

```math
\ll K^{O(1)}\mu_B\mu'_{B'}\,
  \frac{a(D)}{a(F)a(D_L)a(D_R)}.
\tag{25}
```

Indeed a changed shell at $`p`$ divides the corresponding error width by $`p`$ at the reduced label, and the simultaneous real dilation contributes $`1/c`$. If $`F`$ or $`D_R`$ is nonempty, or $`D_L\ne D`$, this saves a factor $`1/R`$. The total cost of these terms tends to zero by summing the product masses and using $`R=\exp(H_0^8)`$.

## 2. Collecting the terms with growth alone

We are left with $`D_L=D\ne\varnothing`$, $`D_R=F=\varnothing`$. These terms are grouped by $`b,b',D`$, **before** taking absolute values. Their coefficient is $`(-s_R/s_L)^{|D|}`$. For fixed $`b,b',D`$ the choices on the two sides factor:
* on the left take all labels with $`|B|=b`$, $`D\subseteq B`$ and $`\nu_p(w)=e_p+1`$ for $`p\in D`$,
* on the right take all labels with $`|B'|=b'`$ and $`B'\cap D=\varnothing`$.

All undisturbed conditions (22) are kept. In fact at every other prime the constant unmodified coefficient is just the product of the two individual weights, even on the intersection of the two high sets. This independence of the two choices permits a single pair of counts for each $`D`$.

Write $`a=a(D)`$ and $`\mu_D`$ for the limiting mass of the left labels just specified, before numerator tests. Their speeds after the shell changes are $`w/a`$. The common real dilation is $`D_{1/a}`$ and contributes $`a^{-2}`$ in the two amplitudes. In the real arguments the left sparse interval is then at its initial scale on the **reduced** speeds, the right sparse interval is enlarged by $`a`$, and the marker interval is also enlarged by $`a`$.

We give the bound for real tests separated into products of a sparse error test and a vertical test, all bounded by one in modulus. This suffices at a cost $`K^{O(1)}`$. Indeed for each original real test expand in Fourier series in $`z`$ on $`[-K,K]`$ and keep the indicator of this interval. The sum of the sup norms of the coefficients as functions of $`X`$ is $`K^{O(1)}`$ by two integrations by parts. They vanish outside $`|X|\le K`$. Apply this expansion before the changes of arguments, so that the vertical factors in the resulting expressions are bounded by one on $`|z|\le Ka`$ independently of $`a`$. Simple interval approximation in the sparse variable is permitted by (13), or by bounded approximation on the common enclosing windows.

Denote the two resulting sparse counts by $`P,Q`$ with means $`m_P,m_Q`$ and their shared-center count by $`S`$. They have the following properties in the limiting law, writing $`\mathcal O`$ for the full ordinary data:

```math
\begin{aligned}
  &|m_P|\le 2 K\mu_D,\qquad
    \mathbb E[|Q-m_Q|^2\mid\mathcal O]\le 2 K a,\\
  &|P|\le P_*,\qquad |S|\le P_*,
    \quad \mathbb E[P_*\mid\mathcal O]\le 2 K\mu_D,\qquad
    \mathbb E[(P_*)_2\mid\mathcal O]\le 4K^2\mu_D^2.
\end{aligned}
\tag{26}
```

Here $`P_*`$ is the enclosing winner count in $`[-K,K]`$ with a fresh election on just the chosen reduced left labels. Every retained candidate survives in that election. The common-center count is bounded by $`P_*`$ since the opposite election has at most one owner at each center. These inequalities follow from [the affine conditional formulas](../slope-colors/affine.md#1-statement), including their restrictions to sublists. Complex test weights use the diagonal of their Gram matrix. For each fixed block all widths and residue moduli are fixed before the limit in $`N`$.

## 3. Cancellation from the column marks

Let $`T_a`$ count all columns of the layer in the fixed horizontal window, at integral numerators and $`|z|\le Ka`$, omitting the zero column. Define

```math
R_a=\sum_{\text{such columns}}
(r-\bar r)\,1_{\{l\in m\widehat{\mathbb Z}\}} b(z)
```

with $`|b|\le1`$ the product of the vertical weights, conjugated on the appropriate side. Then

```math
\mathbb E T_a\ll Ka,\qquad
\mathbb E|R_a|^2\ll Ka,\qquad
\mathbb E[P_* |R_a|^2]\ll K^2\mu_D a.
\tag{27}
```

The first bound follows by single-column intensity. For the second, distinct independent extended columns give zero by [the two-index color law](../pair-incidence/README.md#2-conditional-independence) given the ordinary data, including the [one-column description](../pair-incidence/README.md#3-an-arbitrary-joint-weight) of $`\bar r`$. For a nonzero fixed layer, two proportional columns in the same layer coincide. In the zero layer the expected number of ordered proportional pairs is $`O(Ka)`$. Indeed write them as integer multiples $`i,j\ne0`$ of a common primitive column. The first moment for that column is at most a constant times $`Ka/\max(|i|,|j|)^{d+1}`$ by enclosing the horizontal window in a fixed centered box and using [the linear intensity](../pair-incidence/fiber.md). The sum converges for $`d\ge2`$.

For the last estimate in (27), condition on the ordinary data, enumerate the contributing columns and expand the square. On each ordered pair, including a proportional pair, the marked product uses at most two lines. By [the conditional single mean with line colors](../free-colors/README.md#1-substitution-lemma) the conditional mean of $`P_*`$ in this product can be replaced by its unconditional mean, since its list is sparse and uses a fresh election. This argument applies first to compact ordinary charts or a fixed ordinary bound on $`T_a`$. Removing that bound by monotone convergence on $`P_*|R_a|^2`$ and $`|R_a|^2`$ proves the assertion.

## 4. Summation

By (14) the required pairing before its coefficient is bounded in absolute value by

```math
a^{-2}\left|\mathbb E
R_a\left[(P-m_P)\overline{(Q-m_Q)}-S\right]\right|,
```

using conjugates as needed. The common-center term costs $`O(K^2\mu_D/a)`$ by $`|R_a|\le T_a`$ and (26). The term involving $`m_P`$ has the same bound by (26), (27) and Cauchy–Schwarz.

For the remaining term first use $`P_*\le1`$. On this event $`|P|^2\le P_*`$. By Cauchy–Schwarz and (26)–(27) the cost is

```math
\ll a^{-2}(K^2\mu_D a)^{1/2}(Ka)^{1/2}
  \ll K^{3/2}\sqrt{\mu_D}/a.
```

On $`P_*\ge2`$ use $`P_*^2\le2(P_*)_2`$. Bound $`|R_a|`$ by the ordinary count $`T_a`$, apply conditional Cauchy–Schwarz to $`P`$ and $`Q-m_Q`$ given $`\mathcal O`$, then integrate. This gives

```math
\ll a^{-2}(Ka)(K\mu_D)(Ka)^{1/2}
  =K^{5/2}\mu_D/\sqrt a.
```

These estimates justify absolute integrability also for the incidence expressions on expanding windows.

Now $`\sum_D\mu_D\le 2^b`$, since each left label is eligible for at most that many choices. Moreover

```math
\sum_{D\ne\varnothing}a(D)^{-2}
  =\prod_{p\in\mathcal B}(1+p^{-2})-1=O(1/R).
```

Thus the terms with $`\sqrt{\mu_D}/a(D)`$ sum to $`O(2^{b/2}/\sqrt R)`$ by Cauchy–Schwarz. The others sum to $`O(2^b/\sqrt R)`$. All losses from coefficients, real tests and pairs of sizes are bounded by $`\exp(O_{C_0,\epsilon}(H+H_0^5))`$. The total tends to zero, proving that the completion costs $`o(1)`$.

By [Realization §5](realization.md#5-summing-over-the-projections) and (7) of [Annuli](annuli.md#2-the-completed-pairing), the original pairing is therefore $`O(C_0^{-1/2})`$ in the upper limit, the loss from the discarded large subsets. Send $`C_0`$ to infinity. This proves the vanishing on separated frequency bands, hence the contradiction in [Profiles §3](profiles.md#3-the-real-tests). The original form (14) vanishes on real rectangle tests with the common finite cutoff.
