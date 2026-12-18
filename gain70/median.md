# Accounting for unequal prime-power costs

[Statement and proof map](README.md)

Use the notation of [the high-speed argument](high.md), especially (H7) and (H8). For $`p\in\{2,3\}`$ on every rectangle with $`\ell_1\le0.16`$ we use the following improvement. The argument applies whenever the coefficient $`\beta`$ below is positive.

## 1. A weighted median

Give a selected integer $`u`$ divisible by $`p`$ the mass $`m_u=w_u/N`$. Write

```math
q=q_p,\quad e=e_p,\quad a=\alpha_p,\quad
F_u=F_{p,\nu_p(u)}(u/N),\quad A=A_{p1},\quad
\beta=(a-\ell_1)/2>0.
```

Then $`F_u\ge A`$, $`e\le\ell_1`$, $`q+e\le a`$. Choose a weighted median $`C_p`$ of the $`F_u`$, or use $`A`$ if $`q=0`$. In particular it minimizes the sum of absolute deviations, as follows by moving the center from the median and considering the half of the mass on the opposite side. Thus

```math
L=\sum m_u|F_u-C_p|\le\sum m_u(F_u-A),\qquad
\sum_{u,u'}m_um_{u'}|F_u-F_{u'}|\ge qL.
```

The latter follows by taking each $`F_{u'}`$ as a trial center.

Using twice the minimum as the sum minus the absolute difference gives

```math
\begin{aligned}
  \sum_{u,u'}m_um_{u'}\min(F_u,F_{u'})+e\sum_u m_u F_u
  &\le(q+e)\sum_um_u F_u-qL/2\\
  &\le a\sum_um_u F_u-\beta L.
\end{aligned}
```

Indeed $`a-q-e+q/2\ge(a-e)/2\ge\beta`$. This estimate concerns the full minimum in (H7), so the correction for both positions below $`0.74p`$ still applies. It follows that (H8) holds with the following reduction of the exponent at positive valuations for this prime,

```math
\widetilde H_{pj}(x)\ \longmapsto\
\widetilde H_{pj}(x)-\beta|F_{pj}(x)-C_p|. \tag{M}
```

The term involving $`F_{pj}(x)`$ remains an increasing function of this cost because $`a>\beta`$. This will justify the extension from truncated valuations and the rounding used below.

## 2. A uniform local factor

In the notation of [the Fourier estimate](spectrum.md), put

```math
g_j=a(F_{pj}(x)-A)-\beta|F_{pj}(x)-C_p|\qquad(j\ge1).
```

Use the zeroth moment as an upper bound for **every** local frequency at this prime. The desired bound is therefore

```math
(1-1/p)\left(1+e^h\sup_{c\in\mathbb R}
  \sum_{j\ge1}m_j e^{-\beta|f_j-c|}\right),
  \qquad m_j=p^{-j}\exp(a(f_j-A)),\quad f_j=F_{pj}(x).
```

One may increase $`f_j`$ and decrease $`A`$ before computing it, by the preceding monotonicity. The median is allowed to vary with the original list.

Let $`n`$ be the first index with $`p^n\ge2^{62}`$. For $`j<n`$ take rounded upper costs as in [verify.py](verify.py), with unit $`1/Q`$. For $`j\ge n`$ replace the costs by

```math
f_j=b+j d,
```

where $`b,d`$ are upper bounds for $`b'_0,\gamma\log p`$ in these units. Thus $`f_n`$ bounds all preceding costs, $`d>0`$, and $`e^{ad}<p`$ by a direct check. Each mass $`m_{n+k}`$ is at most $`m_n`$. Round the masses up through $`n`$ and put $`\sigma=e^{-\beta d}<1`$, also rounded up.

For $`c\le f_n`$ the entire tail starting at $`n`$ is bounded by the single term

```math
\frac{m_n}{1-\sigma}e^{-\beta|f_n-c|}.
```

For this purpose replace the last mass by $`m_n/(1-\sigma)`$, rounded up. On this half-line the maximum of the resulting finite sum is attained at a cost $`f_j`$, since the sum is convex between consecutive costs and tends to zero at negative infinity.

For $`c\ge f_n`$ the upper sum formed by replacing all tail masses by $`m_n`$ is convex on the intervals $`[f_{n+k},f_{n+k+1}]`$. At $`c=f_{n+k}`$ it is at most

```math
\sigma^k L_0+
  m_n\left(\frac{1+\sigma}{1-\sigma}
  -\frac{\sigma^{k+1}}{1-\sigma}\right),
  \qquad L_0=\sum_{j<n}m_j e^{-\beta(f_n-f_j)}.
```

This uses upper bounds on the individual geometric terms. It is affine in $`\sigma^k`$. Its value at one is covered by the previous calculation at $`f_n`$, and the endpoint at zero gives $`m_n(1+\sigma)/(1-\sigma)`$.

For the finite maximum sort the first $`n`$ entries by increasing cost. The left partial sum evaluated at the next knot is obtained by multiplying by $`e^{-\beta(f_{j+1}-f_j)}`$ and adding the new mass. The analogous backward scan includes all terms to the right. [The local calculation](median.py) performs these two scans with upper rounding, tests the additional endpoint just proved, and uses the resulting bound for each of the Fourier frequencies.
