# A periodic bound for the positive part of a logarithm

[Statement and proof map](README.md)

We prove the refinement of the log estimate used in the [final comparison](entropy.md). This is also a way of bounding a weighted log sum in other settings where the underlying coordinates are independent after averaging.

## 1. The positive part bound

Let $`V`$ be a real random variable with $`\mathbb E e^V<\infty`$ and put

```math
D_k=\left|\mathbb E e^{(1+ik/2)V}\right|,\qquad k=0,1,\ldots.
```

For any real $`b`$ and positive integer $`K`$,

```math
\mathbb E(b+V)_+
  \le\frac{e^b}{e}\min\left\{D_0,\quad
  \frac{e}{4\pi}\left((1+8/K)D_0+
  \sum_{k=1}^K\frac8{4+k^2}D_k\right)\right\}. \tag{S1}
```

Indeed $`R(t)=t_+e^{-t}\le1/e`$. Also its periodization

```math
\sum_{j\in\mathbb Z}R(t+4\pi j)
```

dominates $`R`$ pointwise. This continuous periodic function has Fourier coefficients

```math
\frac1{4\pi}\int_0^\infty t e^{-t-ikt/2}\,dt
  =\frac{1}{4\pi(1+ik/2)^2}.
```

The Fourier series is absolutely convergent. Multiply by $`e^{b+V}`$, substitute $`t=b+V`$, take expectations and bound by the absolute values of the resulting terms. Pair opposite frequencies and use $`D_k\le D_0`$ and $`\sum_{k>K}k^{-2}\le1/K`$ to prove (S1).

## 2. Independent valuations and upper sums

At position $`x`$, take

```math
V=\sum_{p\le P_s}\widetilde H_{p,\nu_p}(x)
```

with independent $`\Pr(\nu_p=j)=(1-1/p)p^{-j}`$ for $`j\ge0`$. Thus the $`D_k`$ in (S1) are products over primes. Denote by $`Y_*(x)`$ the minimum in braces for $`K=128`$, or any certified upper bound on the left side of (S1) in units $`e^b/e`$ uniformly in $`b`$.

Rounding needs some care since complex moments need not increase with their entries. We round **before** applying (S1), by using monotonicity of the positive part. For a prime using (M), take [the uniform factor](median.md#2-a-uniform-local-factor) at every frequency, with the same upper rounding of $`h`$ as below. For each remaining prime write $`\widetilde H_{pj}(x)=h+g_j`$ for $`j\ge1`$, where

```math
h=\theta_p-Tr(x)\omega_p/\kappa-2T\tau_p\mathbf1_{50x<37p},
  \qquad g_j=\alpha_p(F_{pj}(x)-A_{p1}).
```

The entry at zero is zero. Let $`j_*`$ be the first exponent with $`p^{j_*}\ge2^{38}`$. For $`j\le j_*`$ use rounded upper bounds on $`h,g_j`$ on each integration cell, in units $`1/Q`$ for $`Q=10^{14}`$. We only need $`h`$ rounded up once for this prime and cell. For $`j>j_*`$ round up $`h`$ in the same way and keep the true value of $`g_j`$. This change increases the positive part. Next increase the mass of each positive exponent $`j\le j_*`$, omitting the common factor $`1-1/p`$, so that its **exponentially weighted** mass becomes

```math
\frac{e_* m_j}{Q^2},\qquad
e_*\ge Q\exp(h),\qquad m_j\ge Q p^{-j}\exp(g_j),
```

using the rounded exponents and integer upper bounds $`e_*,m_j`$. The increased mass is at least the original $`p^{-j}`$. These operations upper bound the positive part for every $`b`$. Inequality (S1) applies without change to finite nonnegative measures, by rescaling.

Since $`p^{j_*}\ge Y`$, the full cost $`G_{pj}`$ increases linearly with $`j`$ on the tail. An upper bound in the same units for the remaining exponentially weighted mass is $`e_*m_\infty/Q^2`$, where

```math
m_\infty\ge
  m_{j_*}^{\mathrm{full}}
  \frac{p^{\gamma\alpha_p}}{p-p^{\gamma\alpha_p}}.
```

The superscript means using $`G_{p,j_*}`$ for $`F_{p,j_*}`$. Use this tail bound also for the absolute value of the remaining complex sum.

Consequently each local factor for frequency $`k`$ can be bounded above by

```math
\frac{1-1/p}{Q^2}\left(
  \left|Q^2+e_* e^{ikh/2}\sum_{j=1}^{j_*}m_j e^{ikg_j/2}\right|
  +e_*m_\infty\right). \tag{S2}
```

In (S1) use these bounds for the products, including at frequency zero.

## 3. Integer arithmetic for the complex phases

The code is [spectrum.py](spectrum.py). For an input $`v`$ representing either rounded exponent, $`|v|\le256`$, it computes approximations to $`e^{ikv/2}`$ for $`1\le k\le128`$ in units $`1/R`$, $`R=10^{18}`$. Throughout, an error in the complex plane means Euclidean distance. The following estimates give an error of at most $`10^9`$ units.

* Sum the Taylor expansion of $`\exp(iv/256)`$ through degree $`18`$. Form each term from the last one by multiplication by $`iv/(256j)`$, rounding down in both coordinates after each step. Term $`j`$ has error at most $`2j`$ units by induction. The analytic remainder is at most $`2/19!`$ in absolute value, less than $`17`$ units. Thus the sum has error below $`400`$ units.
* Square seven times to reach $`\exp(iv/2)`$. Each step with input error $`u\le R`$ units has error at most $`3u+2`$ units. Seven steps stay below $`10^6`$ units.
* Multiply by this last approximation successively. With error at most $`10^9`$ units so far, each step increases the bound by at most $`2\cdot10^6+2`$ units. This proves the claimed error throughout.

In (S2), multiplying two approximate phases therefore costs at most $`3\cdot10^{-9}`$ in absolute value. After summing with the indicated coefficients, add

```math
\left\lceil 3\cdot10^{-9} e_* \sum_{j=1}^{j_*}m_j\right\rceil+3
```

to the integer approximation of the modulus inside (S2) for $`k\ge1`$. The final three units cover rounding down the two coordinates and the integer square root, since $`\sqrt2+1<3`$.

Each upper factor of (S2) is rounded up in units of $`10^{-12}`$. When a local factor changes we divide out its old positive integer value from the full product and multiply by its new value, maintaining an exact integer product at this scale. The weights $`8/(4+k^2)`$ and $`8/K`$ are rounded up at the same scale. We use $`e/(4\pi)<0.21634`$, verified from $`e<2.71829`$ and $`\pi>3.14159`$. For the latter use $`\pi=16\arctan(1/5)-4\arctan(1/239)`$ and alternating sums. The identity follows by the tangent addition rule. The resulting upper bound $`Y_*(x)`$ is rounded up in units $`1/Q`$.

The [final comparison](entropy.md) specifies the integration cells, changes of the local factors, and rounding of the remaining real quantities.
