# Combining ordinary and rightward tests on the same rows

[Statement and proof map](../README.md)

This supplement supplies additional prime-power intercepts in the notation of [the prime chapter](../caps.md) and gain55.md. For the four small primes it applies on $`0.06\le\eta\le0.068`$, provided $`b\le0.082`$, $`b-2b^2>\eta+10^{-6}`$ and $`0.0146\le0.21b`$. It requires no hypothesis on the height. The other arguments giving the global threshold must be checked separately.

Use two triples $`W_i,B_i,E_i`$ with flag $`i=0,1`$, corresponding to $`r=1+i`$ in (4). These are the first six arrays of each [data entry](data.py), in units of one millionth, followed by $`k,u,d',m,l`$ as in (16). Each triple is allowed zero profiles, interpreted as omission of that test. Write $`w_i,\beta_i,\epsilon_i`$ for the three terminal masses. Normalize $`w_0+w_1=1`$. For each flag use (4) separately, taking its $`W_i`$ on $`\mathcal W`$ and the same center-dependent multipliers as (15) on $`\mathcal A`$. Add the two row estimates **before bounding their kernels**. Thus in (16) each $`K_W,R_W,R_o,R_z`$ means the sum of both flags evaluated on the same pair. The shift term occurs only once.

Put $`v=\eta-J`$, $`C'=\min(C,\eta+v)`$ as in the prime chapter and

```math
H_i=\max(0,p\beta_i-w_i,p\epsilon_i/(p-1)-w_i).
```

The total charge in (15) is bounded by

```math
\eta+w_0v+H_0 C'+H_1\min(\eta,C')+(2+2H_0+2H_1)\delta.
```

Indeed each flag pays its baseline $`w_i`$ times the corresponding full charge. The excess is supported on $`\mathcal A`$ with coefficient at most $`H_i`$ there. For the rightward test the charge on that set is at most $`\min(\eta+\delta,C)`$ and $`0\le C-C'\le2\delta`$. By (4a) the two transported errors together cost at most $`2\cdot9\cdot3.6\cdot10^{-7}`$ since all weighted slopes are at most nine. With $`H_i\le5`$, $`0<k\le4`$, the shift error $`8k\delta`$ and the displayed charge error fit, together with transport, in $`\Delta_h=0.000007`$.

Write $`a=1+\eta-q`$, $`\sigma=\min(1,z^2/b^2)`$ and $`B_*=\beta_0+\epsilon_0+\beta_1+\epsilon_1`$. The sharpened (17) becomes

```math
\begin{aligned}
  a+qB_*+k\big(a-\eta-a^2+\max(C'-v,2(v-C'))\big)
  &-d'a^2-maq-lq^2\\
  &-\sigma b^2\left((u-d')_++k/(p-1)\right)\\
  &\le \eta+w_0v+H_0C'+H_1\min(\eta,C')+\Delta_h.
\end{aligned}
```

The left side less the right is a concave quadratic in $`q`$, with negative leading coefficient $`-(k+d'+l-m)`$. The same vertex argument as for (P1) in the prime chapter yields intercepts $`\alpha_p`$ after the same small-prime widening. On $`J_0\le J\le J_1`$ use $`J=J_0,J_1`$, $`C'=0,v,\eta,\eta+v`$, $`\sigma=0,1`$ and $`q=\eta+b+1/p,\alpha_p+\tau C'+w_p\sigma`$, with $`w_p`$ the prime-specific widening from that chapter. The test without widening uses $`\sigma=1`$ throughout. The maxima and minimum in the display are affine on these strips. Positivity at all vertices suffices even when the two $`q`$ endpoints exchange order. [The exact scalar implementation](lifts.py) checks both variants and takes the stronger one. The result may be minimized with any other valid intercept at that prime. The main verifier passes $`\tau`$ into *\_joint* for each variant. The function *hybrid* uses $`\tau=1`$.

For example, with $`\eta=1/15`$, $`b=.079219`$ and $`J=.045`$ the results for $`p=2,3,5,7`$ are

```math
.281242,\quad .209335,\quad .184355,\quad .172717.
```

At $`J=.055`$ the four results are $`.265964,.205186,.182369,.170361`$.

## Checking the pair bounds

[The analytic tails](profiles.py) use the sums of the corresponding rows in Section 9 of gain55.md. Each positive profile is treated with its own traversal parameter, and each unbounded-grid error is added to its counterpart. The [exact bounded calculation](profiles.cpp) also adds both flags, before symmetrization and before comparison to a single row cap. All arrays have 18 pieces on the same grid. On any cell in the old arrangement the sum of both positive-part contributions is still convex along a line segment before the bilinear term is subtracted. The rising-edge comparison therefore works unchanged.

The [launcher](../verify.sh) includes all nine tests. See the [expected output](../replay.out).
