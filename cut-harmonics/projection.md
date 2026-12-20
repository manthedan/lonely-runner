# A dispersed list against a grid

[Main theorem](README.md#1-the-result) · [Branch average](branches.md)

Suppose now

```math
V_3\subset g\mathbb Z,\qquad g\asymp_*H \tag{17}
```

for a positive integer $`g`$. Assume the first list satisfies, for some fixed $`0<\zeta<1`$,

```math
\max_{b\bmod g}\#\{v\in V_1:v\equiv b\bmod g\}
  \le N H^{-\zeta}. \tag{18}
```

By exchange the same proof works if the second list has this property. We prove (11) in this case, treating each $`\ell`$ separately. In particular, there is no dependence on a common angular exception across the divisors.

Use the projection

```math
\mathcal T_g f(u)=\frac1g\sum_{j\bmod g} f(u+j/g).
```

The sum $`G_3`$ is invariant under this projection. Use [the cutoffs](cutoffs.md#1-a-simultaneous-estimate) on the first list with $`\tau<\zeta/100`$ and take $`\gamma,\eta`$ as required there. Let

```math
W(u)=\sum_{k}\sum_{B\in\mathcal B}
|F_B(e_1 k u)|^2,
```

where $`k`$ ranges over the support of $`\psi_1(k/M_1)`$. We claim

```math
\int|\mathcal T_g W|^2
  \lesssim H^{-\zeta/3}D/N. \tag{19}
```

In the expansion only frequencies $`e_1 k(v-w)`$ divisible by $`g`$ remain. The constant coefficient is $`\lesssim D/N`$ by disjointness of the parts, and its square suffices. For each nonzero frequency there are subpower many choices of $`k`$, and then at most $`N`$ pairs. Thus each Fourier coefficient has modulus $`\lesssim1/N`$.

For a given $`k`$, let $`d_*=(g,e_1 k)`$. If $`d_*\le H^{\zeta/2}`$, the required condition $`v\equiv w\bmod g/d_*`$ gives at most $`N^2 H^{-\zeta/2}`$ pairs by (18). The number of remaining $`k`$ is $`\lesssim D H^{-\zeta/2}`$ since then $`(g,k)\gtrsim H^{\zeta/2}`$ and we can sum over the divisors of $`g`$. Allow $`N^2`$ pairs for each. Therefore the sum of absolute values of the nonconstant coefficients is $`\lesssim D H^{-\zeta/2}`$ after the normalization $`N^{-2}`$. Parseval gives (19).

For sufficiently small fixed $`b>0`$ we conclude that

```math
\Pr\{\min(|R_1|,|G_3|)\ge H^{-b}\}\ll H^{-b} D/N.
```

Indeed use (12) and take $`b<c/2`$ there. On the remaining event $`P_1\ne0`$, whence $`W\ge H^{-2\tau}/4`$. The set $`S=\{|G_3|\ge H^{-b}\}`$ is invariant and has measure $`\lesssim H^{2b}D/N`$ by (8). The required bound follows since

```math
H^{2\tau}\int_S W
  = H^{2\tau}\int_S\mathcal T_g W
  \lesssim H^{2\tau+b-\zeta/6} D/N.
```

By (9) applied to $`R_1R_2G_3`$ we may bound all three factors by $`H^{b/5}`$ at a power cost. On this event use either the preceding probability bound or a factor smaller than $`H^{-b}`$ and (8) on the other two. This proves the required power saving in the absolute integral, and gives (11) after (3).
