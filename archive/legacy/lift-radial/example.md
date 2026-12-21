# A fixed irrational frequency

[Theorem](README.md) · [Sharp intervals](sharp.md)

The vanishing Fourier supremum cannot in general be replaced by cancellation on every fixed scaled box and fixed congruence class. Here is an example in the Haar model. Take $`H`$ tending to infinity through integers, $`L_1=L_2=L=H^4`$, $`N=L^2`$, $`\beta=\sqrt 2`$ and

```math
b(j)=e(-\beta j_1)
```

on primitive points in $`[0.7L,0.8L]\times[0.2L,0.4L]`$, with zero elsewhere. The number of these points is $`\gg N`$. Indeed imposing primitivity at the primes up to $`R`$ gives density $`\prod_{p\le R}(1-p^{-2})`$ for fixed $`R`$ in the limit, and the other exclusions cost $`O(N\sum_{p>R}p^{-2})`$. The finite sieve and a geometric sum along each fixed progression in $`j_1`$ give the stated weaker cancellation after division by $`N`$, on sending $`R`$ to infinity. The full Fourier supremum stays positive by evaluating at $`(\beta,0)`$.

Fix $`A>0`$ and consider

```math
Y(u)=\frac H N\sum_j b(j)1_{\{\|j\cdot u\|\le A/H\}},
  \qquad Y_0=Y-\mathbb EY.
```

Here $`\mathbb EY=o(1)`$ by the weaker cancellation, and $`\|Y_0\|_2^2\ll_A H/N`$ since the phases of any two distinct supported indices are independently uniform. Indeed the indices are primitive and in the positive quadrant, so any two are linearly independent.

Choose a real smooth function $`a`$ supported in $`(0.6,0.9)\times(0.1,0.5)`$ and one on the scaled rectangle supporting $`b`$. Take a compact interval $`J`$ of positive length inside $`(0,1/(2A))`$. Use the test

```math
G_0(u)=\sum_{m/H\in J}\frac1N\sum_{\ell\in\mathbb Z^2}
a(\ell/L)e(m\ell\cdot u-\beta\ell_1).
```

The inner normalized sum is bounded by a constant times

```math
(1+L\|m u_1-\beta\|+L\|m u_2\|)^{-5}
```

by Poisson summation. Thus $`\|G_0\|_1\ll H/N`$ and $`\|G_0\|_\infty\ll1`$. For the second bound, all but at most one $`m`$ have $`\|m u_1-\beta\|\gg_J H^{-2}`$. Otherwise eliminating $`u_1`$ from two such approximations would contradict $`\|r\sqrt2\|\gg 1/r`$ for $`r=|m-m'|`$, which follows by taking the difference of the integer squares $`2r^2`$ and the square of the nearest integer to $`r\sqrt2`$.

In the pairing $`\int Y_0\overline{G_0}`$ only $`n j=m\ell`$ can occur for a nonzero harmonic $`n`$ of the strip. This requires positive $`n`$ divisible by $`m`$ since $`j`$ is primitive. The supports force $`n=m`$ and $`j=\ell`$. Hence

```math
\int Y_0\overline{G_0}=
  \frac{|\operatorname{supp} b|}{N^2}
\sum_{m/H\in J}\frac{\sin(2\pi A m/H)}{\pi m/H}\gg_A H/N,
```

taking $`J`$ fixed in terms of $`A`$. On $`|Y_0|\le 2\delta`$ the absolute contribution is at most $`2\delta\|G_0\|_1`$. Choose $`\delta>0`$ small enough to leave at least half of the lower bound. On the remaining set use Cauchy–Schwarz with $`\|Y_0\|_2`$ and the supremum bound for $`G_0`$. It follows that $`\Pr(|Y_0|>2\delta)\gg H/N`$ and hence $`\Pr(|Y|>\delta)\gg H/N`$ as claimed.
