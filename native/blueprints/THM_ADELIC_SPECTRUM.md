# THM_ADELIC_SPECTRUM

[THM_ADELIC_SPECTRUM](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses THM_ADELIC_ATLAS].** Work on any subsequence realizing that atlas. For bounded real packet scores $`G,H`$ supported on meeting fixed gates let $`G_a=G\circ T_{1/a}`$, $`H_a=H\circ T_{1/a}`$. Then

```math
\lim_{a\downarrow0}a^{-2}\Big(\mathbb E X_{G_a}\,\mathbb E X_{H_a}
  -\mathbb E\sum_{C\ne C'}G_a(C)H_a(C')\Big)
  =\sum_{i\ge1}\kappa_i(G)\kappa_i(H).
```

Indeed in each chart on a fixed horizontal aperture, two different lines cannot meet the contracted gates for small $`a`$: after clearing fixed denominators the determinant is a nonzero integer of size $`O(a)`$. For the discarded part use [the raw distinct-center bound](../../archive/legacy/ratio-root/unequal.md#2-pair-and-variance-bounds) in one common enlarged gate of real radius $`aR`$, denominator $`d`$. It costs at most $`4a^2 R^2d^2/N^2`$ per ordered speed pair, including pairs at two different speeds. Terms touching discarded labels are therefore negligible after division by $`a^2`$. Apply Atlas Steps 8–9 and exhaust charts and apertures.
2. **Step 2 [uses 1, OBJ_KEFF].** Let $`\omega_v`$ be the fraction of numerators won by $`v`$ in the original list, least speed winning, and $`I_v`$ the winning hit event at radius $`a/N`$. Define

```math
K_a(v,w)=\omega_v\omega_w-\frac{N^2}{4a^2}\Pr(I_v,I_w\text{ at distinct centers}).
```

Use diagonal entries $`\omega_v^2`$ for large $`N`$. Thus $`|K_a|\le1`$. If $`2aH(v,w)\le N`$ then $`K_a(v,w)=\omega_v\omega_w`$ by minimum nonzero spacing $`1/\operatorname{lcm}(v,w)`$. Pass further so $`\theta_i=\lim N^{-1}\sum_{v\in U_i}\omega_v`$, $`u_i=\lim N^{-1}\sum_{v\in U_i}\omega_v^2`$ exist. By Atlas Steps 5–6 and Prefix Step 2, $`2\theta_i`$ is the $`\kappa_i`$-mass of packets meeting $`[-1,1]\times K`$. Internal election differs only at shared hits and the probability of such hits vanishes. In particular $`\theta_i>0`$ since the chart has positive raw first moment. Apply Step 1 to both scores indicating this gate, giving

```math
\lim_{a\downarrow0}\lim_N N^{-2}\sum_{v,w}K_a(v,w)=\sum_{i\ge1}\theta_i^2.
```

3. **Step 3 [uses INPUT_MARKED_PAIRS].** For every fixed $`a>0`$ one has

```math
\lim_{J\to\infty}\limsup_N N^{-2}\sum_{H(v,w)>JN}|K_a(v,w)|=0.
```

Use the proof of [Scale Mass §3](../../archive/legacy/scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) only on its dyadic blocks with $`H/N>J`$. Its exceptional-prime bound uses (5) for arbitrary lists and has summable tail; the remaining errors divided by $`N^{-2}`$ tend uniformly to zero on these blocks as $`J\to\infty`$. That proof uses negligible density of bounded $`H/N`$ only to discard the other blocks, absent here. Use the normalized overlap trapezoid of the two intervals on each orientation with the original election marks; the unrestricted integral gives the product. The tests can be multiplied by arbitrary pair-dependent signs, giving absolute values.
4. **Step 4 [uses 2–3].** Extract limits of the normalized counts of $`H(v,w)\le JN`$ for every positive integer $`J`$, writing $`h_J`$ for them and $`h_\infty=\sup_J h_J`$. The upper limiting normalized sum of negative parts of $`K_a`$ is at most $`h_\infty-h_{\lfloor1/(2a)\rfloor}`$ for $`0<a<1/2`$: use Step 2 below the lower index, then Step 3 above $`J`$ and let $`J\to\infty`$. This tends to zero as $`a\downarrow0`$.
5. **Step 5 [uses 2,4].** Write $`D_N=\sum_{i\ge1}(\omega1_{U_i})\otimes(\omega1_{U_i})`$. On fixed aperture parts of any fixed number of classes $`K_a=D_N`$ within each block for every sufficiently small $`a`$, by Step 2 after clearing denominators. Their contributions to the normalized sum approach $`\sum_i\theta_i^2`$ as the apertures and number of classes increase. By Steps 2 and 4, the absolute mass of $`K_a`$ off these blocks tends to zero in the same iterated limits. Thus

```math
\lim_{a\downarrow0}\limsup_N N^{-2}\sum_{v,w}|K_a-D_N|^2=0
```

by boundedness. Consequently the positive eigenvalues of $`K_a/N`$, sorted decreasingly and padded with zeros, converge in $`\ell^2`$ in these limits to the decreasing rearrangement of $`(u_i)`$, and the negative spectrum tends to zero in $`\ell^2`$, by the symmetric matrix eigenvalue inequality. In particular **the unmarked scalar deficit in Step 2 vanishes exactly when every chart is empty**. This concerns absence of positive-mass charts.
6. **Step 6 [uses 2,3,5].** On **any** sequence let $`K_a^+`$ denote entrywise positive part. For $`\operatorname{Lim}`$ equal to either $`\limsup`$ or $`\liminf`$,

```math
\lim_{a\downarrow0}\operatorname{Lim}_N\lambda_{\max}(K_a^+/N)
  =\lim_{A\to\infty}\operatorname{Lim}_N\max_g N^{-1}\!\sum_{v\in V_N\cap g[AN]}\omega_v^2.
```

Use zero for empty lists. The lower bound is the rank-one restriction of Step 2. For the upper bound fix $`a`$ and realize the atlas with Step 5 on a subsequence. At each fixed $`J`$ the part of $`\omega\otimes\omega`$ with $`H\le JN`$ outside the class blocks has vanishing normalized Hilbert–Schmidt norm: apply Step 5 at arbitrarily small $`a'\le1/(2J)`$. Inside blocks $`K_a^+\le D_N`$ entrywise. Sending $`J\to\infty`$ in Step 3, entrywise comparison of nonnegative symmetric matrices thus bounds the upper eigenvalue limit by $`\sup_i u_i`$. Each $`u_i`$ is bounded by the right side along this extraction, by finite aperture approximation. For the limsup start from a maximizing subsequence on the left. For the liminf first choose $`A_j\to\infty`$ and $`N_j\to\infty`$ realizing the iterated lower limit on the right; each fixed smaller aperture is bounded by these values eventually.
