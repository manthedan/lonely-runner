# A mixed Fourier estimate on rearranged shells

[Main results and proof index](README.md)

## 1. Shells and measure

Let $`X=\mathbb Q_p^d`$, $`Q=p^d`$, $`U=\mathbb Z_p^d\setminus p\mathbb Z_p^d`$ and $`L=1-Q^{-1}`$. Use Haar measure with $`\mathbb Z_p^d`$ of measure one. Choose the additive character $`\chi`$ on $`\mathbb Q_p`$ with kernel $`\mathbb Z_p`$ given by exponentiating the negative-degree part of the base-$`p`$ expansion with factor $`2\pi i`$. Use the transform

```math
\widehat f(\xi)=\int_X f(x)\chi(x\cdot\xi)\,dx.
```

Inversion with the opposite sign and Plancherel hold on locally constant compactly supported functions. Indeed the transform of the indicator of $`a+p^m\mathbb Z_p^d`$ is $`Q^{-m}\chi(a\cdot\xi)1_{p^{-m}\mathbb Z_p^d}(\xi)`$ by character orthogonality. This proves inversion by linearity and hence Plancherel by integration.

Let $`k\ge3`$, $`q=k/(k-1)`$ and let $`f`$ be such a test function. For each integer $`j`$ choose a measurable map $`v_j:(0,L)\to U`$ taking Lebesgue measure to restricted Haar measure. We claim

```math
\left\| \left(Q^{-j/k}\widehat f(p^j v_j(t))\right)_j
\right\|_{L^k_t(\ell^q_j)}
  \le\left(1+\frac{2+(k-2)/k^2}{Q^{1/(k+1)}-1}\right)
\|f\|_q. \tag{1}
```

This implies the rearranged bound (5) of the main text. On each shell the absolute value of the Fourier transform is constant on each member of some finite partition into cosets in $`U`$. Order these cosets by decreasing value and give each an interval of its measure in $`(0,L)`$. Send an interval to its coset with uniform measure, for instance using the base-$`p`$ digits of its rescaled parameter interlaced among the $`d`$ coordinates. The maps may depend on $`f`$.

## 2. Analytic family

Normalize $`\|f\|_q=1`$. Take a finite set of indices and simple functions $`g_j(t)`$ with $`\|(g_j)_j\|_{L^q_t(\ell^k_j)}=1`$. By duality, approximation and then monotone convergence, it suffices to bound the absolute value of

```math
\sum_j Q^{-j/k}\int_0^L
\widehat f(p^j v_j(t))g_j(t)\,dt
```

by the constant in (1).

Write $`f(x)=h(x)^{1/q}A(x)`$ and $`g_j(t)=w(t)^{1/q}B_j(t)`$ where $`h,w`$ are probability densities, $`|A|=1`$ and $`\sum_j|B_j|^k=1`$ on their respective supports. Use zero coefficients outside the selected indices. Put

```math
r=Q^{-1/(k+1)},\qquad
b_j(t)=\sum_{\ell\ge j}r^{\ell-j}|B_\ell(t)|^k.
```

Thus $`|B_j|^k\le b_j`$, $`b_j\ge r b_{j+1}`$ and $`\sum_j b_j=1/(1-r)`$ on the support of $`w`$.

On $`0\le\Re z\le1`$ take

```math
F(z)=\sum_j\int_{X\times(0,L)}
\chi(p^j x\cdot v_j(t))
(hw)^{1-z/2}(b_j Q^{-j})^{z/2}
  \frac{A B_j}{b_j^{1/k}}\,dx\,dt,
```

omitting zero terms. This is bounded and analytic since we have only finitely many indices and positive amplitude values. At $`\theta=2/k`$ it is our pairing.

