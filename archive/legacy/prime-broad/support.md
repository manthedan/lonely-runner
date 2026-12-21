# Summing projections on a rectangle

[Results](README.md) · [Projection and dilation](shifts.md)

## 1. The rectangle

Use the profiles in [Theorem 2](README.md#2-the-support-condition). By [the rectangle construction](../marked-annuli/profiles.md#1-choosing-the-two-sublists) the discrepancy has the claimed bounded kernel $`K`$. Indeed the common-center subtraction gives the ordered pair at different centers, and (11) is valid also on all sublists. The physical bound gives the product-mass estimate on every cylinder rectangle.

Write $`D`$ for the Borel set of profiles violating (3). If $`K`$ is nonzero on a positive-measure part with the first profile in $`D`$, first restrict to $`D`$ on that side. Take a sign so that the resulting kernel is positive on a positive-measure set. We may now take two positive-measure profile parts as in the cited construction, staying in $`D`$ on the first side, with strictly positive row and column averages bounded below on those parts. They may also be chosen so the signed kernel is at least a fixed $`\delta>0`$ on at least $`80\%`$ of each row and column relative to the parts, up to null sets. Use the same letter $`C`$ for the signed operator from [Projection §1](shifts.md#1-incidence-form). The restricted parts are realized by sublists by cylinder approximation exactly as there in the rectangle construction. Continue to use the original election.

For each sufficiently large $`p\in\mathcal P`$ there is a common $`0\le e_p\le k_p`$ such that in both parts

```math
\mu_i\{\beta_p\ne e_p\}=O(1/p). \tag{17}
```

Here $`\mu_i`$ denotes the restricted profile measure. This is [the typical exponent argument](../marked-annuli/profiles.md#2-the-typical-exponent-at-a-prime) through the common majority step, **without** assuming a shortfall at the last threshold. More explicitly, at each threshold $`h\le k_p`$ the pairing for opposite bits on sublists of masses $`d_1,d_2`$ has absolute value $`O(\sqrt{d_1d_2/p})`$ by averaging translations over $`p^{-h}\mathbb Z_p`$. The bound is uniform in $`h`$. Approximation of the sign of the kernel by a fixed rectangular step function makes the absolute integral on opposite bits tend to zero uniformly. The row and column property thus forces both parts to concentrate on the same bit. For the mass $`q`$ of the minority rows and $`q'`$ of the minority columns, the positive row averages then give

```math
q\ll\sqrt{q/p}+qq',
```

and conversely, hence $`q,q'=O(1/p)`$. The common majority bits are nested. Taking $`e_p`$ equal to their last threshold with majority one, or zero if none, gives (17) using at most the two adjacent thresholds.

Let $`\mathcal B`$ consist of the sufficiently large primes of $`\mathcal P`$ with $`e_p<k_p`$, omitting primes dividing $`m`$. It satisfies (9). On the other sufficiently large primes the expected contribution to the sum in (3) is $`O(\sum p^{-2})`$ by (17). Since the first part is entirely in $`D`$, we have

```math
H=H(x)=\sum_{p\in\mathcal B,\ p\le x}1/p
  \longrightarrow\infty. \tag{18}
```

Use $`f=f_1,g=f_2`$ from (11) for these parts. Thus $`\langle C f,g\rangle>0`$ by the sign convention, and for any restriction of $`f`$ to a cylinder in its profile the corresponding pairing is nonnegative.

## 2. A sum of first shells

We compute on the sequences for $`f`$. At each $`p\in\mathcal B`$ write $`a'_p=p^{e_p}a_p`$ and use the local normalized indicators $`h_0,h_j`$ of the integral ball and the shells $`\nu_p(a'_p)=-j`$, $`j\ge1`$, respectively. The normalization uses measure in $`a_p`$. Thus the volumes of the first two supports are $`p^{e_p}`$ and $`p^{e_p}(p-1)`$. Write $`P_{j,p}`$ for the projections on these factors, $`Q_p`$ for the sum of the projections with $`j\ge1`$, and $`L_p`$ for the operator sending $`h_1`$ to $`h_0`$ and killing its orthogonal complement.

In (10) the local dependence outside the integral ball of $`a'_p`$ is constant on each shell, since each label uses the denominator of the center at that prime. Put $`r_p=1/\sqrt p`$, $`c_p=\sqrt{1-1/p}`$. The average $`E_p`$ in (13) gives

```math
E_p f= Q_p f+p^{-1}(P_{0,p}-P_{1,p}) f
  +r_p c_p(L_p+L_p^*) f. \tag{19}
```

In fact on the ball $`p^{-1}\mathbb Z_p`$ of $`a'_p`$ the average projects onto the normalized indicator $`r_p h_0+c_p h_1`$. It preserves the other shells, and the vertical indicator is fixed.

For $`A=\sum_{p\in\mathcal B,\ p\le x} r_p c_p L_p`$ we claim, in upper limit in $`N`$,

```math
\|A f\|^2\ll1,\qquad
\|A^* f\|^2\ll 1+H. \tag{20}
```

Use [the ordered product estimate](../prime-counts/products.md#2-counting-the-competing-products) just at degree one. Indeed $`f`$ has supremum norm at most one by the common election. The operator $`r_p c_p L_p`$ has supremum norm at most one. Its adjoint has supremum norm $`1/p`$ and output supported on the first shell. For $`p\ge q`$ the inner product between the two terms indexed by $`p,q`$ in $`Af`$ is therefore bounded in absolute value by

```math
\frac1p\int |f|\,1_{\{\nu_p(a'_p)=-1\}}\ll p^{-2}
```

in upper limit. The last bound holds by (9), since a contributing label must be high, and its raw first moment bounds the integral. Summing over $`q\le p`$ uses $`\pi(p)\ll p/\log p`$ and $`\sum_p 1/(p\log p)<\infty`$. For the adjoint use

```math
A A^*-A^* A=\sum_{p\in\mathcal B,\ p\le x}
r_p^2 c_p^2(P_{0,p}-P_{1,p}),
```

since operators on distinct primes commute. This proves (20).

## 3. Contradiction

By the estimate (15), $`\|(P_{0,p}-I) f\|\ll p^{-1/2}`$, since $`P_{0,p}`$ has norm one and the high labels have squared norm $`O(1/p)`$. Also $`\|P_{1,p}f\|\ll p^{-1/2}`$. Consequently (19) and (20) give

```math
\left\|\sum_{p\in\mathcal B,\ p\le x}(E_p f-Q_p f)
  - H f\right\|\ll \sqrt{1+H}. \tag{21}
```

This estimate passes to the limiting Gram space. For $`Q_p f`$ the restriction at a contributing label $`w`$ is exactly

```math
\nu_p(n)<\nu_p(w)-e_p.
```

It is allowed by truncating to $`\nu_p(n)<j`$ and testing residues modulo $`p^j`$ separately by label, then taking $`j\to\infty`$. The squared omitted norm is $`O(p^{-j})`$ uniformly by the raw numerator bound. Thus the terms of (21) lie in the Gram space with all the inner products computed on the sequences. We require no separate realization of $`A^*`$ as a limiting operator.

Let $`f_{>e_p}`$ be the part of $`f`$ on all high labels at this prime. Then

```math
|\langle C(Q_p f-f_{>e_p}),g\rangle|
  \ll 1/p^2. \tag{22}
```

Indeed the difference requires both a high label and $`p\mid n`$. Its retained mass is $`O(1/p^2)`$ by (9) and the raw numerator bound. Apply [the physical size estimate](../marked-annuli/incidence.md#4-a-size-bound-in-the-original-variables), with the same residue truncation just described. It matters here that this is an estimate of a pairing.

The set of high labels is a cylinder of the first profile since $`e_p<k_p`$. Thus $`\langle C f_{>e_p},g\rangle\ge0`$ by the row property in §1. Apply $`C`$ in (21), pair with $`g`$ and use (22). We obtain

```math
\sum_{p\in\mathcal B,\ p\le x}
\langle C E_p f,g\rangle
\ \ge\ H\langle C f,g\rangle-O(\sqrt{1+H}).
```

This diverges by (18), contradicting the absolute summability (16). The proof for a violation by the second profile interchanges the two roles. This proves Theorem 2.
