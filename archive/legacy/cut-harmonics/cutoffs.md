# One choice of individual cutoffs

[Expansion](expansion.md) · [Across divisors](recombine.md)

## 1. A simultaneous estimate

Take one of the lists satisfying the grid exclusion, using some fixed positive exponent $`\kappa`$. Suppress the role index except in the scales $`M_i,Y_i,e_i`$. Keep $`D=H/d`$, and the convention that there is no central part when $`D<H^\gamma`$. For $`B\subset V`$ write

```math
F_B(s)=N^{-1}\sum_{v\in B} c(v)e(vs),\qquad
F_B^+(s)=F_B(s)-T_{\xi_B}(F_B(s)),\qquad
T_\xi(z)=z\vartheta(H^{2\xi}|z|^2)
```

using the [smooth cutoff of Slice Peaks](../slice-peaks/README.md#1-setup). Thus $`|T_\xi|\le H^{-\xi}`$ and $`F_B^+`$ vanishes unless $`|F_B|>H^{-\xi_B}/2`$. We always have $`|F_B^+|\le |F_B|`$, and multiplication by any unit complex number commutes with the cutoff.

Fix arbitrarily small $`\tau>0`$. There is a partition $`\mathcal B`$ into at most $`H^\tau`$ parts with fixed exponents $`0<\xi_B<\tau`$ taking at most two values such that for all sufficiently small fixed $`\gamma>0`$ and $`0<\eta<\gamma/20`$, the sum

```math
P_i(u)=\sum_{k}\psi_i(k/M_i)\sum_{B\in\mathcal B} F_B^+(e_i k u)
```

satisfies

```math
\Pr\{|R_i-P_i|\ge H^{-c}\}\ll H^{-c}D/N \tag{12}
```

for some fixed $`c>0`$. The partition and exponents are independent of $`\ell`$, the weights and the profile. The estimate is uniform for subpower scalings as in Expansion.

## 2. Dependence on the lower multiplier exponent

We check the order of parameters in [Slice Peaks](../slice-peaks/partition.md#1-choosing-the-partition). As in [the scale convention](residual.md#1-the-high-levels), use $`H'\asymp_*H`$ in the cited results, uniformly bounding the relevant input scales. A cutoff defined by $`H^\xi`$ can be used there with exponent $`\xi\log H/\log H'`$ in a fixed closed interval of positive exponents when $`\xi`$ is fixed.

First take a single shifted progression as in [Slice Peaks Theorem 1](../slice-peaks/README.md#2-results). For its small-value sum $`L_{V,\xi}`$ the upper limit on $`\xi`$ in that theorem can be taken independent of the fixed lower multiplier exponent. The saving may depend on both. To see this, if it failed, choose a sequence of fixed cutoff exponents tending to zero and a separate positive lower multiplier exponent at each stage. The first part of [sampling at the progression step](../slice-peaks/sampling.md#1-a-projected-assignment) still applies within each stage, with the cutoff exponent fixed or in a closed positive interval. The square estimate applies there if (10) of that proof holds. Otherwise take the diagonal as in [the deduction of that inequality](../slice-peaks/sampling.md#2-an-upper-bound-on-the-denominators-times-the-width), with $`Q U>M_i (H')^{1/10}`$.

If $`M_i`$ has positive limiting exponent on this diagonal, the cited argument applies without change. If it has limiting exponent zero, the assignment cost bound gives $`Q U\lesssim M_i^2`$, an immediate contradiction. The same argument using closed intervals tending to zero allows the cutoff exponent to vary on a sufficiently small fixed closed interval bounded away from zero.

Second, for any list excluding short translated progressions at a fixed positive exponent, the cutoff upper limit in [Assigned Peaks Corollary 4](../assigned-peaks/deletion.md#1-statement) can also be taken independent of the fixed lower multiplier exponent. In that proof the [bound (5) on a single term](../assigned-peaks/README.md#2-large-fourier-values) applies uniformly even for $`M_i\ge1`$, since $`(Y_i/N) M_i\le N^{1-\epsilon'}`$ for a fixed $`\epsilon'>0`$. This is the only restriction on how small the upper cutoff exponent must be. It ensures a power saving on the assignment ratio of the set where the tapered sum differs from the original sum. The exponent saving for the full residual there may depend on the lower multiplier exponent. Use the smaller of the two savings in the sampling step. This proves the assertion whenever $`M_i`$ is at least a fixed positive power, even one chosen after the cutoff exponent. The smooth taper is allowed by taking the cutoff exponent strictly inside the range in that corollary, as in Slice Peaks. For subpower test bounds one may normalize the profile by a subpower dominating each fixed derivative eventually, using a diagonal choice.

## 3. The partition

Choose $`\xi_1\in(0,\tau)`$ sufficiently small for the shifted estimate above at tolerance $`\kappa/3`$, then put $`\gamma_1=\xi_1/4`$. We can suppose $`\kappa<1/4`$ by decreasing it. Use the shifted estimate on the scaled labels for $`D\ge H^{\gamma_1}`$, where $`M_i\ge(H')^{\gamma_1/2}`$.

For some fixed $`\lambda_0,\delta_0>0`$, the small-value estimate with saving $`\delta_0`$ continues to hold for any part $`B`$ of the following type before scaling,

```math
\begin{aligned}
  B&\subset b+g[-N H^{\lambda_0},N H^{\lambda_0}],\qquad b\in B,\\
  g&\le 2 h_i H^{\lambda_0},\qquad (b,g)\le h_i H^{-\kappa/2}.
\end{aligned} \tag{A}
```

Indeed if this failed take $`\lambda_0,\delta_0\downarrow0`$ and successively large instances. The scaled part has step $`e_i g`$, label scale $`Y_i/N=e_i h_i`$ and common divisor $`e_i(b,g)`$. Thus the diagonal satisfies the shifted estimate, a contradiction. The estimate used here on the small-value sum alone has no dependence on the eventual subtraction cutoff in (5).

Take $`\lambda>0`$ sufficiently small compared to $`\lambda_0,\delta_0,\kappa,\gamma_1,\tau`$. Remove successive parts of at least $`N H^{-\lambda}`$ labels in translated progressions of length at most $`N H^\lambda`$. Each satisfies (A) by counting points in the label interval and using the grid exclusion as in [Slice Peaks §1](../slice-peaks/partition.md#1-choosing-the-partition). Use $`\xi_B=\xi_1`$ on each. These parts number at most $`H^\lambda`$.

For $`D<H^{\gamma_1}`$ each such small-value sum is bounded pointwise by $`\lesssim D H^{-\xi_1}`$, also sufficient after summing. The central part of any removed piece is negligible at all required scales. Indeed when $`D\ge H^\gamma`$, for $`q`$ in (5) the relative mass $`\nu_q`$ of scaled labels divisible by $`q`$ satisfies

```math
q\nu_q\lesssim e_i(b,g)H^\lambda+q/N
  \lesssim H^{1-\kappa/3}.
```

When such labels exist $`(q,e_i g)\mid e_i b`$, and the allowed indices lie in a residue class modulo $`q/(q,e_i g)`$. This proves the bound. Thus the central square estimate of (8) saves a factor $`H^{-\kappa/3}`$, sufficient by Chebyshev even after summation over the removed parts.

Take any remainder as one final part. The scaled remainder has the same translated progression exclusion at exponent $`\lambda`$ as the original, since the inverse image under multiplication by $`e_i`$ lies in one progression of at most the original length. Choose a sufficiently small $`\xi_2\in(0,\tau)`$ for it by §2, and take any sufficiently small fixed $`\gamma<\min(\gamma_1,\xi_2/4)`$. For $`D\ge H^\gamma`$ the estimate there now applies to $`M_i\ge(H')^{\gamma/2}`$ with the desired subtraction, using the pointwise comparison in [Remaining terms §3](residual.md#3-a-bounded-central-term-and-a-residual). For smaller $`D`$ we use the trivial bound $`\lesssim D H^{-\xi_2}`$ and no subtraction. Summing proves (12). By decreasing $`\lambda`$ at the outset we have at most $`H^\tau`$ parts.

## 4. Two different square costs

For clarity, in a fixed partition we distinguish the translated pieces from the one remainder. Write

```math
R_i=R_{i,s}+R_{i,f},\qquad P_i=P_{i,s}+P_{i,f}
```

for the two respective contributions, using linearity of the prescribed subtraction in the list. Empty contributions are zero. Both residual portions satisfy (8) separately. In (12) we may keep the two errors separate. Moreover when several grid exclusions have a common exponent, use the same $`\xi_1,\gamma_1,\lambda`$ in the roles. The proof permits a saving $`c_s>0`$ for

```math
R_{i,s}-P_{i,s}
```

chosen before $`\lambda`$ is made sufficiently small. Indeed the savings $`\delta_0`$, $`\xi_1-\gamma_1`$ and the central square gain for the removed pieces are all fixed before taking $`\lambda`$. Fix $`c_s`$ smaller than one tenth of all three savings and take $`\lambda<c_s/10`$, decreasing it further as needed. On summation the level and measure bounds of (12) hold with exponent $`c_s`$ for this difference. Only on the final remainder do we need a possibly much smaller exponent $`c_f>0`$ chosen after $`\lambda,\gamma,\eta`$.

We claim

```math
\|P_{i,f}\|_2^2\lesssim D/N,\qquad
\|P_{i,s}\|_2^2\lesssim H^\lambda D/N. \tag{13}
```

For any one part $`B`$, put $`f(u)=F_B^+(e_i u)`$. The taper is bounded by one as a scalar multiplier, so $`\|f\|_2^2\lesssim |B|/N^2`$. Also

```math
|\widehat f(0)|\lesssim
H^\tau\int|F_B|^2\lesssim H^\tau |B|/N^2,
```

by the lower threshold when $`F_B^+`$ is nonzero. The part of $`P_i`$ on $`B`$ has squared norm $`\lesssim D |B|/N^2`$. Indeed its constant coefficient has square $`\lesssim D^2 H^{2\tau}|B|^2/N^4`$, which suffices by $`D H^{2\tau}\le N`$ for small $`\tau`$. At nonzero frequencies sum the modes $`j`$ of $`f`$ through a sufficiently large fixed power of $`N`$. A frequency $`j k`$ has only subpower many representations in that range, so Cauchy and Parseval give the claimed bound. The discarded modes have arbitrarily small power cost by choosing the truncation sufficiently large. The derivative of $`f`$ is polynomially bounded uniformly, by the bounded first derivative of $`T_\xi`$ and the polynomial frequencies. Hence the squared norm beyond frequency $`N^R`$ is $`O(N^{-2R+O(1)})`$ for any fixed $`R>0`$, and summing over $`k`$ costs at most a fixed power. This proves the claim per part. Use Cauchy over at most $`H^\lambda`$ disjoint translated pieces and the separate estimate on the remainder to get (13).
