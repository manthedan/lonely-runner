# Expanding the primitive cutoff

[Main results and proof index](README.md)

## 1. A positive count

Use the normalized lists and exclusions from [Grids](grids.md), including (5) and the fixed power exclusion for (2). We have $`Y_i=N h_i`$, $`1\le h_i\lesssim N^\beta`$, and $`Y\asymp_*N^{1+\beta}`$, as also the second largest of the $`Y_i`$. Take smooth nonnegative functions $`\psi_i`$ of common compact support away from zero majorizing the selected coefficient bands in their respective variables $`m_i/U_i`$. Write $`v=(v_1,v_2,v_3)`$, $`m=(m_1,m_2,m_3)`$.

We follow the [cutoff expansion](../cut-harmonics/expansion.md#1-the-scales). Set $`T=H^{1/10}`$ and

```math
\mathcal I=\frac{1}{H N^2}
\sum_{v\in\prod V_i} c(v)
\sum_{\substack{m\in\mathbb Z^3,\ m\cdot v=0\\
(m_1,m_2,m_3)\le T}}
\prod_i\psi_i(m_i/U_i),\qquad
c(v)=1_{\{(v_1,v_2,v_3)=1\}}.
```

This dominates the normalized primitive count, so $`\mathcal I\gtrsim1`$. The weight $`c(v)`$ equals $`\mathbb E_\omega\prod_i c_i(v_i;\omega)`$ with $`|c_i|\lesssim1`$. Indeed take independent uniform cube roots of unity $`\zeta_r`$ and the sums $`\sum_{r\mid v_i}\zeta_r`$, inserting the additional factor $`\mu(r)`$ in role one. Here $`\mu`$ is the Möbius function.

Write $`\alpha_d=\sum_{j\mid d,\ j\le T}\mu(d/j)`$, so that $`\sum_{d\mid b}\alpha_d=1_{\{b\le T\}}`$ for $`b>0`$. For each positive $`d`$ put $`D=H/d`$, $`M_i=U_i/d`$. Use $`e(t)=\exp(2\pi i t)`$ and normalized integration on the circle. Orthogonality gives

```math
G_i(t)=N^{-1}\sum_{v\in V_i}c_i(v)
\sum_{k\in\mathbb Z}\psi_i(k/M_i)e(kvt),
  \qquad
\mathcal I=\mathbb E_\omega\sum_d\frac{\alpha_d}d\,\frac N D
\int G_1G_2G_3. \tag{6}
```

Keep only $`d`$ with nonempty supports and $`\alpha_d\ne0`$, so $`1\lesssim D\le H`$, $`M_i\asymp_*D`$ and $`\sum_d|\alpha_d|/d\lesssim1`$. We may fix the three weights for estimates uniform up to these bounds, except where using the exact average $`c(v)`$.

## 2. The subtraction

Take sufficiently small fixed $`0<\gamma<\min(1/500,\kappa/100)`$, chosen in [Cutoffs](cutoffs.md), and $`0<\eta<\gamma/20`$. When $`D<H^\gamma`$ put $`Z_i=0`$, $`R_i=G_i`$. Otherwise write

```math
\nu_{i,q}=N^{-1}\#\{v\in V_i:q\mid v\},\qquad
\mathcal D_i=\{q\ge1:D\nu_{i,q}\ge H^{-\eta}\}.
```

For each reduced $`z=a/q`$ on the circle with $`q\in\mathcal D_i`$, let $`Z_{i,z}`$ consist of the terms of $`G_i`$ with $`q\mid v`$ on the arc

```math
\|t-z\|\le H^\eta/(Y_i M_i), \tag{7}
```

and zero elsewhere. Write $`Z_i=\sum_z Z_{i,z}`$ and $`R_i=G_i-Z_i`$. This prescription is linear on sublists, always retaining the original denominator families. For a single label the arcs involving it are disjoint since distinct centers with denominator dividing $`v`$ have spacing at least $`1/v`$. In particular all these sums have modulus $`\lesssim D`$.

We have $`\sum_q\nu_{i,q}\lesssim1`$ by divisors, $`q\nu_{i,q}\le h_i`$, hence $`\#\mathcal D_i\lesssim D H^\eta`$ and $`q\le h_i D H^\eta`$ on it. Define the cost of an arc family given by denominator and radius pairs $`(q,w)`$ to be $`\sum q w`$, including each pair just once regardless of the number of numerators. The cost of (7) is $`\lesssim H^{3\eta}D/N`$.

On a sublist $`V'_i`$ let $`\nu'_{i,q}`$ be its mass as above and $`\rho_i=|V'_i|/N`$. Each corresponding $`Z_{i,z}`$ is bounded up to subpowers by the envelope

```math
P_{i,z}=D\nu'_{i,q}(1+Y_iM_i\|t-z\|)^{-j}
1_{\{\text{arc (7)}\}}
```

for arbitrarily large fixed $`j`$, by Poisson summation as in [Cut Harmonics (6)](../cut-harmonics/expansion.md#1-the-scales). The squared envelopes satisfy

```math
\int\sum_z P_{i,z}^2
  \lesssim \frac D{N h_i}\sum_q q(\nu'_{i,q})^2
  \lesssim \rho_i D/N.
```

Two arc families of costs $`C,C'`$ give total overlap length $`O(CC')`$ at unequal centers by [Common Steps, Arc Overlaps §2](../common-steps/overlap.md#2-separation-and-overlaps). Indeed unequal pairs at denominators $`q,r`$ within distance $`w+w'`$ number at most $`2qr(w+w')`$, by counting nonzero differences modulo $`qr`$ with multiplicity $`(q,r)`$. Each contributes at most $`2\min(w,w')`$. This calculation also permits separate weights per denominator. Weighting (7) by $`D\nu'_{i,q}`$ gives cost $`\lesssim\rho_i H^{2\eta}D/N`$ by the upper bound on $`q`$ and $`\sum_q\nu'_{i,q}\lesssim\rho_i`$. Thus, even with repeated roles,

```math
\int\sum_{z\ne z'}P_{i,z}P_{j,z'}
  \lesssim \rho_i\rho_j H^{4\eta}(D/N)^2,\qquad
\int(|G_i|^2+|Z_i|^2+|R_i|^2)\lesssim\rho_i D/N. \tag{8}
```

For $`G_i`$ use Parseval and the divisor bound on the multiplicity of nonzero frequencies. These estimates also give

```math
\int\sup_{d\in[D_1,2D_1)}|R_i|^2\lesssim \rho_i H/(N D_1) \tag{9}
```

for the participating $`d`$ in a dyadic interval, with sublist and weights held fixed. For $`Z_i`$ enlarge the arcs to the largest radius in the band and include denominators selected at any scale in the band. Their number and size bounds are unchanged up to constants at $`D=H/D_1`$. The preceding estimates therefore apply to a majorant for the supremum. For $`G_i`$ use the same square estimate for the rescaled profile and its derivative in $`d/D_1\in[1,2]`$, then the one-dimensional Sobolev bound on this interval.

## 3. Terms with two central positions

Expand $`G_i=R_i+Z_i`$ in (6). For at least two central factors, (8) bounds the absolute cost with any two distinct central points by $`\lesssim H^{4\eta}D^2/N`$ after multiplying by $`N/D`$, since the remaining factor is bounded by $`\lesssim D`$, also when summing its central terms in absolute value by disjointness per label. This saves a fixed power.

For coinciding centers $`a/q`$ in roles $`i,j`$, take the average over the weights, using $`(v_1,v_2,v_3)=1`$. In terms with a residual third role write $`R_k=G_k-Z_k`$ and again discard unequal centers. With all three central at this point we must have $`q=1`$. At least one of $`Y_i,Y_j`$ is $`\asymp_*Y`$, so the length of the intersection is $`\lesssim H^\eta/(Y D)`$. For the sharper bound without $`H^\eta`$, integrate the rapid decay in the position with that large scale. The absolute cost, with normalization, is $`\lesssim D N/Y`$.

For the product with $`G_k`$ instead, fix the labels. We have $`q\mid (v_i,v_j)`$, so there are subpower many denominators, and $`(q,v_k)=1`$. The central terms at a common real offset are independent of the reduced numerator, as are the two arc conditions. Summing the remaining term with multiplier $`l`$ over the reduced numerators costs at most $`\lesssim(l,q)`$ by the Ramanujan sum formula. In total $`\sum_{0<|l|\lesssim D}(l,q)\lesssim D`$ by summing over divisors of $`q`$. Integrating the central decay as before gives the same normalized bound $`\lesssim D N/Y`$ after summing over labels with mass $`N^{-3}`$. This saves a fixed power by $`\beta>\alpha`$.

Consequently (6) reduces to the four products of three residuals or two residuals and one central sum. In these four products we can fix arbitrary separate weights throughout.
