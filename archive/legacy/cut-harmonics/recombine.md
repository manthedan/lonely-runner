# Recombining before estimating the peak terms

[Main theorem](README.md#1-the-result) · [Individual cutoffs](cutoffs.md)

Assume that all three lists have the grid exclusion, with a common fixed positive exponent after decreasing $`\kappa`$. We prove (11) with $`G_3`$ replaced by $`R_3`$, as permitted by [Remaining terms §4](residual.md#4-what-remains).

## 1. A common exceptional set

Use [the partition](cutoffs.md#1-a-simultaneous-estimate) in each role. At first choose $`\tau`$ sufficiently small to use [Paired Peaks](../paired-peaks/README.md#1-event-theorem) in the following way. Except on a set of measure $`\ll H^{-c_1}H/N`$ for fixed $`c_1>0`$, whenever each of the three choices

```math
m_i\in\mathbb Z,\qquad \psi_i(m_i/U_i)\ne0,
  \qquad F_{B_i'}^+(m_i t)\ne0
```

is made at time $`t`$, with $`B_i'`$ a part in the corresponding list, we have

```math
(m_1,m_2,m_3)> T. \tag{14}
```

Indeed the individual magnitudes before cutting are at least $`H^{-\tau}/2`$. Use the paired result with multiplier bound large enough for all three supports, $`\asymp_*H`$, and a fixed small exponent $`\omega>0`$ with $`N^\omega\le H^{1/5}`$ and within that result's range. The upper bound on the multiplier scale is eventually $`N^{.4}`$. Outside the exceptional pairs the reduced heights of the ratios are at most $`N^\omega`$, whence $`|m_1|/(m_1,m_2,m_3)\le N^{2\omega}`$ by least common multiples. Take $`\tau`$ so small that the thresholds and union over pairs of parts preserve the paired result with a fixed saving. This yields (14).

Fix the partitions with (12) and (13) as in [the two square costs](cutoffs.md#4-two-different-square-costs), and take $`\gamma,\eta`$ sufficiently small as there. Let $`E`$ include the exceptional pairs just used. Also include, for every $`\ell`$ and $`i`$, the sets of original times $`t`$ for which the difference between residual and peak portions at $`u=d t`$ exceeds the corresponding threshold $`H^{-c_s}`$ or $`H^{-c_f}`$. We may arrange

```math
|E|\ll (H/N) H^{-c} \tag{15}
```

for a fixed $`c>0`$, with $`E`$ a union of polynomially many intervals. Indeed, the sets for each $`\ell`$ cost $`\ll H^{-\min(c_s,c_f)}D/N`$ by (12) in its separate forms. Use (3), or the same divisor count without the coefficients. To obtain the interval assertion, all Fourier sums and cutoffs here have polynomial Lipschitz bounds between polynomially many arc endpoints. Partition into sufficiently short equal intervals and split also at these endpoints. Take the intervals meeting the indicated events. The resulting union is covered by the events with thresholds halved, which satisfy the same estimates after decreasing exponents slightly. One can use the same construction for the exceptional pairs with the individual threshold $`H^{-\tau}/2`$. Values at isolated endpoints are immaterial.

## 2. The complement

In (11) use $`u=d t`$. On $`t\notin E`$, replace each remainder contribution $`R_{i,f}`$ by $`P_{i,f}`$ in turn, keeping $`R_{i,s}`$ unchanged. For each $`\ell`$ the absolute integral of the error is $`\lesssim H^{-c_f} D/N`$, using the pointwise difference and (8), (13) on the other two factors. Only then replace the translated portions by their peak sums. The absolute integral of this error is $`\lesssim H^{-c_s+\lambda}D/N`$, using the other bound of (13). These are sufficient by $`\lambda<c_s/10`$ and (3).

Now recombine the terms on the **same** complement for all $`\ell`$. At fixed $`t`$ their sum with the weights of (11) is

```math
\begin{aligned}
  \frac N H \sum_\ell \alpha_\ell\prod_i P_i(d t)
    =\frac N H\sum_{m\in\mathbb Z^3}
    1_{(B_1m_1,B_2m_2,B_3m_3)\le T}
    \prod_i\left(\psi_i(m_i/U_i)
    \sum_{B\in\mathcal B_i}F_{i,B}^+(m_i t)\right).
\end{aligned}
```

Indeed the summands with $`m_i=d e_i k_i`$ on the left use exactly these Fourier arguments and the original individual cutoffs. All other divisor terms vanish by the support or the coefficient condition. The right side vanishes by (14). This gives the desired saving on the complement.

## 3. Averaging over the exception

We estimate the original residual product on $`E`$. By (9), the part where some $`|R_i|\ge H^\beta`$ is negligible after summation for any fixed sufficiently small $`\beta>0`$. Take $`\beta<c/10`$ with $`c`$ from (15). For each fixed $`a`$ group $`d`$ in dyadic bands $`D_1\le d<2D_1`$, $`D_1`$ a power of two. Write $`m=H/D_1`$, so $`m/2<D\le m`$. We use the bound of [Box Outside (28)](../box-outside/remainder.md#1-averaging-the-exceptional-set)

```math
E_d(u)=\frac1d\sum_{j\bmod d}1_E((u+j)/d),\qquad
\mathcal E(u)=\frac1{D_1}\sum_{D_1\le d<2D_1} E_d(u),\qquad
\int\mathcal E^2\lesssim (m/N) H^{-c}. \tag{16}
```

Here is the verification. Cauchy on $`\widehat E_d(n)=\widehat{1_E}(dn)`$ and the divisor bound on $`dn`$ give $`\lesssim |E|/D_1`$ in the squared norm over polynomially bounded nonzero frequencies. Larger frequencies are negligible by the interval bound on $`E`$ if the polynomial range was chosen sufficiently large. The constant coefficient squared is $`|E|^2\le |E|/D_1`$, since $`D_1\lesssim H`$ and $`H^2/N`$ saves a power.

For fixed $`a`$ we have

```math
\int_{\mathbb T} \sup_d |R_1(u)|^2 du\lesssim m/N
```

over the participating $`d`$ in this band. For $`G_1`$ this follows from (8) with the test rescaled by $`d/D_1`$ and the same bound for its derivative in that scale, using the interval Sobolev inequality. Indeed the derivative only replaces the test by one with the same support and derivative bounds up to fixed factors. For $`Z_1`$, use (6) with the upper bound on the supremum squared obtained by summing the squared envelopes over all centers, using $`D\asymp m`$ and $`Y_1 M_1`$ varying by a factor at most two in the band. The calculation in (8) applies unchanged.

The normalized absolute bound for this band below the high levels is therefore

```math
\lesssim H^{2\beta}\frac N m
\int\mathcal E(u)\sup_d|R_1(u)|\,du
  \lesssim H^{2\beta-c/2}.
```

Here the integral over $`E`$ becomes one with weight $`E_d`$ after changing variables, and $`|\alpha_\ell|/d\lesssim1/D_1`$. Summing the subpower many bands and $`a`$ proves (11) when all three lists have the grid exclusion.