On the right boundary $`z=1+iy`$ the common Fourier input is $`h^{1/2-iy/2}A`$, of $`L^2`$ norm one. For its transform the sum of squared $`L^2_t`$ norms over the indices with normalization $`Q^{-j/2}`$ is at most one, by the measure assumption on $`v_j`$, disjointness of the shells $`p^j U`$ and Plancherel. The other factors have total squared norm

```math
\int_0^L w\sum_j b_j^{1-2/k}|B_j|^2\,dt
  \le (1-r)^{-(1-2/k)}
```

by Hölder. Therefore

```math
|F(1+iy)|\le (1-r)^{-(1-2/k)/2}
  \le 1+\frac{k-2}{2k}\frac{r}{1-r}, \tag{2}
```

by Cauchy–Schwarz and concavity.

## 3. The other boundary

The strip Poisson formula expresses $`F(\theta)`$ as the sum of its boundary integrals against the positive harmonic measures $`\omega_0,\omega_1`$ on the two sides, parametrized by $`y=\Im z`$. To see this directly, map the strip to the upper half-plane by $`e^{i\pi z}`$ and then to the disk, taking $`\theta`$ to the center. Apply the mean value formula and bounded convergence, ignoring the two boundary points for the ends of the strip. The masses are $`1-\theta`$ and $`\theta`$ by the constant and linear harmonic functions.

On the left boundary the transform of the measure is

```math
K(s)=\int e^{iys}\,d\omega_0(y)
  =\frac{\sinh((1-\theta)s)}{\sinh s},
  \qquad K(0)=1-\theta.
```

Indeed the bounded harmonic extension of $`e^{iys}`$ on the left and zero on the right is $`e^{iys}\sinh((1-\Re z)s)/\sinh s`$ for $`s\ne0`$. This $`K`$ is even, positive, decreasing on $`[0,\infty)`$ and at most $`e^{-\theta|s|}`$. Monotonicity follows by differentiating the logarithm and using the increase of $`u\coth u`$ for $`u>0`$.

Integrate $`F(iy)`$ against $`\omega_0`$ **before taking absolute values**. At fixed $`x,t`$ the absolute value of the resulting sum is bounded by $`hw\sum_j K(s_j)`$, over the contributing indices, where

```math
s_j=\frac12\log\!\left(\frac{Q^j h w}{b_j}\right).
```

Here we used $`|A B_j|\le b_j^{1/k}`$. By the one-sided bound on successive $`b_j`$, these frequencies have successive gaps at least

```math
\Delta=\frac12\log(Qr)=\frac{k}{2(k+1)}\log Q.
```

Any finite set of such frequencies satisfies

```math
\sum_j K(s_j)\le\sup_u\sum_{n\in\mathbb Z}K(u+n\Delta)
  =\sum_{n\in\mathbb Z}K(n\Delta)
  \le 1-\theta+\frac{2r}{1-r}. \tag{3}
```

For the first inequality, if the smallest nonnegative frequency is $`v`$ take $`u=\min(v,\Delta)`$, and if absent take $`u=\Delta`$. In increasing distance from zero the nonnegative frequencies are at least $`u,u+\Delta,\ldots`$ and the negative frequencies have absolute values at least $`\Delta-u,2\Delta-u,\ldots`$.

For the equality, the continuous periodic sum has nonnegative Fourier coefficients. Indeed for every $`\xi`$,

```math
\int_{\mathbb R}K(s)e^{-i\xi s}\,ds
  =\lim_{M\to\infty}\frac1M\int
  \left|\int_0^M e^{i(y-\xi)v}\,dv\right|^2
d\omega_0(y)\ge0,
```

by expansion and dominated convergence against $`K(s)(1-|s|/M)_+`$. Apply Fejér summation to the periodic sum. The last inequality of (3) uses $`e^{-\theta\Delta}=r`$.

Integrate $`hw`$ in (3), add the right-boundary estimate (2) with weight $`\theta`$ and recall $`r/(1-r)=1/(Q^{1/(k+1)}-1)`$. This proves (1).
