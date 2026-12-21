# Sampling the low Fourier values at a scalar peak

[Main results and proof index](README.md)

This estimate concerns trigonometric polynomials of degree at most $`N H^{o(1)}`$. It has no assumption on translated arithmetic progressions.

## 1. The estimate

Fix $`C>4`$, $`0<\chi<.01`$, and let $`H\to\infty`$, $`H^{3-o(1)}\le N\le H^C`$. Put

```math
\nu=\chi/10^5,\qquad \beta=\chi/20,\qquad X=H^{1+4\nu}.
```

Take circle intervals I of length $`O(1/(NH))`$ on a regular mesh of step comparable to $`1/(NH)`$, a bounded number per mesh point, each within $`O(1/(NH))`$ of its point. Call the N equal circle intervals of length $`1/N`$ the bins. Let S be any set of $`\le H^{8\nu}`$ bins. Use any family $`\mathcal J`$ of the intervals I such that, for each of them, there are $`\alpha\in I`$ and an integer $`H^{1-4\nu}\le k\le X`$ with $`k\alpha`$ in a bin of S.

For

```math
P(t)=\frac1N\sum_{|n|\le N H^{o(1)}}p_n\mathrm e(nt),
  \qquad |p_n|\le H^{o(1)},
```

write $`P_{I,m}=\sup_{\alpha\in I}|P(m\alpha)|`$. Then

```math
\sum_{I\in\mathcal J}\frac1{NH}
\sum_{1\le m\le C_1 H}\min(P_{I,m}^2,H^{-2\chi})
  \le \frac{H^{1-\chi/30}}N \tag{1}
```

for every fixed $`C_1>0`$ and all sufficiently large H. Reversal of the phase is allowed.

## 2. Branches and multiplicities

Use $`\lesssim`$ for estimates allowing loss $`H^{o(1)}`$. For bin centers t let

```math
M_t=\min\left(H^{-\chi},
  \sup_{\|u-t\|\le H^{5\nu}/N}|P(u)|\right).
```

Then $`\sum_t M_t^2\lesssim H^{5\nu}`$. Indeed the sum on the original bins of the suprema of $`|P|^2`$ is at most $`N\int |P|^2+2\|P\|_2\|P'\|_2\lesssim1`$, by integration of the derivative and Parseval. Each original bin meets $`O(H^{5\nu})`$ of the enlarged bins.

Fix a center s of one bin of S. For each k as above use the k preimages of this bin, with centers $`(s+j)/k`$, $`0\le j<k`$. At most $`O(H^{4\nu})`$ intervals I meet each preimage. For each $`1\le m\le C_1 H`$ assign the point $`m(s+j)/k`$ to the bin of center t. For every I meeting the preimage we have

```math
\min(P_{I,m},H^{-\chi})\le M_t
```

because $`m/k\ll H^{4\nu}`$.

Split dyadically $`D\le (m,k)<2D`$ and put $`R=X/D`$. Write $`k=dr,m=dn`$, $`(n,r)=1`$. In the band let $`A_t`$ be the number of assignments to t, counting $`k,m,j`$. For fixed $`n,r\le R`$ the points $`n(s+j)/r`$ give r different values separated by $`1/r`$, with d repetitions. Since $`r<N`$ there are $`O(D^2)`$ assignments to t for that pair of indices, including all d. Any such assignment requires

```math
\|n s-r t\|\le R/N. \tag{2}
```

In particular $`A_t\ll D^2 R^2=X^2`$.

## 3. Gaining a power

For $`R\le H^{2\beta}`$ the total number of assignments is $`O(D R^2 X)=O(X^2 R)`$. Thus the bound by $`H^{-\chi}`$ gives

```math
\sum_t A_t M_t^2\ll X^2 H^{2\beta-2\chi}.
```

For larger R, if for some fixed n at least $`R H^{-\beta}`$ integers r solve (2), the [filling lemma](../paired-peaks/README.md#5-comparable-steps-and-near-rational-centers) gives $`1\le q\ll H^\beta`$ with

```math
\|q j t\|\ll H^\beta R/N\qquad(1\le j\le R).
```

Indeed each $`qj`$ is a sum of $`O(H^\beta)`$ differences of the selected indices. Since the displayed upper bound tends to zero, consecutive nearest integers give $`\|q t\|\ll H^\beta/N`$. There are at most $`O(H^{3\beta})`$ exceptional bin centers t, by counting q and the intervals around the q fractions, each of radius $`O(H^\beta/(qN))`$. For all other t we have $`A_t\ll D^2R^2 H^{-\beta}`$. Consequently

```math
\sum_t A_t M_t^2
  \lesssim X^2 (H^{3\beta-2\chi}+H^{5\nu-\beta})
```

in either range. Multiply by $`O(H^{8\nu+4\nu}/(NH))`$ for the choices of s, the possible intersecting intervals per preimage and the normalization. Sum over dyadic D. The larger power is at most $`H^{1+25\nu-\beta+o(1)}/N`$, which proves (1).
